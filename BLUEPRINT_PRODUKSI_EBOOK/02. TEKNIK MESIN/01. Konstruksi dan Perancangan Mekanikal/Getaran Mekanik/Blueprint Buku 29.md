<h1>Torsi yang Bergetar: Getaran Torsional Poros dan Sistem Transmisi</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Getaran torsional sistem dengan massa inersia berganda (cakram, roda, kopling); momen inersia ekuivalen dan kekakuan torsi poros; frekuensi alami torsional; resonansi torsional pada sistem poros dan pengaruhnya terhadap kopling serta roda gigi; kecepatan kritis lateral poros dengan bantalan (model terpusat/Jeffcott; pemeriksaan awal dengan aturan praktis Buku 04) dengan solusi eksak poros kontinu di Buku 32. TIDAK membahas prosedur balancing massa berputar (milik Kinematika dan Dinamika Mesin), teori rotor giroskopik mendalam, maupun kegagalan poros secara rinci (milik Kekuatan Material dan Teori Kegagalan).</p>

<details>
<summary><h2>Bab 1: Model Torsional Poros Bercakram Majemuk dan Inersia Ekuivalennya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model torsional poros bercakram majemuk dan inersia ekuivalennya secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Model Torsional Poros Bercakram Majemuk dan Inersia Ekuivalennya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada unit uji motor dengan cakram inersia, keputusan desain akhir adalah mempertahankan model dua cakram yang dihubungkan poros elastis untuk pemeriksaan awal frekuensi alami. Model ini memisahkan pengaruh inersia rotor dari kelenturan poros tanpa mengaburkan respons puntir utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan tingkat penyederhanaan model yang memadai sebelum dimensi poros dan jarak operasi ditentukan.</p>
  <h4>Poin bahasan</h4><p>Gunakan model dua cakram bila dua inersia dominan dihubungkan oleh satu segmen poros yang kelenturannya berarti.</p>
  <h4>Definisi &amp; notasi</h4><p>Model torsional dua cakram merepresentasikan rotor dan beban sebagai inersia J₁ dan J₂, sedangkan poros di antaranya direpresentasikan oleh kekakuan puntir k_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J₁+J₂)/(J₁J₂)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros baja dengan G = 80 GPa, d = 0,040 m, dan L = 0,80 m, I_p = π(0,040)⁴/32 = 2,513 × 10⁻⁷ m⁴ dan k_t = 25.133 N·m/rad. Jika J₁ = 0,12 kg·m² dan J₂ = 0,08 kg·m², maka ω_n = √(25.133 × 0,20/0,0096) = 723,6 rad/s dan f_n = 115,2 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hasil tersebut mengabaikan massa terdistribusi poros, redaman, kelenturan bantalan, dan inersia komponen antara kedua cakram.</p>
  <h4>Keterkaitan</h4><p>Keputusan model ini menjadi dasar untuk memilih notasi pada subbab B dan menyusun persamaan gerak pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan desain yang umum adalah menganggap poros kaku hanya karena panjangnya pendek, tanpa membandingkan kekakuan puntir dan inersia rotor.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Model Torsional Poros Bercakram Majemuk dan Inersia Ekuivalennya: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada kotak roda gigi konveyor, semua inersia harus dinyatakan terhadap koordinat sudut acuan yang sama sebelum dijumlahkan. Penetapan arah positif dan rasio perpindahan mencegah kekeliruan ketika beban dipantulkan ke sisi motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyamakan arti simbol, satuan, dan koordinat yang digunakan dalam perhitungan torsional.</p>
  <h4>Poin bahasan</h4><p>J menyatakan momen inersia massa dalam kg·m²; G adalah modulus geser dalam Pa, I_p adalah momen inersia polar luas dalam m⁴, dan L adalah panjang poros dalam m; θ adalah perpindahan sudut dalam rad, τ adalah torsi dalam N·m, dan k_t adalah kekakuan torsional dalam N·m/rad; Untuk koordinat yang memenuhi φ_i = nφ_ref, inersia J_i yang dipantulkan ke koordinat acuan adalah J_eq = n²J_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia ekuivalen adalah inersia yang, bila dinyatakan pada koordinat acuan tertentu, menghasilkan energi kinetik yang sama dengan komponen aslinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n²J; n = φ_i/φ_ref; E_k = ½Jω².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transmisi konveyor, jika koordinat beban memenuhi φ_beban = 3φ_ref dan inersia beban J = 0,015 kg·m², maka inersia ekuivalen pada koordinat acuan adalah J_eq = 3² × 0,015 = 0,135 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Rumus pantulan tersebut berlaku untuk hubungan kinematik ideal dengan rasio tetap.</p>
  <h4>Keterkaitan</h4><p>Notasi ini digunakan untuk membentuk matriks inersia dan kekakuan pada model dengan lebih dari dua cakram.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur rad/s pada satu poros dengan putaran per menit pada poros lain tanpa konversi rasio dan satuan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1</p>
  </details>
  <details>
  <summary><h3>C. Model Torsional Poros Bercakram Majemuk dan Inersia Ekuivalennya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal dengan kopling elastis, persamaan kerja harus membedakan torsi luar, torsi pemulih poros, dan torsi redaman. Bentuk persamaan bergantung pada jumlah cakram yang dipertahankan dalam model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gerak yang menghubungkan torsi, percepatan sudut, redaman, dan deformasi poros.</p>
  <h4>Poin bahasan</h4><p>Untuk satu cakram bermomen inersia J, keseimbangan torsi menghasilkan persamaan gerak rotasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsional linier mengaitkan torsi poros dengan beda sudut puntir melalui konstanta k_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jθ̈ + c_tθ̇ + k_tθ = T(t); J₁θ̈₁ + c_t(θ̇₁−θ̇₂) + k_t(θ₁−θ₂) = T₁(t); J₂θ̈₂ + c_t(θ̇₂−θ̇₁) + k_t(θ₂−θ₁) = T₂(t); τ = k_t(θ₁−θ₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros pompa dengan k_t = 12.000 N·m/rad dan beda sudut antarcakram 0,002 rad, torsi elastis yang ditransmisikan adalah τ = 12.000 × 0,002 = 24 N·m.</p>
  <h4>Batas Cakupan</h4><p>Persamaan linier tidak menggambarkan kelonggaran gigi, gesekan kering, retak yang membuka-menutup, atau kekakuan yang berubah terhadap amplitudo.</p>
  <h4>Keterkaitan</h4><p>Setelah persamaan gerak dipilih, parameter sistem dapat dihitung dengan urutan kerja pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan salah satu suku torsi kopling dapat mengubah prediksi respons relatif antara rotor pompa dan poros penggerak.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>D. Model Torsional Poros Bercakram Majemuk dan Inersia Ekuivalennya: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Untuk pengaduk industri dengan dua cakram dominan, prosedur hitung berurutan mengurangi kesalahan satuan dan memudahkan audit hasil. Setiap tahap harus mempertahankan konsistensi antara dimensi geometri dan satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan urutan praktis untuk memperoleh kekakuan poros, frekuensi alami, dan frekuensi dalam hertz.</p>
  <h4>Poin bahasan</h4><p>Catat diameter, panjang, modulus geser, dan momen inersia masing-masing cakram; Hitung I_p untuk poros pejal, lalu hitung k_t.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami adalah frekuensi osilasi bebas sistem setelah gangguan awal, sedangkan frekuensi dalam hertz menyatakan siklus per detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J₁+J₂)/(J₁J₂)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros baja pengaduk dengan G = 80 GPa, d = 0,050 m, L = 1,00 m, J₁ = 0,20 kg·m², dan J₂ = 0,30 kg·m², diperoleh I_p = π(0,050)⁴/32 = 6,136 × 10⁻⁷ m⁴. Maka k_t = 49.087 N·m/rad, ω_n = √(49.087 × 0,50/0,060) = 639,6 rad/s, dan f_n = 101,8 Hz.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini menganggap poros seragam dan cakram terkonsentrasi.</p>
  <h4>Keterkaitan</h4><p>Nilai frekuensi hasil prosedur ini dapat dibandingkan dengan data katalog atau kurva respons yang dibahas pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan diameter dalam milimeter sementara G dan L memakai satuan SI menyebabkan kekakuan salah beberapa orde besaran.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2</p>
  </details>
  <details>
  <summary><h3>E. Model Torsional Poros Bercakram Majemuk dan Inersia Ekuivalennya: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor bolak-balik, grafik Campbell membantu menilai perpotongan antara orde eksitasi dan frekuensi alami. Tabel sifat material dan geometri kemudian dipakai untuk memeriksa apakah parameter model berada pada rentang yang masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan data standar dan grafik respons tanpa menyamakan frekuensi alami dengan frekuensi putaran.</p>
  <h4>Poin bahasan</h4><p>Pastikan satuan pada tabel modulus geser dan momen inersia konsisten dengan satuan perhitungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik Campbell adalah diagram frekuensi terhadap putaran yang digunakan untuk mengidentifikasi perpotongan frekuensi eksitasi dengan frekuensi alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_n = ω_n/(2π); f_exc = qN/60.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika cabang frekuensi alami kompresor berada pada 120 Hz dan eksitasi orde 2, kondisi perpotongan terjadi pada putaran N = 60 × 120/2 = 3.600 rpm. Titik ini merupakan kandidat resonansi yang harus dievaluasi, bukan bukti bahwa kerusakan pasti terjadi.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan grafik tidak menggantikan analisis amplitudo, redaman, spektrum torsi, atau validasi pengukuran lapangan.</p>
  <h4>Keterkaitan</h4><p>Sesudah kandidat resonansi diketahui, keputusan operasi dan kekuatan poros dinilai menurut batas pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap perpotongan sebagai kondisi gagal tanpa menilai redaman dan amplitudo dapat menghasilkan keputusan operasi yang terlalu konservatif.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>F. Model Torsional Poros Bercakram Majemuk dan Inersia Ekuivalennya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak ekstruder, batas aman ditentukan dengan memeriksa tegangan geser akibat torsi sekaligus jarak frekuensi operasi dari resonansi. Faktor keamanan harus merujuk pada material, kondisi beban, dan standar desain yang berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan respons torsional dengan pemeriksaan kekuatan dan keputusan batas operasi.</p>
  <h4>Poin bahasan</h4><p>Hitung tegangan geser maksimum poros pejal dari torsi desain; Bandingkan tegangan kerja dengan tegangan geser izin material.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio kapasitas atau batas izin terhadap tuntutan desain yang dihitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ_max = 16T/(πd³); n_s = τ_izin/τ_max; f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros pejal ekstruder berdiameter 0,040 m yang menerima torsi 100 N·m, τ_max = 16 × 100/(π × 0,040³) = 7,96 MPa. Jika tegangan geser izin yang telah ditetapkan adalah 40 MPa, faktor keamanan terhadap tegangan adalah n_s = 40/7,96 = 5,03.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan tegangan statik ini tidak mencakup konsentrasi tegangan, kelelahan, korosi, beban kejut, atau pengaruh alur pasak.</p>
  <h4>Keterkaitan</h4><p>Batas operasi yang lolos pemeriksaan harus tetap ditinjau terhadap mekanisme kerusakan pada subbab G.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan izin tanpa memperhitungkan faktor kelelahan dan konsentrasi tegangan dapat melebihkan kapasitas poros.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>G. Model Torsional Poros Bercakram Majemuk dan Inersia Ekuivalennya: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangkaian turbin dan generator, riwayat torsi transien dapat memicu retak lelah di dekat perubahan diameter meskipun tegangan nominal tampak rendah. Pemantauan bentuk gelombang dan inspeksi terarah membantu membedakan masalah resonansi dari cacat sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme kerusakan yang berkaitan dengan puntiran berulang dan ketidakcocokan model.</p>
  <h4>Poin bahasan</h4><p>Resonansi torsional dapat memperbesar amplitudo tegangan berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan torsional adalah hilangnya fungsi komponen akibat tegangan puntir berlebih, akumulasi kerusakan lelah, atau respons dinamik yang tidak terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); I_p = πd⁴/32; k_t = G·I_p/L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penyaring getaran translasi pada dudukan generator dengan k = 20.000 N/m dan m = 50 kg, ω_cr = √(20.000/50) = 20 rad/s dan f_n = 20/(2π) = 3,18 Hz. Nilai ini adalah frekuensi alami translasi dudukan, bukan frekuensi alami torsional poros.</p>
  <h4>Batas Cakupan</h4><p>Rumus ω_cr = √(k/m) berlaku untuk model satu derajat kebebasan translasi.</p>
  <h4>Keterkaitan</h4><p>Temuan inspeksi dan pengukuran getaran dapat digunakan untuk memperbarui asumsi model, parameter redaman, serta batas operasi.</p>
  <h4>Kesalahan umum</h4><p>Mencampur frekuensi alami translasi dudukan dengan frekuensi torsional poros dapat mengarahkan diagnosis ke sumber masalah yang keliru.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kekakuan Torsi Poros Bertingkat dan Poros Penghubung antar Cakram</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kekakuan torsi poros bertingkat dan poros penghubung antar cakram secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Kekakuan Torsi Poros Bertingkat dan Poros Penghubung antar Cakram: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini memakai poros penggerak pompa dengan dua diameter berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kekakuan torsional ekuivalen poros bertingkat melalui perhitungan kekakuan tiap ruas dan susunan seri.</p>
  <h4>Poin bahasan</h4><p>Ubah seluruh panjang, diameter, dan modulus geser ke satuan SI; Hitung momen kutub penampang untuk setiap diameter menggunakan Iₚ = πd⁴/32.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsi adalah rasio antara torsi yang diterapkan dan sudut puntir yang dihasilkan, dengan satuan N·m/rad.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iₚ = πd⁴/32; kₜ = G·Iₚ/L; 1/kₑq = Σ(1/kᵢ).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pompa baja memiliki G = 80 GPa. Ruas pertama berdiameter 30 mm dan panjang 0,40 m; ruas kedua berdiameter 20 mm dan panjang 0,25 m. Untuk ruas pertama, Iₚ = 7,952 × 10⁻⁸ m⁴ dan k₁ = 15.904 N·m/rad. Untuk ruas kedua, Iₚ = 1,571 × 10⁻⁸ m⁴ dan k₂ = 5.027 N·m/rad. Maka kₑq = 1/(1/15.904 + 1/5.027) ≈ 3.820 N·m/rad.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan mengasumsikan material elastis linier, penampang bulat pejal, dan tidak ada kelenturan tambahan pada sambungan atau pasak.</p>
  <h4>Keterkaitan</h4><p>Nilai kₑq dapat dipakai sebagai kekakuan elemen penghubung dalam model getaran torsional dua cakram.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kekakuan ruas secara langsung akan memberikan hasil keliru untuk ruas yang tersusun seri.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2</p>
  </details>
  <details>
  <summary><h3>B. Kekakuan Torsi Poros Bertingkat dan Poros Penghubung antar Cakram: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Skenario ini meninjau poros penghubung antara cakram rotor dan roda inersia pada unit uji turbin, dengan pembacaan data material sebelum evaluasi frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan data sifat material dan kurva acuan secara konsisten untuk memperoleh kekakuan poros serta frekuensi alami torsional.</p>
  <h4>Poin bahasan</h4><p>Pilih modulus geser pada tabel yang sesuai dengan jenis material dan rentang suhu kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembacaan tabel atau grafik standar adalah pengambilan parameter teknik dari sumber terdokumentasi sambil mempertahankan satuan, kondisi, dan asumsi yang menyertainya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iₚ = πd⁴/32; kₜ = G·Iₚ/L; ωₙ = √(kₜ(J₁ + J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros penghubung baja, tabel material memberikan G = 79,3 GPa. Dengan d = 16 mm dan L = 0,30 m, Iₚ = 6,434 × 10⁻⁹ m⁴ dan kₜ ≈ 1.700 N·m/rad. Jika J₁ = 0,012 kg·m² dan J₂ = 0,020 kg·m², maka ωₙ = √(1.700 × 0,032/0,00024) ≈ 476,1 rad/s dan fₙ ≈ 75,8 Hz.</p>
  <h4>Batas Cakupan</h4><p>Nilai yang dibaca dari grafik memiliki ketidakpastian resolusi.</p>
  <h4>Keterkaitan</h4><p>Frekuensi alami hasil evaluasi menjadi masukan untuk pemeriksaan pemisahan frekuensi terhadap putaran dan harmonik mesin.</p>
  <h4>Kesalahan umum</h4><p>Mencampur modulus geser dalam GPa dengan dimensi dalam milimeter tanpa konversi dapat mengubah hasil beberapa orde besaran.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Kekakuan Torsi Poros Bertingkat dan Poros Penghubung antar Cakram: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak konveyor tambang, poros keluaran menerima torsi puncak saat material tersangkut sehingga tegangan geser perlu dibandingkan dengan batas desain yang berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kecukupan dimensi poros terhadap tegangan geser yang diizinkan dan menentukan faktor keamanan statik.</p>
  <h4>Poin bahasan</h4><p>Tetapkan torsi desain yang mencakup kondisi operasi relevan, termasuk transien yang ditentukan oleh analisis sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan statik adalah perbandingan antara tegangan geser izin dan tegangan geser hitung pada kondisi pembebanan yang dinilai.</p>
  <h4>Rumus &amp; prosedur</h4><p>τmaks = 16T/(πd³); nₛ = τizin/τmaks.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pejal konveyor berdiameter 25 mm menerima torsi desain 120 N·m. Tegangan geser nominalnya τmaks = 16 × 120/(π × 0,025³) ≈ 39,1 MPa. Bila tegangan izin desain adalah 60 MPa, faktor keamanan nominal nₛ = 60/39,1 ≈ 1,53.</p>
  <h4>Batas Cakupan</h4><p>Hasil contoh belum memasukkan konsentrasi tegangan, beban lelah, korosi, dan pengaruh sambungan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan kekuatan perlu berjalan bersama pemeriksaan kekakuan karena poros yang tidak patah masih dapat menghasilkan puntiran berlebih atau resonansi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan izin material tanpa koreksi kondisi permukaan dan geometri dapat melebihkan margin aman poros bertakik.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>D. Kekakuan Torsi Poros Bertingkat dan Poros Penghubung antar Cakram: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Unit kompresor berkecepatan variabel dapat mengalami retak lelah torsional pada transisi diameter apabila frekuensi eksitasi berulang mendekati mode alami rakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme kerusakan torsional dan menghubungkannya dengan geometri, spektrum torsi, serta frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>Periksa retak lelah di bahu poros, alur pasak, dan perubahan penampang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan torsional adalah hilangnya fungsi akibat tegangan geser, puntiran berlebih, resonansi, atau kerusakan berulang pada poros dan sambungannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>kₜ = G·Iₚ/L; ωₙ = √(kₜ(J₁ + J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros penghubung kompresor memiliki G = 80 GPa, d = 12 mm, dan L = 0,50 m. Diperoleh Iₚ = 2,036 × 10⁻⁹ m⁴ dan kₜ ≈ 325,7 N·m/rad. Dengan J₁ = 0,0008 kg·m² dan J₂ = 0,0012 kg·m², ωₙ = √(325,7 × 0,0020/0,00000096) ≈ 824,1 rad/s, sehingga fₙ ≈ 131,2 Hz. Harmonik operasi di sekitar frekuensi tersebut perlu diperiksa sebagai potensi pemicu resonansi.</p>
  <h4>Batas Cakupan</h4><p>Model dua cakram mengabaikan kelenturan bantalan, kopling, dan casing; sistem nyata dapat memiliki lebih banyak mode.</p>
  <h4>Keterkaitan</h4><p>Hasil analisis mode membantu menentukan apakah perubahan diameter, panjang, inersia, atau profil kendali kecepatan diperlukan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak adanya retak visual sebagai bukti bahwa poros bebas dari kerusakan lelah torsional.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>E. Kekakuan Torsi Poros Bertingkat dan Poros Penghubung antar Cakram: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Perancangan pengaduk industri ini mencocokkan kopling fleksibel dari katalog dengan inersia motor dan beban yang direfleksikan ke koordinat poros acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih komponen berdasarkan kekakuan torsional, kapasitas torsi, inersia, batas kecepatan, dan kondisi pemasangan.</p>
  <h4>Poin bahasan</h4><p>Ambil kekakuan torsional dan kapasitas torsi dari katalog untuk ukuran serta konfigurasi komponen yang tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan komponen katalog adalah proses mencocokkan karakteristik terverifikasi produk dengan kebutuhan beban, kekakuan, umur, dan batas operasi sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jₑq = n²J; ωₙ = √(kₜ(J₁ + J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Katalog kopling pengaduk mencantumkan kₜ = 1.200 N·m/rad. Inersia beban J = 0,018 kg·m² direfleksikan ke koordinat acuan dengan rasio n = 1,5, sehingga Jₑq = n²J = 1,5² × 0,018 = 0,0405 kg·m². Dengan inersia motor J₁ = 0,006 kg·m², ωₙ = √(1.200 × (0,006 + 0,0405)/(0,006 × 0,0405)) ≈ 479,2 rad/s dan fₙ ≈ 76,3 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pastikan definisi n pada katalog dan model sama; nilai kekakuan nominal tidak otomatis mencakup kelenturan poros, hub, dan sambungan.</p>
  <h4>Keterkaitan</h4><p>Komponen yang terpilih perlu divalidasi terhadap torsi puncak, frekuensi eksitasi, dan batas suhu sebelum dibekukan dalam desain.</p>
  <h4>Kesalahan umum</h4><p>Memilih kopling hanya dari kapasitas torsi tanpa memeriksa kekakuan torsional dapat menempatkan frekuensi alami dekat frekuensi operasi.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Frekuensi Alami Torsional Sistem Dua dan Tiga Massa Inersia</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas frekuensi alami torsional sistem dua dan tiga massa inersia secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Frekuensi Alami Torsional Sistem Dua dan Tiga Massa Inersia: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pompa sentrifugal yang digerakkan motor listrik, resonansi torsional dapat memperbesar tegangan siklik pada poros dan sambungan kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi frekuensi alami torsional yang berpotensi berimpit dengan harmonik torsi penggerak.</p>
  <h4>Poin bahasan</h4><p>Untuk dua inersia yang terhubung oleh poros elastis, satu mode relatif memiliki frekuensi alami bukan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode torsional adalah pola gerak sudut relatif antar-inersia dalam sistem yang terhubung secara elastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(kₜ(J₁ + J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros pompa, J₁ = 0,20 kg·m², J₂ = 0,05 kg·m², dan kₜ = 400 N·m/rad. Diperoleh ωₙ = √(400 × 0,25/0,01) = 100 rad/s dan fₙ = 100/(2π) ≈ 15,92 Hz. Jika eksitasi periodik utama berada di sekitar 15,92 Hz, kondisi tersebut perlu diperiksa sebagai potensi resonansi.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia menganggap poros elastis tanpa massa dan redaman.</p>
  <h4>Keterkaitan</h4><p>Hasil identifikasi mode menjadi masukan untuk memilih kopling, mengubah kekakuan poros, atau menghindari rentang putaran tertentu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi alami selalu sama dengan frekuensi putar motor dapat menyebabkan harmonik torsi yang sebenarnya terlewat.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi Alami Torsional Sistem Dua dan Tiga Massa Inersia: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak konveyor, pemilihan kopling elastomer perlu memakai kekakuan torsional dinamis yang sesuai dengan kondisi operasi, bukan sekadar ukuran poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan data katalog komponen dengan model kekakuan dan frekuensi alami torsional.</p>
  <h4>Poin bahasan</h4><p>Periksa satuan kekakuan torsional pada katalog, misalnya N·m/rad.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsional adalah torsi yang diperlukan per satuan perubahan sudut relatif, dengan satuan N·m/rad.</p>
  <h4>Rumus &amp; prosedur</h4><p>kₜ = G·Iₚ/L; Iₚ = πd⁴/32; ωₙ = √(kₜ(J₁ + J₂)/(J₁J₂)).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros penghubung konveyor memiliki G = 80 × 10⁹ Pa, d = 0,020 m, dan L = 0,50 m. Iₚ = π(0,020)⁴/32 ≈ 1,5708 × 10⁻⁸ m⁴, sehingga kₜ = 80 × 10⁹ × 1,5708 × 10⁻⁸/0,50 ≈ 2513,3 N·m/rad. Jika katalog kopling menunjukkan kekakuan dinamis 1800 N·m/rad, kekakuan ekuivalen poros dan kopling seri adalah 1/(1/2513,3 + 1/1800) ≈ 1049 N·m/rad.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog dapat berubah terhadap amplitudo, frekuensi, temperatur, penuaan elastomer, dan kondisi pemasangan.</p>
  <h4>Keterkaitan</h4><p>Kekakuan komponen yang tervalidasi digunakan dalam model dua atau tiga inersia untuk menghitung frekuensi alami dan respons torsional.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kekakuan kopling paralel dengan poros, padahal keduanya tersusun seri pada jalur torsi, menghasilkan kekakuan sistem yang terlalu besar.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Alami Torsional Sistem Dua dan Tiga Massa Inersia: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor bolak-balik dengan motor, poros engkol, dan roda gila, hitungan tangan berguna untuk memeriksa kewajaran model sebelum analisis numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa hasil frekuensi alami tiga inersia menggunakan model sederhana yang dapat dihitung secara transparan.</p>
  <h4>Poin bahasan</h4><p>Model tiga inersia memerlukan inersia tiap komponen dan kekakuan setiap segmen penghubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode benda tegar adalah gerak seluruh inersia tanpa puntiran relatif; pada sistem bebas, frekuensinya nol dalam model ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω₁ = 0; ω₂ = √(k/J); ω₃ = √(3k/J); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model kompresor dengan tiga inersia sama J = 0,10 kg·m² dan dua kekakuan sama k = 900 N·m/rad, frekuensi mode relatif ialah ω₂ = √(900/0,10) ≈ 94,87 rad/s dan ω₃ = √(2700/0,10) ≈ 164,32 rad/s. Frekuensinya masing-masing f₂ ≈ 15,10 Hz dan f₃ ≈ 26,15 Hz. Mode pertama adalah mode benda tegar dengan frekuensi ideal 0 Hz.</p>
  <h4>Batas Cakupan</h4><p>Rumus contoh berlaku hanya untuk tiga inersia identik, dua pegas identik, dan kondisi bebas di kedua ujung.</p>
  <h4>Keterkaitan</h4><p>Perbandingan dengan hasil perangkat lunak merupakan pemeriksaan silang, bukan pengganti model terperinci yang mencakup massa poros dan kondisi batas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mode benda tegar sebagai mode puntir yang dapat beresonansi akan membuat jumlah mode fleksibel sistem dihitung secara keliru.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>D. Frekuensi Alami Torsional Sistem Dua dan Tiga Massa Inersia: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada gearbox mesin pengaduk, rasio roda gigi membuat inersia beban yang terlihat dari sisi motor berbeda dari inersia beban pada poros keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kekeliruan dalam merujuk inersia melalui transmisi dan menetapkan rasio kecepatan.</p>
  <h4>Poin bahasan</h4><p>Gunakan rasio kecepatan dengan definisi yang dinyatakan jelas; Untuk rasio n = ω_motor/ω_beban, inersia beban yang dirujuk ke sisi motor adalah n²J_beban; Pastikan semua inersia dinyatakan pada poros referensi yang sama sebelum menghitung frekuensi alami.</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia ekuivalen adalah inersia yang dirujuk ke poros tertentu dengan mempertahankan energi kinetik sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n²J; ωₙ = √(kₜ(J₁ + J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Gearbox pengaduk memiliki n = ω_motor/ω_beban = 3 dan inersia beban J_beban = 0,020 kg·m². Inersia yang dirujuk ke sisi motor ialah J_eq = 3² × 0,020 = 0,180 kg·m². Jika inersia motor 0,060 kg·m² dan kekakuan torsional ekuivalen di sisi motor 500 N·m/rad, ωₙ = √(500 × 0,240/(0,060 × 0,180)) ≈ 105,41 rad/s, sehingga fₙ ≈ 16,78 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hubungan J_eq = n²J mengandaikan rasio kecepatan konstan dan transmisi ideal.</p>
  <h4>Keterkaitan</h4><p>Inersia yang sudah dirujuk konsisten dapat dipakai bersama kekakuan poros atau kopling untuk pemeriksaan frekuensi alami sistem.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan inersia beban dengan n, bukan n², membuat nilai inersia ekuivalen dan prediksi frekuensi alami salah.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>E. Frekuensi Alami Torsional Sistem Dua dan Tiga Massa Inersia: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada generator diesel, keputusan desain akhir dapat melibatkan perubahan diameter poros antara mesin dan alternator untuk menggeser frekuensi alami dari harmonik pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dasar teknis untuk memilih perubahan desain setelah frekuensi alami dibandingkan dengan sumber eksitasi.</p>
  <h4>Poin bahasan</h4><p>Evaluasi frekuensi alami bersama spektrum harmonik torsi pada rentang putaran operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan frekuensi adalah jarak antara frekuensi alami dan frekuensi eksitasi yang dinilai terhadap rentang operasi serta ketidakpastian model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iₚ = πd⁴/32; kₜ = G·Iₚ/L; ωₙ = √(kₜ(J₁ + J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros generator dengan G = 80 × 10⁹ Pa, d = 0,020 m, dan L = 0,50 m, kₜ ≈ 2513,3 N·m/rad. Untuk J₁ = 0,12 kg·m² dan J₂ = 0,08 kg·m², ωₙ = √(2513,3 × 0,20/(0,12 × 0,08)) ≈ 228,82 rad/s, sehingga fₙ ≈ 36,42 Hz. Jika desain alternatif menurunkan diameter menjadi 0,018 m dengan parameter lain tetap, kekakuan menjadi 2513,3 × (0,018/0,020)⁴ ≈ 1.649,0 N·m/rad dan frekuensi menjadi sekitar 29,50 Hz. Perubahan tersebut hanya layak dipilih setelah pemeriksaan tegangan dan eksitasi.</p>
  <h4>Batas Cakupan</h4><p>Pergeseran frekuensi alami saja tidak membuktikan desain aman.</p>
  <h4>Keterkaitan</h4><p>Keputusan desain menggabungkan hasil hitungan, data material, batas komponen, dan kebutuhan operasi generator.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter lebih kecil hanya untuk menggeser resonansi tanpa memeriksa tegangan geser dan kelelahan dapat menukar satu risiko dengan kegagalan poros.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>F. Frekuensi Alami Torsional Sistem Dua dan Tiga Massa Inersia: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada turbin kecil yang terhubung ke pompa melalui kopling, keseragaman notasi dalam laporan membantu teknisi, analis, dan pemasok menafsirkan hasil yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan arti simbol dan satuan agar data model torsional tidak tertukar antarporos atau antar-komponen.</p>
  <h4>Poin bahasan</h4><p>Gunakan J untuk momen inersia massa dan kₜ untuk kekakuan torsional; Nyatakan frekuensi sudut dalam rad/s dan frekuensi biasa dalam Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi teknik adalah sistem simbol yang mengaitkan besaran fisik dengan definisi dan satuan yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>J: momen inersia massa, kg·m²; kₜ: kekakuan torsional, N·m/rad; θ dan φ: sudut puntir, rad; τ: torsi, N·m; ωₙ: frekuensi sudut alami, rad/s; fₙ = ωₙ/(2π), Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk turbin dengan frekuensi sudut alami terhitung ωₙ = 120 rad/s, frekuensi biasa ialah fₙ = 120/(2π) ≈ 19,10 Hz. Penulisan ωₙ = 120 Hz adalah salah satuan; nilai 120 rad/s dan 19,10 Hz menyatakan frekuensi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Radian secara dimensional tidak berdimensi, tetapi tetap dicantumkan agar besaran sudut dapat dibedakan secara praktis dari besaran tak berdimensi lainnya.</p>
  <h4>Keterkaitan</h4><p>Notasi dan satuan yang konsisten memungkinkan hasil katalog, hitungan tangan, pengukuran, serta simulasi dibandingkan tanpa konversi tersembunyi.</p>
  <h4>Kesalahan umum</h4><p>Mencampur frekuensi sudut dalam rad/s dengan frekuensi dalam Hz tanpa faktor 2π menyebabkan perbandingan terhadap kecepatan putar menjadi keliru.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Resonansi Torsional pada Sistem Poros, Kopling, dan Roda Gigi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas resonansi torsional pada sistem poros, kopling, dan roda gigi secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Resonansi Torsional pada Sistem Poros, Kopling, dan Roda Gigi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pompa sentrifugal yang baru dipasangi kopling elastomer, bunyi berulang saat putaran naik belum cukup untuk menyimpulkan bahwa kopling rusak; frekuensi eksitasi dan frekuensi alami torsional perlu dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kekeliruan diagnosis lapangan yang dapat menyamarkan resonansi torsional sebagai masalah keseimbangan atau keselarasan.</p>
  <h4>Poin bahasan</h4><p>Bedakan getaran sudut poros dari getaran radial pada rumah bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi torsional terjadi ketika frekuensi eksitasi torsi mendekati frekuensi alami salah satu mode puntir sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja pada pompa memiliki G = 80 GPa, d = 0,020 m, L = 0,50 m, J_1 = 0,040 kg·m², dan J_2 = 0,010 kg·m². I_p = π(0,020)⁴/32 = 1,571 × 10⁻⁸ m⁴; k_t = 80 × 10⁹ × 1,571 × 10⁻⁸/0,50 = 2.513 N·m/rad. Maka ω_n = √(2.513(0,040 + 0,010)/(0,040 × 0,010)) = 560,5 rad/s dan f_n = 560,5/(2π) = 89,2 Hz.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia ini mengabaikan redaman, kelenturan kopling terdistribusi, dan mode poros tambahan.</p>
  <h4>Keterkaitan</h4><p>Diagnosis tersebut menjadi dasar bagi pemilihan parameter desain dan pemeriksaan respons pada subbab B dan G.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering dijumpai ialah mengganti kopling segera setelah mendengar dengung, tanpa mengukur putaran pemicu atau memeriksa apakah frekuensi harmonik torsi berimpit dengan frekuensi alami.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Resonansi Torsional pada Sistem Poros, Kopling, dan Roda Gigi: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak konveyor tambang dengan gearbox, keputusan desain akhir harus mempertimbangkan torsi awal, perubahan beban, dan pengaruh inersia yang dipantulkan melalui rasio roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pilihan desain yang mengurangi risiko resonansi tanpa mengorbankan kapasitas torsi dan keandalan transmisi.</p>
  <h4>Poin bahasan</h4><p>Pilih kekakuan kopling berdasarkan peta kecepatan dan spektrum torsi, bukan semata-mata kapasitas nominal.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir ialah pemilihan konfigurasi poros, kopling, dan roda gigi yang memenuhi tuntutan operasi sekaligus menjaga pemisahan yang memadai antara eksitasi dan mode torsional kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n²J, dengan n = ω_cabang/ω_rujukan; ω_n = √(k_t(J_1+J_2)/(J_1J_2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konveyor, inersia beban yang dirujuk ke sisi dengan n = 0,25 dari kecepatan beban adalah J = 80 kg·m². Inersia ekuivalennya J_eq = n²J = 0,25² × 80 = 5 kg·m². Nilai ini perlu dimasukkan ke model sisi rujukan sebelum kekakuan kopling diputuskan.</p>
  <h4>Batas Cakupan</h4><p>Hubungan J_eq hanya berlaku untuk rasio kecepatan konstan pada pasangan roda gigi ideal.</p>
  <h4>Keterkaitan</h4><p>Pemilihan konfigurasi memerlukan konsistensi notasi dan satuan sebagaimana dirangkum pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan desain yang khas pada konveyor ialah memakai inersia beban tanpa merujuknya ke sisi poros yang dianalisis, sehingga prediksi frekuensi alami menjadi keliru.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>C. Resonansi Torsional pada Sistem Poros, Kopling, dan Roda Gigi: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada rig uji gearbox laboratorium, pencatatan simbol dan satuan yang konsisten mencegah kekeliruan saat data sensor sudut, putaran, dan torsi dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan acuan notasi agar perhitungan dan laporan pengukuran dapat ditelusuri tanpa mencampur satuan sudut, frekuensi, atau kekakuan.</p>
  <h4>Poin bahasan</h4><p>Gunakan k_t untuk kekakuan torsional dalam N·m/rad dan J untuk momen inersia massa dalam kg·m².</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi adalah sistem simbol dan satuan yang menyatakan besaran fisik secara konsisten dalam model torsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = 2πf; k_t = τ/θ; I_p = πd⁴/32.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros uji yang berputar pada f = 25 Hz, kecepatan sudutnya ω = 2π × 25 = 157,08 rad/s. Jika torsi terukur τ = 12 N·m menghasilkan puntiran θ = 0,006 rad, kekakuan statisnya k_t = 12/0,006 = 2.000 N·m/rad.</p>
  <h4>Batas Cakupan</h4><p>Sudut dalam derajat harus dikonversi ke radian sebelum dipakai dalam hubungan k_t = τ/θ, kecuali konstanta kekakuan memang dinyatakan per derajat.</p>
  <h4>Keterkaitan</h4><p>Notasi ini menjadi landasan untuk memakai persamaan kerja dan asumsi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan pencatatan yang umum pada rig ialah mengisi kecepatan sudut dalam putaran per menit ke persamaan yang mensyaratkan rad/s tanpa konversi.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary) / API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>D. Resonansi Torsional pada Sistem Poros, Kopling, dan Roda Gigi: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada poros penggerak kipas industri, model dua cakram memberi pendekatan yang berguna untuk menilai mode relatif puntir sebelum model elemen hingga dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan dasar serta kondisi yang membuat hasil analisis sederhana masih layak digunakan.</p>
  <h4>Poin bahasan</h4><p>Anggap poros sebagai pegas torsional linier bila deformasi kecil dan material bekerja elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah hubungan matematis yang menghubungkan kekakuan, inersia, dan frekuensi alami dalam model torsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua inersia yang dihubungkan poros tanpa massa, ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas uji, k_t = 1.200 N·m/rad, J_1 = 0,030 kg·m², dan J_2 = 0,020 kg·m². ω_n = √(1.200(0,030 + 0,020)/(0,030 × 0,020)) = √100.000 = 316,23 rad/s; f_n = 316,23/(2π) = 50,33 Hz.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini tidak mewakili poros bermassa terdistribusi, sambungan bergigi yang memiliki kelonggaran, atau kekakuan yang berubah terhadap amplitudo.</p>
  <h4>Keterkaitan</h4><p>Setelah model dipilih, urutan penerapan numeriknya dapat dilakukan dengan prosedur subbab E.</p>
  <h4>Kesalahan umum</h4><p>Pada kipas, kesalahan pemodelan yang spesifik ialah mengabaikan inersia impeler besar ketika inersia rotor motor saja dipakai sebagai J_1.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>E. Resonansi Torsional pada Sistem Poros, Kopling, dan Roda Gigi: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak mesin pencacah, prosedur hitung bertahap membantu memeriksa apakah perubahan diameter poros akan menggeser mode torsional dari rentang operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur hitung yang dapat diaudit dari data geometri hingga frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>Tentukan material, panjang aktif poros, diameter, serta inersia komponen yang terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung langkah demi langkah adalah urutan operasi yang mempertahankan konsistensi satuan dan memudahkan pemeriksaan hasil antara.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pencacah memiliki G = 80 GPa, d = 0,030 m, L = 0,60 m, J_1 = 0,050 kg·m², dan J_2 = 0,020 kg·m². I_p = π(0,030)⁴/32 = 7,952 × 10⁻⁸ m⁴. k_t = 80 × 10⁹ × 7,952 × 10⁻⁸/0,60 = 10.603 N·m/rad. ω_n = √(10.603(0,050 + 0,020)/(0,050 × 0,020)) = 861,5 rad/s; f_n = 861,5/(2π) = 137,1 Hz.</p>
  <h4>Batas Cakupan</h4><p>Angka hasil hitung mengikuti asumsi poros pejal bulat dan modulus geser konstan.</p>
  <h4>Keterkaitan</h4><p>Hasil prosedur ini dapat dipetakan terhadap kurva atau tabel pabrikan seperti dijelaskan pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Pada mesin pencacah, kekeliruan yang sering terjadi ialah memakai diameter nominal poros ketika bagian bertakik atau beralur memiliki diameter efektif lebih kecil.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2</p>
  </details>
  <details>
  <summary><h3>F. Resonansi Torsional pada Sistem Poros, Kopling, dan Roda Gigi: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor resiprokal, grafik orde terhadap putaran membantu mengidentifikasi persilangan antara pulsa torsi dan mode alami poros engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca data standar dan grafik respons secara benar, termasuk batas penggunaan kurva pabrikan.</p>
  <h4>Poin bahasan</h4><p>Pastikan sumbu grafik menunjukkan frekuensi, putaran, orde, amplitudo, atau sudut fase sebelum menafsirkan kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik standar menyajikan hubungan parameter dinamis yang dapat dipakai untuk membandingkan respons sistem dengan kondisi operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_exc = qN/60, dengan q sebagai orde eksitasi dan N dalam putaran per menit; ω = 2πf.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor berputar pada N = 1.200 putaran per menit dengan eksitasi torsi orde q = 2. Frekuensi eksitasinya f_exc = 2 × 1.200/60 = 40 Hz, setara dengan ω = 2π × 40 = 251,33 rad/s. Titik operasi ini kemudian ditandai pada grafik orde terhadap putaran.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan grafik tidak menggantikan analisis respons bila redaman, bentuk pulsa, atau perubahan beban menghasilkan amplitudo yang signifikan.</p>
  <h4>Keterkaitan</h4><p>Pemisahan frekuensi yang ditemukan dari grafik perlu dinilai terhadap kriteria dan faktor keamanan pada subbab G.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan pembacaan yang khas pada kompresor ialah menafsirkan garis orde sebagai frekuensi alami, padahal garis tersebut menunjukkan frekuensi eksitasi yang berubah mengikuti putaran.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 9</p>
  </details>
  <details>
  <summary><h3>G. Resonansi Torsional pada Sistem Poros, Kopling, dan Roda Gigi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada turbin kecil yang menggerakkan pompa melalui roda gigi, batas aman perlu ditetapkan terhadap rentang kecepatan kontinu, kondisi lewat-kritis, dan torsi transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan cara menilai margin terhadap resonansi tanpa menganggap satu angka faktor keamanan berlaku untuk semua mesin.</p>
  <h4>Poin bahasan</h4><p>Bandingkan frekuensi alami dengan seluruh orde eksitasi pada rentang operasi yang diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio kapasitas yang tersedia terhadap tuntutan desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ_max = T_max r/J_p; untuk poros pejal bulat, J_p = πd⁴/32 dan r = d/2. Rasio margin frekuensi dapat dinyatakan sebagai M_f = |f_n − f_exc|/f_exc.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros pejal turbin dengan d = 0,040 m dan torsi puncak T_max = 200 N·m, J_p = π(0,040)⁴/32 = 2,513 × 10⁻⁷ m⁴. Tegangan puntir nominal τ_max = 200 × 0,020/(2,513 × 10⁻⁷) = 15,92 MPa. Nilai ini perlu dibandingkan dengan tegangan izin yang sesuai, sementara kedekatan frekuensi dinilai secara terpisah.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan tegangan nominal tidak mencakup konsentrasi tegangan, kelelahan, transien torsi, atau efek redaman.</p>
  <h4>Keterkaitan</h4><p>Subbab A sampai F menyediakan diagnosis, model, dan hasil frekuensi yang diperlukan untuk menetapkan keputusan penerimaan sistem.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan evaluasi pada turbin kecil ialah menyatakan sistem aman hanya karena tegangan statis rendah, tanpa memeriksa amplitudo torsi siklik dan lintasan kecepatan saat melewati resonansi.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Eksitasi Torsional dari Mesin Resiprokal dan Beban Kerja Berdenyut Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas eksitasi torsional dari mesin resiprokal dan beban kerja berdenyut sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Eksitasi Torsional dari Mesin Resiprokal dan Beban Kerja Berdenyut Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin diesel satu silinder untuk pompa irigasi, tekanan gas di dalam silinder menghasilkan torsi poros engkol yang berubah terhadap sudut engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan representasi torsi periodik yang dapat digunakan sebagai masukan analisis getaran torsional.</p>
  <h4>Poin bahasan</h4><p>Torsi eksitasi dapat diuraikan menjadi komponen rata-rata dan harmonik berdasarkan sudut engkol.</p>
  <h4>Definisi &amp; notasi</h4><p>Eksitasi torsional adalah torsi berubah waktu yang mendorong respons puntir pada poros, kopling, roda gigi, atau komponen transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ(θ) = τ₀ + Σ[τₕ cos(hθ + φₕ)]; ωₕ = hω; fₕ = hN/60.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin satu silinder empat langkah yang berputar 1.200 rpm, satu siklus kerja berlangsung setiap dua putaran. Frekuensi siklus kerja adalah 1.200/120 = 10 Hz. Komponen pada orde 0,5 karena itu memiliki frekuensi 0,5 × 1.200/60 = 10 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan harmonik kurang mewakili lonjakan tekanan yang sangat tajam jika hanya sedikit suku harmonik dipakai.</p>
  <h4>Keterkaitan</h4><p>Persamaan eksitasi ini menjadi masukan bagi model dua inersia dan poros elastis pada subbab prosedur hitung.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi siklus empat langkah dengan frekuensi putaran tanpa memeriksa jumlah silinder dan pola pengapian.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Eksitasi Torsional dari Mesin Resiprokal dan Beban Kerja Berdenyut Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Motor gas dua silinder yang menggerakkan kompresor bolak-balik memerlukan pemeriksaan frekuensi alami sebelum amplitudo harmonik dibandingkan dengan kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan urutan perhitungan dasar untuk memperoleh kekakuan poros dan frekuensi alami torsional sistem dua inersia.</p>
  <h4>Poin bahasan</h4><p>Tentukan diameter poros, panjang efektif, modulus geser, dan momen inersia massa pada kedua sisi poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsional poros adalah torsi yang diperlukan untuk menghasilkan satu radian puntiran elastis pada poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iₚ = πd⁴/32; kₜ = G·Iₚ/L; ωₙ = √[kₜ(J₁ + J₂)/(J₁J₂)]; fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros baja dengan G = 80 × 10⁹ Pa, d = 0,04 m, dan L = 1,2 m, Iₚ = π(0,04)⁴/32 = 2,513 × 10⁻⁷ m⁴ dan kₜ = 80 × 10⁹ × 2,513 × 10⁻⁷/1,2 = 16.755 N·m/rad. Dengan J₁ = 0,8 kg·m² dan J₂ = 1,2 kg·m², ωₙ = √[16.755(2,0)/(0,96)] = 186,8 rad/s, sehingga fₙ = 186,8/(2π) = 29,7 Hz.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia menganggap poros tidak bermassa dan kekakuan terkonsentrasi.</p>
  <h4>Keterkaitan</h4><p>Frekuensi alami hasil hitung dibandingkan dengan data orde dan amplitudo harmonik yang dibaca dari spektrum atau diagram Campbell.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan diameter milimeter dengan panjang dalam meter saat menghitung Iₚ.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 9</p>
  </details>
  <details>
  <summary><h3>C. Eksitasi Torsional dari Mesin Resiprokal dan Beban Kerja Berdenyut Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin diesel enam silinder yang menggerakkan generator, spektrum torsi dan diagram Campbell membantu mengidentifikasi perpotongan orde pembakaran dengan frekuensi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca data harmonik dan grafik kecepatan untuk menandai daerah operasi yang berpotensi mengalami resonansi torsional.</p>
  <h4>Poin bahasan</h4><p>Periksa satuan amplitudo pada tabel, misalnya N·m puncak, N·m RMS, atau persentase terhadap torsi rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram Campbell adalah grafik frekuensi terhadap kecepatan putar yang menampilkan garis orde eksitasi dan frekuensi alami sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>fₒᵣdₑ = qN/60; Nₖᵣᵢₜ = 60fₙ/q.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1.500 rpm, puncak spektrum torsi yang terukur pada 25 Hz memiliki orde q = 25/(1.500/60) = 1. Jadi puncak tersebut berada pada orde pertama, bukan orde pembakaran yang lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Grafik pabrikan hanya berlaku untuk konfigurasi, kondisi beban, dan metode pengukuran yang disebutkan pada dokumennya.</p>
  <h4>Keterkaitan</h4><p>Identifikasi perpotongan pada diagram Campbell menyediakan kecepatan kritis untuk pemeriksaan batas tegangan dan faktor keamanan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan amplitudo RMS dari satu sumber dengan amplitudo puncak dari sumber lain tanpa konversi.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>D. Eksitasi Torsional dari Mesin Resiprokal dan Beban Kerja Berdenyut Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak pompa lumpur berpiston, torsi pulsa dapat menaikkan tegangan geser bergantian pada poros keluaran meskipun torsi rata-ratanya masih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tegangan geser akibat torsi bergantian dan menjelaskan penggunaan faktor keamanan terhadap batas material atau batas desain.</p>
  <h4>Poin bahasan</h4><p>Gunakan amplitudo torsi yang sesuai dengan kondisi operasi dan bentuk gelombang yang dianalisis.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio batas kekuatan atau batas tegangan izin terhadap nilai tegangan kerja yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>τₘₐₖₛ = 16T/(πd³); n = τᵢⱼᵢₙ/τₖₑᵣⱼₐ.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros padat berdiameter 0,04 m menerima amplitudo torsi 120 N·m. Tegangan gesernya adalah 16 × 120/[π(0,04)³] = 9,55 MPa. Jika tegangan izin siklik yang telah ditetapkan untuk kasus tersebut adalah 30 MPa, faktor keamanannya 30/9,55 = 3,14.</p>
  <h4>Batas Cakupan</h4><p>Nilai tegangan izin pada contoh hanya berlaku sebagai masukan desain yang diasumsikan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi penentuan kecepatan kritis dengan memastikan bahwa tegangan dinamis yang diterima poros tetap dalam batas desain.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tegangan leleh statik sebagai satu-satunya kriteria untuk poros yang mengalami pembebanan berulang.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>E. Eksitasi Torsional dari Mesin Resiprokal dan Beban Kerja Berdenyut Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada transmisi roda gigi mesin pengemas yang digerakkan engkol, pulsa beban berulang dapat memicu kelelahan gigi, kelonggaran sambungan, dan kerusakan kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan bentuk respons torsional dengan mode kerusakan yang perlu dicegah melalui desain, pemantauan, dan pemeliharaan.</p>
  <h4>Poin bahasan</h4><p>Kelelahan puntir poros dapat berkembang dari retak kecil pada perubahan penampang atau permukaan yang cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal torsional adalah mekanisme kerusakan yang dipicu atau diperparah oleh puntiran berubah waktu, termasuk patah lelah, keausan sambungan, dan kerusakan kopling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jₑq = n²J; τₘₐₖₛ = 16T/(πd³).</p>
  <h4>Contoh &amp; latihan</h4><p>Inersia rotor motor sebesar J = 0,05 kg·m² dilihat melalui rasio transmisi n = 2, dengan n didefinisikan sebagai rasio kecepatan sisi referensi terhadap sisi rotor. Inersia ekuivalennya adalah Jₑq = 2² × 0,05 = 0,20 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Persamaan inersia ekuivalen mengandaikan transmisi kaku dan rasio kecepatan tetap.</p>
  <h4>Keterkaitan</h4><p>Prediksi mode gagal melengkapi batas tegangan dengan mengarahkan pemeriksaan pada lokasi dan komponen yang paling rentan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak adanya bunyi atau getaran yang terasa sebagai bukti bahwa tidak ada kerusakan lelah.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengaruh Kopling Fleksibel terhadap Frekuensi Torsional Sistem Transmisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaruh kopling fleksibel terhadap frekuensi torsional sistem transmisi secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pengaruh Kopling Fleksibel terhadap Frekuensi Torsional Sistem Transmisi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak pompa sentrifugal, kekakuan torsional kopling menentukan letak frekuensi alami relatif terhadap putaran operasi dan harmoniknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah frekuensi torsional hasil pemodelan memiliki pemisahan memadai dari frekuensi eksitasi yang relevan.</p>
  <h4>Poin bahasan</h4><p>Hitung frekuensi alami dengan inersia dan kekakuan dinamis kopling pada kondisi operasi yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan frekuensi adalah jarak relatif antara frekuensi alami torsional dan frekuensi eksitasi yang berpotensi memicu resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k_t(J_1 + J_2)/(J_1J_2)); f_n = ω_n/(2π); Pemisahan relatif = |f_n − f_e|/f_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk motor pompa dengan J_1 = 0,12 kg·m², J_2 = 0,30 kg·m², dan k_t = 1800 N·m/rad, diperoleh ω_n = √(1800 × 0,42/0,036) = √21000 ≈ 144,91 rad/s dan f_n ≈ 23,07 Hz. Nilai ini harus dibandingkan dengan spektrum eksitasi pompa dan putaran aktual sebelum dinyatakan aman.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia mengabaikan kelenturan poros terdistribusi, redaman, dan perubahan kekakuan kopling.</p>
  <h4>Keterkaitan</h4><p>Frekuensi yang lolos kriteria pemisahan tetap perlu diperiksa terhadap mode gagal kopling dan batas torsi katalog.</p>
  <h4>Kesalahan umum</h4><p>Menganggap faktor keamanan terhadap resonansi sama dengan faktor keamanan kekuatan material dapat menghasilkan keputusan yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Kopling Fleksibel terhadap Frekuensi Torsional Sistem Transmisi: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor bolak-balik, pulsasi torsi dapat membebani elemen elastomer berulang kali meskipun torsi rata-rata tampak wajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kerusakan yang dapat timbul ketika frekuensi sistem dan eksitasi berinteraksi dengan kemampuan kopling.</p>
  <h4>Poin bahasan</h4><p>Resonansi dapat menaikkan amplitudo sudut puntir dan torsi siklik.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme kerusakan fisik yang membuat kopling atau transmisi tidak lagi memenuhi fungsi dan batas operasi yang dirancang.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k_t(J_1 + J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor dengan J_1 = 0,40 kg·m², J_2 = 0,60 kg·m², dan k_t = 900 N·m/rad, ω_n = √(900 × 1,00/0,24) = √3750 ≈ 61,24 rad/s, sehingga f_n ≈ 9,75 Hz. Jika pulsasi torsi berulang berada dekat frekuensi tersebut, amplitudo respons dan pemanasan kopling perlu dievaluasi.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan frekuensi alami saja tidak memprediksi umur lelah atau temperatur.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan mode gagal menjadi masukan untuk pemilihan kopling, batas torsi puncak, dan kebutuhan pemantauan kondisi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan torsi rata-rata sebagai satu-satunya dasar pemilihan dapat mengabaikan torsi puncak dan siklus pembebanan kompresor.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 9</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Kopling Fleksibel terhadap Frekuensi Torsional Sistem Transmisi: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas sentrifugal berkecepatan variabel, pemilihan kopling perlu memakai data kekakuan torsional yang sesuai dengan kecepatan, suhu, dan torsi kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah informasi katalog pabrikan menjadi parameter yang dapat dipakai dalam evaluasi frekuensi torsional.</p>
  <h4>Poin bahasan</h4><p>Pastikan nilai kekakuan katalog bersifat statis atau dinamis dan periksa satuannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsional katalog adalah hubungan torsi terhadap perubahan sudut puntir yang dinyatakan pabrikan untuk konfigurasi dan kondisi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k_t(J_1 + J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas dengan J_1 = 0,08 kg·m², J_2 = 0,20 kg·m², dan kekakuan dinamis katalog k_t = 2500 N·m/rad, ω_n = √(2500 × 0,28/0,016) = √43750 ≈ 209,17 rad/s, sehingga f_n ≈ 33,29 Hz. Nilai katalog harus dikonfirmasi untuk suhu dan amplitudo operasi kipas.</p>
  <h4>Batas Cakupan</h4><p>Data katalog dapat berubah menurut frekuensi, amplitudo, temperatur, dan umur elemen.</p>
  <h4>Keterkaitan</h4><p>Hasil perhitungan dari katalog menjadi dasar pemeriksaan silang dan keputusan desain, bukan pengganti verifikasi seluruh sistem.</p>
  <h4>Kesalahan umum</h4><p>Memakai kekakuan statis sebagai kekakuan dinamis tanpa memastikan kesetaraannya dapat menggeser prediksi frekuensi alami.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Kopling Fleksibel terhadap Frekuensi Torsional Sistem Transmisi: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak ekstruder, hitungan tangan untuk segmen poros dapat dibandingkan dengan model numerik agar kekakuan dan satuan tidak salah dimasukkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi kewajaran parameter kekakuan poros dan frekuensi torsional sebelum analisis yang lebih rinci.</p>
  <h4>Poin bahasan</h4><p>Hitung momen inersia polar poros bulat pejal dari diameter aktual; Gunakan modulus geser dan panjang efektif sesuai material serta geometri.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah perbandingan independen untuk memastikan bahwa model dan hasil hitung berada pada kisaran yang konsisten secara fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1 + J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros ekstruder pejal memiliki d = 0,040 m, G = 80 × 10⁹ Pa, dan L = 0,80 m. I_p = π × 0,040⁴/32 ≈ 2,513 × 10⁻⁷ m⁴, sehingga k_t ≈ 80 × 10⁹ × 2,513 × 10⁻⁷/0,80 ≈ 25132,7 N·m/rad. Dengan J_1 = 0,10 kg·m² dan J_2 = 0,25 kg·m², ω_n = √(25132,7 × 0,35/0,025) ≈ 593,18 rad/s dan f_n ≈ 94,40 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hitungan ini menganggap poros seragam dan elastis linear.</p>
  <h4>Keterkaitan</h4><p>Nilai hitung tangan menyediakan acuan untuk memeriksa input dan keluaran model rotor yang lebih lengkap.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan mengubah diameter dari milimeter ke meter dapat mengubah I_p secara besar karena diameter berpangkat empat.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kopling Fleksibel terhadap Frekuensi Torsional Sistem Transmisi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada bangku uji gearbox, kesalahan menentukan sisi acuan rasio transmisi dapat membuat inersia refleksi dan prediksi frekuensi menjadi tidak konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan perakitan dan pemodelan sederhana yang mengubah respons torsional sistem transmisi.</p>
  <h4>Poin bahasan</h4><p>Nyatakan definisi rasio kecepatan sebelum memindahkan inersia antarsisi gearbox.</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia refleksi adalah inersia pada sisi acuan yang secara dinamis mewakili inersia pada sisi lain transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n² J; ω_n = √(k_t(J_1 + J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gearbox bangku uji, definisikan n = ω_out/ω_in = 0,25 dan inersia beban keluaran J = 4,00 kg·m². Inersia yang direfleksikan ke sisi masukan adalah J_eq = 0,25² × 4,00 = 0,25 kg·m². Dengan J_1 = 0,20 kg·m² dan k_t = 1000 N·m/rad, ω_n = √(1000 × 0,45/(0,20 × 0,25)) = √9000 ≈ 94,87 rad/s dan f_n ≈ 15,10 Hz.</p>
  <h4>Batas Cakupan</h4><p>Rumus refleksi mengasumsikan transmisi ideal dan rasio tetap.</p>
  <h4>Keterkaitan</h4><p>Ketepatan rasio dan inersia refleksi diperlukan sebelum membandingkan frekuensi hasil hitung dengan pengukuran bangku uji.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kebalikan rasio tanpa mengubah definisi n dapat menghasilkan nilai inersia refleksi yang salah.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Kopling Fleksibel terhadap Frekuensi Torsional Sistem Transmisi: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada genset diesel, keputusan akhir tentang kopling harus mempertimbangkan harmonik pembakaran, perubahan beban listrik, dan batas torsi puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum dasar teknis untuk menerima, mengubah, atau menolak konfigurasi kopling yang diusulkan.</p>
  <h4>Poin bahasan</h4><p>Tinjau hasil frekuensi alami bersama spektrum eksitasi mesin penggerak dan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah persetujuan konfigurasi berdasarkan pemeriksaan dinamis, kekuatan, kondisi operasi, dan persyaratan proyek yang terdokumentasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k_t(J_1 + J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk genset diesel dengan J_1 = 1,20 kg·m², J_2 = 0,80 kg·m², dan k_t = 3200 N·m/rad, ω_n = √(3200 × 2,00/0,96) = √6666,67 ≈ 81,65 rad/s dan f_n ≈ 13,00 Hz. Persetujuan kopling tetap bergantung pada perbandingan frekuensi ini dengan orde eksitasi mesin sepanjang rentang putaran.</p>
  <h4>Batas Cakupan</h4><p>Contoh dua inersia belum mencakup fleksibilitas poros engkol, variasi pembakaran antarsilinder, maupun respons transien.</p>
  <h4>Keterkaitan</h4><p>Keputusan yang terdokumentasi menghubungkan hasil perhitungan, data katalog, batas operasi, dan rencana verifikasi setelah pemasangan.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui komponen hanya karena frekuensi alami berada di luar satu titik putaran dapat mengabaikan lintasan percepatan dan harmonik lain.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Model Terpusat Jeffcott untuk Kecepatan Kritis Lateral Poros Bantalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model terpusat jeffcott untuk kecepatan kritis lateral poros bantalan secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Model Terpusat Jeffcott untuk Kecepatan Kritis Lateral Poros Bantalan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor kipas sentrifugal dengan cakram tipis di tengah bentang, pemeriksaan silang dimulai dengan membandingkan hasil model Jeffcott terhadap hitungan kekakuan dan massa secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan frekuensi kritis lateral dari hitungan tangan konsisten dengan model massa-terpusat dan poros lentur sederhana.</p>
  <h4>Poin bahasan</h4><p>Model menganggap massa rotor terkumpul pada satu cakram dan poros memberikan kekakuan lateral.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan kritis lateral adalah kecepatan putar saat frekuensi eksitasi sinkron satu kali putaran berimpit dengan frekuensi alami lateral rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); f_n = ω_n/(2π); n_cr = 60f_n</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas memiliki kekakuan lateral ekuivalen k = 4,00 × 10⁶ N/m dan massa cakram m = 25,0 kg. Maka ω_cr = √(4,00 × 10⁶/25,0) = 400 rad/s, f_n = 400/(2π) ≈ 63,66 Hz, dan n_cr ≈ 3 820 r/min.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini mengabaikan massa poros, redaman, ketidakisotropian bantalan, efek giroskopik, dan perubahan kekakuan terhadap kecepatan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menjadi acuan awal sebelum memakai model rotor yang memiliki beberapa cakram atau bentang poros bertingkat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap 400 rad/s sebagai 400 r/min.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Model Terpusat Jeffcott untuk Kecepatan Kritis Lateral Poros Bantalan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pompa proses yang baru selesai disejajarkan, pembacaan getaran tinggi di dekat putaran kerja dapat keliru dianggap sebagai bukti tunggal bahwa rotor tepat berada pada kecepatan kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesalahan penerapan model dari gejala lapangan yang memerlukan pemeriksaan tambahan.</p>
  <h4>Poin bahasan</h4><p>Model Jeffcott adalah pendekatan analitis, bukan pengganti pengukuran respons saat rotor beroperasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi saat asumsi model ideal dipakai tanpa memastikan bahwa batas, kekakuan, massa, dan kondisi bantalan mesin nyata cukup sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); f_n = ω_n/(2π)</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa dengan k ekuivalen 9,00 × 10⁶ N/m dan massa rotor 36,0 kg, perkiraan ω_cr = √(9,00 × 10⁶/36,0) = 500 rad/s dan f_n ≈ 79,58 Hz. Nilai ini adalah perkiraan model; angka tersebut tidak membuktikan bahwa puncak getaran lapangan pasti berasal dari resonansi.</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan tidak dapat mengidentifikasi sendiri kelonggaran, misalignment, rub, atau resonansi struktur fondasi.</p>
  <h4>Keterkaitan</h4><p>Jika prediksi dan pengukuran berbeda, evaluasi kondisi bantalan, kekakuan penumpu, serta bentuk modus sebelum mengubah komponen rotor.</p>
  <h4>Kesalahan umum</h4><p>Mengukur diameter poros di lokasi yang salah, memakai massa rotor tanpa cakram atau kopling yang relevan, dan mengabaikan kelonggaran bantalan dapat menghasilkan prediksi yang menyesatkan.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary) / API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>C. Model Terpusat Jeffcott untuk Kecepatan Kritis Lateral Poros Bantalan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Dalam pemilihan rotor blower berkecepatan tinggi, keputusan desain harus membandingkan kecepatan operasi, rentang transien, dan ketidakpastian kekakuan penumpu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alasan teknis untuk menerima, mengubah, atau menolak rancangan berdasarkan estimasi kecepatan kritis.</p>
  <h4>Poin bahasan</h4><p>Tetapkan kecepatan operasi kontinu dan rentang percepatan saat start serta coast-down.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pilihan rancangan yang didukung oleh estimasi dinamis, batas operasi, dan verifikasi terhadap kondisi mesin yang sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); f_n = ω_n/(2π)</p>
  <h4>Contoh &amp; latihan</h4><p>Poros Jeffcott bermassa cakram m = 18 kg dan kekakuan lentur k = 1,44 × 10⁶ N/m memiliki ω_cr = √(1,44×10⁶ / 18) = 282,8 rad/s (f_cr = 45,0 Hz, N_cr = 2.701 rpm). Latihan: hitung amplitudo pada 2.000 rpm jika eksentrisitas e = 0,05 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu margin universal yang dapat ditetapkan dari model Jeffcott saja.</p>
  <h4>Keterkaitan</h4><p>Keputusan menerima rancangan perlu diikuti verifikasi respons tak seimbang dan evaluasi kecepatan kritis pada konfigurasi penumpu aktual.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter poros hanya untuk menaikkan kecepatan kritis tanpa menilai tegangan, defleksi, umur bantalan, dan batas manufaktur dapat memindahkan masalah ke aspek lain.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>D. Model Terpusat Jeffcott untuk Kecepatan Kritis Lateral Poros Bantalan: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada lembar perhitungan rotor mesin uji, simbol yang konsisten mencegah massa dalam kilogram tertukar dengan momen inersia dalam kg·m².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan notasi dan satuan SI untuk parameter model lateral Jeffcott.</p>
  <h4>Poin bahasan</h4><p>Gunakan m untuk massa terpusat dalam kg; Gunakan k untuk kekakuan lateral dalam N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi adalah penamaan besaran fisik yang disertai satuan agar persamaan dan hasil perhitungan dapat ditafsirkan secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); f_n = ω_n/(2π); n_cr = 60f_n</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rotor mesin uji, m = 12 kg dan k = 1,08 × 10⁶ N/m memberi ω_cr = √(1,08 × 10⁶/12) = 300 rad/s. Frekuensinya f_n = 300/(2π) ≈ 47,75 Hz, setara dengan n_cr ≈ 2 865 r/min.</p>
  <h4>Batas Cakupan</h4><p>Radian secara dimensional tidak berdimensi, tetapi tetap dicantumkan pada rad/s untuk membedakan frekuensi sudut dari frekuensi dalam siklus per detik.</p>
  <h4>Keterkaitan</h4><p>Notasi ini melengkapi simbol torsional seperti k_t dan J, yang tidak boleh disamakan dengan kekakuan lateral k dan massa m.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan momen inersia polar sebagai massa translasi tanpa transformasi model adalah kesalahan dimensi dan fisik.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
  <details>
  <summary><h3>E. Model Terpusat Jeffcott untuk Kecepatan Kritis Lateral Poros Bantalan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Untuk rotor penggerak konveyor dengan cakram di tengah bentang, persamaan kerja menjelaskan hubungan antara gaya pemulih poros dan gerak lateral massa rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan dasar serta kondisi yang membuatnya layak dipakai sebagai pendekatan.</p>
  <h4>Poin bahasan</h4><p>Persamaan lateral tanpa redaman dan gaya luar adalah mẍ + kx = 0; Frekuensi alami sudut sistem adalah ω_n = √(k/m).</p>
  <h4>Definisi &amp; notasi</h4><p>Model Jeffcott terpusat merepresentasikan rotor sebagai massa cakram pada poros lentur dengan kekakuan lateral ekuivalen dan penumpu ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>mẍ + kx = 0; ω_n = √(k/m); f_n = ω_n/(2π)</p>
  <h4>Contoh &amp; latihan</h4><p>Rotor pompa bermassa m = 28 kg dengan k = 3,50 × 10⁶ N/m memiliki ω_cr = √(3,50×10⁶ / 28) = 353,6 rad/s (f_cr = 56,3 Hz, N_cr = 3.376 rpm). Latihan: hitung ω_cr jika massa cakram bertambah 20%.</p>
  <h4>Batas Cakupan</h4><p>Persamaan tersebut tidak mencakup redaman, gaya ketakseimbangan eksplisit, lentur terdistribusi, maupun kopling dinamis antara bidang lateral.</p>
  <h4>Keterkaitan</h4><p>Untuk memperkirakan respons di sekitar resonansi, tambahkan redaman dan gaya eksitasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan tanpa redaman untuk memprediksi amplitudo puncak aktual tidak tepat karena amplitudo resonansi bergantung pada redaman dan gaya eksitasi.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>F. Model Terpusat Jeffcott untuk Kecepatan Kritis Lateral Poros Bantalan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada desain poros penggerak mesin pengaduk, prosedur berurutan membantu menjaga ketertelusuran dari geometri poros hingga estimasi kecepatan kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan alur hitung awal yang dapat diperiksa ulang sebelum analisis rotor terperinci.</p>
  <h4>Poin bahasan</h4><p>Tentukan massa rotor yang dimodelkan sebagai massa terpusat; Tentukan kekakuan lateral ekuivalen poros dan penumpu untuk arah yang ditinjau.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah urutan penetapan data, evaluasi persamaan, konversi satuan, dan pemeriksaan kewajaran hasil.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); f_n = ω_n/(2π); n_cr = 60f_n</p>
  <h4>Contoh &amp; latihan</h4><p>Poros blower bermassa m = 14 kg dengan k = 2,94 × 10⁶ N/m memiliki ω_cr = √(2,94×10⁶ / 14) = 458,3 rad/s (f_cr = 72,9 Hz, N_cr = 4.376 rpm). Latihan: tentukan batas bawah zona superkritis 1,3·N_cr.</p>
  <h4>Batas Cakupan</h4><p>Ketelitian hasil bergantung pada mutu estimasi kekakuan ekuivalen dan kesesuaian massa terpusat dengan distribusi massa rotor.</p>
  <h4>Keterkaitan</h4><p>Jika data geometri poros digunakan untuk membangun kekakuan, pastikan kondisi tumpuan dan lokasi cakram tercermin pada model lentur yang dipilih.</p>
  <h4>Kesalahan umum</h4><p>Mencampur N/mm dengan N/m tanpa konversi menghasilkan kesalahan skala besar pada kecepatan kritis.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>G. Model Terpusat Jeffcott untuk Kecepatan Kritis Lateral Poros Bantalan: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada evaluasi grafik respons run-up turbin kecil, pembacaan sumbu frekuensi dan sumbu amplitudo perlu dipisahkan dari interpretasi puncak resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tabel atau grafik standar secara tertib dan menghubungkan hasilnya dengan prediksi model terpusat.</p>
  <h4>Poin bahasan</h4><p>Periksa satuan sumbu, skala linear atau logaritmik, dan arah pengukuran; Bedakan frekuensi dalam Hz dari kecepatan putar dalam r/min.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik respons menunjukkan perubahan besaran getaran terhadap frekuensi atau kecepatan, sedangkan tabel standar merangkum data dan definisi pengukuran yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_n = ω_n/(2π); n = 60f</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik run-up turbin kecil menunjukkan puncak pada 50,0 Hz. Kecepatan sinkron yang bersesuaian adalah n = 60 × 50,0 = 3 000 r/min. Nilai ini dapat dibandingkan dengan prediksi model, tetapi puncak grafik saja belum memastikan jenis sumber getaran.</p>
  <h4>Batas Cakupan</h4><p>Grafik yang resolusinya rendah, memakai penyaringan, atau berasal dari arah sensor berbeda dapat memberi lokasi puncak yang kurang presisi.</p>
  <h4>Keterkaitan</h4><p>Gunakan tabel definisi besaran dan prosedur pengukuran standar untuk memastikan data pembanding berasal dari kondisi dan satuan yang sepadan.</p>
  <h4>Kesalahan umum</h4><p>Membaca frekuensi 50 Hz sebagai 50 r/min mengabaikan konversi antara siklus per detik dan putaran per menit.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengaruh Kekakuan Bantalan terhadap Kecepatan Kritis Lateral Poros</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaruh kekakuan bantalan terhadap kecepatan kritis lateral poros secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pengaruh Kekakuan Bantalan terhadap Kecepatan Kritis Lateral Poros: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor pompa sentrifugal yang ditumpu dua bantalan, kekakuan lateral bantalan menentukan seberapa besar gaya radial diperlukan untuk menghasilkan simpangan tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kekakuan bantalan dari kekakuan poros dan mengenali satuan besaran yang digunakan dalam perhitungan kecepatan kritis lateral.</p>
  <h4>Poin bahasan</h4><p>Kekakuan lateral k menyatakan rasio gaya radial terhadap perpindahan lateral dan bersatuan N/m; M adalah massa modal rotor dalam kg.</p>
  <h4>Definisi &amp; notasi</h4><p>k_b = Kekakuan radial bantalan, N/m; k_eq = Kekakuan lateral ekuivalen yang terlihat oleh modus rotor, N/m; M = Massa modal lateral, kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k_eq/M); f_cr = ω_cr/(2π); N_cr = 60f_cr.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rotor pompa dengan M = 18 kg dan k_eq = 1,8 × 10⁶ N/m, ω_cr = √(1,8 × 10⁶/18) = 316,23 rad/s, f_cr = 316,23/(2π) = 50,33 Hz, dan N_cr = 60 × 50,33 = 3.020 rpm.</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan ini menganggap kekakuan linear dan tidak membedakan kekakuan bantalan pada arah horizontal dan vertikal.</p>
  <h4>Keterkaitan</h4><p>Besaran dan satuan ini menjadi dasar penyusunan persamaan pada subbab B serta pemeriksaan satuan pada setiap tahap analisis.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan frekuensi dalam Hz ke rumus yang memerlukan rad/s tanpa mengalikan 2π.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Kekakuan Bantalan terhadap Kecepatan Kritis Lateral Poros: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor berporos pendek, bantalan dan poros dapat diperlakukan sebagai elemen elastis yang bersama-sama menentukan kekakuan efektif bagi gerak lateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan pendekatan kecepatan kritis dan asumsi yang membatasi penerapannya pada model rotor sederhana.</p>
  <h4>Poin bahasan</h4><p>Untuk model massa dan pegas ekuivalen, frekuensi kritis meningkat ketika kekakuan efektif bertambah dan menurun ketika massa modal bertambah; Jika kelenturan poros dan bantalan tersusun dalam lintasan gaya yang sama, kekakuan ekuivalen dua elemen dapat dihitung dengan hubungan seri; Persamaan satu modus tidak menggantikan analisis eigen untuk rotor fleksibel dengan banyak cakram, bentang, atau bantalan; Redaman memengaruhi amplitudo dan respons resonansi, tetapi tidak muncul dalam bentuk frekuensi alami tak teredam yang sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>k_s = Kekakuan lateral ekuivalen poros, N/m; k_b = Kekakuan lateral bantalan pada arah yang dianalisis, N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k_eq/M); f_cr = ω_cr/(2π); 1/k_eq = 1/k_s + 1/k_b untuk elemen elastis seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja dengan kekakuan lentur k_s = 3,0 × 10⁶ N/m ditumpu bantalan dengan kekakuan radial k_b = 6,0 × 10⁶ N/m dan massa rotor M = 25 kg. Kekakuan seri ekuivalen 1/k_eq = 1/(3,0×10⁶) + 1/(6,0×10⁶) memberi k_eq = 2,0 × 10⁶ N/m, sehingga ω_cr = √(2,0×10⁶ / 25) = 282,84 rad/s (f_cr = 45,02 Hz, N_cr = 2.701 rpm). Latihan: hitung N_cr jika k_b turun menjadi 3,0 × 10⁶ N/m.</p>
  <h4>Batas Cakupan</h4><p>Penggabungan seri hanya tepat bila elemen mengalami gaya yang sama dan simpangannya menjumlah pada lintasan yang dimodelkan; susunan bantalan nyata dapat memerlukan matriks kekakuan.</p>
  <h4>Keterkaitan</h4><p>Asumsi persamaan ini menentukan apakah prosedur hitung sederhana pada subbab C layak digunakan atau perlu diganti dengan model rotor yang lebih lengkap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kekakuan bantalan sebagai satu-satunya kekakuan sistem dapat menghasilkan prediksi keliru bila kelenturan poros atau rumah bantalan berarti.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Kekakuan Bantalan terhadap Kecepatan Kritis Lateral Poros: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Untuk kipas industri dengan rotor kaku dan dua bantalan, perhitungan awal dapat dilakukan dengan massa modal dan kekakuan lateral ekuivalen yang mewakili modus pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan urutan perhitungan yang dapat ditelusuri dari data masukan hingga kecepatan kritis dalam rpm.</p>
  <h4>Poin bahasan</h4><p>Tentukan massa modal rotor dan kekakuan lateral efektif pada kondisi kerja yang relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>M = Massa modal kipas yang digunakan dalam pendekatan satu modus, kg; k_eq = Kekakuan lateral ekuivalen sistem poros dan bantalan, N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k_eq/M); f_cr = ω_cr/(2π); N_cr = 60f_cr.</p>
  <h4>Contoh &amp; latihan</h4><p>Rotor kompresor bermassa M = 32 kg memiliki k_s = 4,5 × 10⁶ N/m dan bantalan luncur k_b = 2,25 × 10⁶ N/m, menghasilkan k_eq = 1,5 × 10⁶ N/m. Kecepatan kritis lateral menjadi ω_cr = √(1,5×10⁶ / 32) = 216,51 rad/s (f_cr = 34,46 Hz, N_cr = 2.068 rpm). Latihan: tentukan persentase penurunan N_cr terhadap kasus bantalan kaku (k_b tak hingga).</p>
  <h4>Batas Cakupan</h4><p>Hasil merupakan estimasi awal dan tidak memasukkan giroskopik, perubahan kekakuan terhadap kecepatan, kopling antarbidang, atau ketidakselarasan.</p>
  <h4>Keterkaitan</h4><p>Nilai hasil hitung dapat dibandingkan dengan data pabrikan atau kurva pada subbab D sebelum dipakai untuk pemeriksaan batas operasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan membulatkan ω_cr terlalu dini karena pembulatan berulang dapat menggeser nilai frekuensi dan rpm yang dilaporkan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Kekakuan Bantalan terhadap Kecepatan Kritis Lateral Poros: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada turbin kecil, tabel pabrikan dapat memberikan kekakuan bantalan menurut beban dan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara memilih data kekakuan dari tabel atau grafik serta menilai konsistensinya dengan perhitungan frekuensi kritis.</p>
  <h4>Poin bahasan</h4><p>Periksa judul tabel, arah kekakuan, satuan, temperatur, beban, dan kecepatan yang menjadi dasar data.</p>
  <h4>Definisi &amp; notasi</h4><p>k_b = Kekakuan radial bantalan yang dibaca dari tabel atau kurva, N/m; M = Massa modal untuk kondisi rotor yang sama dengan analisis, kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k_eq/M); f_cr = ω_cr/(2π); Interpolasi linear: y = y₁ + [(x − x₁)/(x₂ − x₁)](y₂ − y₁).</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva pabrikan untuk turbin tertentu menunjukkan k_eq = 1,0 × 10⁶ N/m pada kondisi yang dipilih, sedangkan massa modalnya M = 16 kg. Estimasi frekuensi sudutnya ω_cr = √(1,0 × 10⁶/16) = 250 rad/s, sehingga f_cr = 250/(2π) = 39,79 Hz. Angka kurva hanya boleh digunakan bila konfigurasi dan kondisi turbin sesuai.</p>
  <h4>Batas Cakupan</h4><p>Interpolasi linear dapat kurang akurat bila karakteristik bantalan berubah tajam terhadap kecepatan, beban, temperatur, atau rezim pelumasan.</p>
  <h4>Keterkaitan</h4><p>Data tabel yang telah diverifikasi menyediakan masukan k_eq untuk perhitungan subbab C dan menjadi dasar pemeriksaan margin pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil angka kekakuan tanpa memeriksa satuan atau arah radial dapat menyebabkan hasil frekuensi kritis yang tidak mewakili kondisi mesin.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kekakuan Bantalan terhadap Kecepatan Kritis Lateral Poros: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada blower proses yang beroperasi dekat rentang putaran tinggi, keputusan batas aman harus mempertimbangkan jarak antara kecepatan operasi dan kecepatan kritis, bukan hanya nilai frekuensi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai pemisahan kecepatan operasi dari kecepatan kritis serta menjelaskan penggunaan faktor keamanan secara kontekstual.</p>
  <h4>Poin bahasan</h4><p>Hitung rasio pemisahan kecepatan sebagai perbandingan kecepatan kritis terhadap kecepatan operasi maksimum yang ditinjau.</p>
  <h4>Definisi &amp; notasi</h4><p>N_cr = Kecepatan kritis lateral, rpm; N_op = Kecepatan operasi yang digunakan sebagai pembanding, rpm.</p>
  <h4>Rumus &amp; prosedur</h4><p>SF = N_cr/N_op; ω_cr = √(k_eq/M); N_cr = 60ω_cr/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk blower dengan M = 20 kg dan k_eq = 1,9739 × 10⁶ N/m, ω_cr = √(1,9739 × 10⁶/20) = 314,16 rad/s, sehingga N_cr = 60 × 314,16/(2π) = 3.000 rpm. Jika N_op = 2.400 rpm, SF = 3.000/2.400 = 1,25.</p>
  <h4>Batas Cakupan</h4><p>Nilai SF = 1,25 pada contoh adalah hasil rasio, bukan batas penerimaan universal.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini memakai frekuensi kritis dari perhitungan atau data yang telah diverifikasi pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan mesin aman hanya karena SF melebihi suatu angka umum mengabaikan toleransi kekakuan, perubahan kondisi bantalan, dan amplitudo respons.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Diagram Campbell Tingkat Pengantar untuk Poros Berputar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas diagram campbell tingkat pengantar untuk poros berputar secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Diagram Campbell Tingkat Pengantar untuk Poros Berputar: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak konveyor dengan motor dan drum bermassa inersia berbeda, diagram Campbell memperlihatkan frekuensi alami sebagai garis mendatar dan frekuensi eksitasi sebagai garis yang berubah terhadap putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca sumbu, garis frekuensi alami, dan garis harmonik agar titik potong yang berpotensi menimbulkan resonansi dapat dikenali.</p>
  <h4>Poin bahasan</h4><p>Sumbu horizontal biasanya menyatakan kecepatan putar, sedangkan sumbu vertikal menyatakan frekuensi dalam Hz atau rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram Campbell adalah grafik yang membandingkan frekuensi alami sistem dengan frekuensi eksitasi sebagai fungsi kecepatan putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iₚ = πd⁴/32; kₜ = G·Iₚ/L; ωₙ = √(kₜ(J₁+J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros baja dengan G = 80 GPa, d = 0,020 m, L = 0,80 m, J₁ = 0,080 kg·m², dan J₂ = 0,020 kg·m², Iₚ = π(0,020)⁴/32 = 1,5708 × 10⁻⁸ m⁴ dan kₜ = 80 × 10⁹ × 1,5708 × 10⁻⁸/0,80 = 1570,8 N·m/rad. Maka ωₙ = √(1570,8(0,080+0,020)/(0,080×0,020)) = 313,3 rad/s dan fₙ = 313,3/(2π) = 49,9 Hz. Pada 3000 rpm, eksitasi 1× adalah 50,0 Hz, sehingga garis 1× berada dekat frekuensi alami tersebut.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia mengabaikan kelenturan kopling, redaman, serta distribusi massa dan kekakuan sepanjang poros.</p>
  <h4>Keterkaitan</h4><p>Pembacaan titik potong menjadi dasar untuk menilai jarak operasi terhadap resonansi dan menentukan kebutuhan pemeriksaan respons dinamis.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan Hz dengan rad/s saat menggambar garis frekuensi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 7</p>
  </details>
  <details>
  <summary><h3>B. Diagram Campbell Tingkat Pengantar untuk Poros Berputar: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal yang beroperasi pada rentang putaran lebar, batas aman perlu diperiksa terhadap seluruh rentang kecepatan, termasuk saat akselerasi dan deselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jarak antara frekuensi eksitasi dan frekuensi alami sebagai dasar penyaringan risiko resonansi.</p>
  <h4>Poin bahasan</h4><p>Tentukan rentang kecepatan kontinu, kecepatan transien, dan harmonik yang relevan sebelum menilai jarak frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pemisahan adalah ukuran relatif jarak antara frekuensi alami dan frekuensi eksitasi yang ditinjau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor pemisahan = |fₙ − fₑ|/fₙ; fₑ = N/60 untuk eksitasi 1×, dengan N dalam rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa memiliki frekuensi alami terukur 48 Hz dan kecepatan operasi kontinu 1800 rpm. Eksitasi 1× adalah 1800/60 = 30 Hz. Dengan definisi faktor pemisahan = |fₙ − fₑ|/fₙ, nilainya adalah |48−30|/48 = 0,375 atau 37,5%. Nilai ini hanya hasil perhitungan jarak; kelayakannya tetap harus dibandingkan dengan kriteria proyek yang berlaku.</p>
  <h4>Batas Cakupan</h4><p>Faktor pemisahan tidak menggambarkan amplitudo getaran, tegangan siklik, atau pengaruh redaman.</p>
  <h4>Keterkaitan</h4><p>Hasil pembacaan diagram Campbell pada subbab A dapat dipakai untuk memilih pasangan frekuensi alami dan frekuensi eksitasi yang perlu dievaluasi jaraknya.</p>
  <h4>Kesalahan umum</h4><p>Menyebut suatu persentase sebagai batas aman universal tanpa merujuk kriteria kontrak atau standar yang berlaku.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>C. Diagram Campbell Tingkat Pengantar untuk Poros Berputar: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangkaian mesin diesel dan alternator, torsi periodik dapat memicu tegangan puntir berulang pada bagian poros yang memiliki konsentrasi tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perpotongan frekuensi pada diagram dengan mekanisme kerusakan yang perlu dicegah.</p>
  <h4>Poin bahasan</h4><p>Resonansi torsional dapat meningkatkan amplitudo sudut puntir dan tegangan siklik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelelahan torsional adalah kerusakan akibat tegangan geser berulang yang dapat berkembang menjadi retak dan patah.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ = T·r/Iₚ; Iₚ = πd⁴/32; kₜ = G·Iₚ/L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros padat berdiameter 0,040 m yang menerima torsi bolak-balik 500 N·m, r = 0,020 m dan Iₚ = π(0,040)⁴/32 = 2,5133 × 10⁻⁷ m⁴. Tegangan geser nominal adalah τ = 500×0,020/(2,5133×10⁻⁷) = 39,8 MPa. Nilai nominal ini belum memasukkan faktor konsentrasi tegangan pada alur atau bahu poros.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan nominal tidak memprediksi umur lelah tanpa riwayat beban, sifat material, kondisi permukaan, geometri detail, dan faktor lingkungan.</p>
  <h4>Keterkaitan</h4><p>Titik potong pada diagram menunjukkan kondisi frekuensi yang perlu diprioritaskan dalam evaluasi tegangan, inspeksi, dan pengendalian operasi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan poros aman hanya karena tegangan rata-rata berada di bawah kekuatan luluh.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>D. Diagram Campbell Tingkat Pengantar untuk Poros Berputar: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada kotak roda gigi pengangkat, pilihan kopling dan rasio transmisi mengubah inersia yang terlihat dari sisi motor sehingga perlu dievaluasi bersama karakteristik kekakuan komponen katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan data inersia dan kekakuan pabrikan secara konsisten untuk memperkirakan perubahan frekuensi alami sistem.</p>
  <h4>Poin bahasan</h4><p>Periksa apakah inersia katalog dinyatakan pada sisi masukan atau keluaran komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia ekuivalen adalah inersia komponen yang dirujuk ke poros tertentu melalui rasio transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n²J; ωₙ = √(kₜ(J₁+J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Katalog roda gigi mencantumkan inersia keluaran J = 0,012 kg·m² dan rasio kecepatan n = 3 antara sisi keluaran dan sisi motor. Inersia yang dirujuk ke sisi motor adalah J_eq = 3²×0,012 = 0,108 kg·m². Jika inersia motor J₁ = 0,040 kg·m² dan kekakuan torsional ekuivalen kopling serta poros kₜ = 5000 N·m/rad, maka ωₙ = √(5000(0,040+0,108)/(0,040×0,108)) = 413,8 rad/s dan fₙ = 413,8/(2π) = 65,9 Hz.</p>
  <h4>Batas Cakupan</h4><p>Rumus inersia ekuivalen mengasumsikan rasio transmisi ideal dan tidak mencakup kelenturan gigi, kelonggaran, redaman, atau perubahan kekakuan akibat beban.</p>
  <h4>Keterkaitan</h4><p>Frekuensi alami hasil estimasi dapat ditempatkan pada diagram Campbell untuk menilai apakah komponen yang dipilih mendekatkan sistem ke garis eksitasi operasi.</p>
  <h4>Kesalahan umum</h4><p>Merujuk inersia katalog ke poros yang keliru atau menerapkan kuadrat rasio dengan arah transformasi yang salah.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>E. Diagram Campbell Tingkat Pengantar untuk Poros Berputar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor pengaduk berporos panjang, estimasi hitungan tangan berguna untuk memeriksa apakah hasil perangkat lunak berada pada orde besaran yang masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun pemeriksaan independen sederhana atas kekakuan puntir poros dan frekuensi alami torsional.</p>
  <h4>Poin bahasan</h4><p>Gunakan geometri aktual pada bagian poros yang benar-benar memikul puntiran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah perbandingan hasil dari pendekatan yang berbeda untuk menemukan kesalahan input atau asumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iₚ = πd⁴/32; kₜ = G·Iₚ/L; ωₙ = √(kₜ(J₁+J₂)/(J₁J₂)); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros baja dengan G = 80 GPa, d = 0,030 m, dan L = 1,20 m, Iₚ = π(0,030)⁴/32 = 7,9522 × 10⁻⁸ m⁴, sehingga kₜ = 80 × 10⁹×7,9522 × 10⁻⁸/1,20 = 5301,5 N·m/rad. Dengan J₁ = 0,050 kg·m² dan J₂ = 0,030 kg·m², ωₙ = √(5301,5(0,050+0,030)/(0,050×0,030)) = 531,7 rad/s dan fₙ = 531,7/(2π) = 84,6 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hitungan tangan ini menganggap poros bulat pejal, seragam, elastis, dan terwakili oleh dua inersia.</p>
  <h4>Keterkaitan</h4><p>Nilai frekuensi hasil pemeriksaan silang dapat dibandingkan dengan lokasi mode pada diagram Campbell dan hasil perangkat lunak.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan diameter dalam milimeter ke rumus SI tanpa konversi ke meter.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 9</p>
  </details>
  <details>
  <summary><h3>F. Diagram Campbell Tingkat Pengantar untuk Poros Berputar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada bengkel servis kipas industri, ketidakseimbangan rotor dapat memunculkan getaran yang kemudian keliru dianggap sebagai resonansi torsional hanya karena nilainya meningkat pada putaran tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pemeriksaan diagram Campbell dari pengamatan bengkel yang belum mengidentifikasi arah dan jenis getaran.</p>
  <h4>Poin bahasan</h4><p>Catat kecepatan aktual, lokasi sensor, arah pengukuran, dan kondisi beban saat mengambil data.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan kritis lateral adalah kondisi ketika frekuensi eksitasi berdekatan dengan frekuensi alami lentur rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); fₙ = ωₙ/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai pemeriksaan lateral sederhana untuk rotor kipas, misalkan kekakuan tumpuan efektif k = 2,0 × 10⁶ N/m dan massa efektif m = 50 kg. Maka ω_cr = √(2,0 × 10⁶/50) = √40000 = 200 rad/s dan fₙ = 200/(2π) = 31,8 Hz. Hasil ini mengestimasi frekuensi alami lateral sederhana, bukan frekuensi alami torsional.</p>
  <h4>Batas Cakupan</h4><p>Model massa dan pegas tunggal tidak mewakili seluruh dinamika rotor, tumpuan, fondasi, atau kopling.</p>
  <h4>Keterkaitan</h4><p>Pembedaan jenis getaran mencegah salah tafsir saat hasil pengukuran lapangan dibandingkan dengan garis pada diagram Campbell.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap kenaikan getaran radial sebagai bukti resonansi torsional.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemeriksaan Awal Kecepatan Kritis dengan Aturan Praktis Buku 04 sebagai Pembanding</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemeriksaan awal kecepatan kritis dengan aturan praktis buku 04 sebagai pembanding secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pemeriksaan Awal Kecepatan Kritis dengan Aturan Praktis Buku 04 sebagai Pembanding: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak pompa sentrifugal, angka kecepatan maksimum pada katalog kopling tidak otomatis menjamin bahwa frekuensi alami torsional poros berada di luar rentang operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai data katalog komponen sebagai masukan untuk pemeriksaan awal, bukan sebagai pengganti analisis torsional sistem lengkap.</p>
  <h4>Poin bahasan</h4><p>Catat kekakuan torsional kopling, momen inersia tiap komponen, rentang putaran, dan konfigurasi pemasangan sebagaimana dinyatakan pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan kritis torsional adalah putaran ketika salah satu orde eksitasi torsi berdekatan dengan frekuensi alami torsional sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Poros jepit-bebas satu inersia: ω_n = √(k_t / J); dua inersia: ω_n = √(k_t(J_1+J_2)/(J_1 J_2)), dengan k_t = G·I_p/L.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja berdiameter d = 0,020 m (I_p = π(0,020)⁴/32 = 1,571 × 10⁻⁸ m⁴), panjang L = 0,50 m, dan G = 80 GPa memiliki kekakuan torsi k_t = 80×10⁹ × 1,571×10⁻⁸ / 0,50 = 2.513,3 N·m/rad. Dengan inersia rotor J = 0,05 kg·m², frekuensi alami torsional ω_n = √(2.513,3 / 0,05) = 224,20 rad/s (f_n = 35,68 Hz). Latihan: hitung f_n jika diameter poros diperbesar menjadi 0,025 m.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan menyederhanakan kopling dan poros menjadi satu kekakuan tanpa redaman serta menganggap kedua inersia terkonsentrasi. Data katalog yang tidak menyatakan kekakuan dinamis perlu dikonfirmasi kepada pabrikan.</p>
  <h4>Keterkaitan</h4><p>Gunakan hasil sebagai penyaringan sebelum analisis model berderajat kebebasan lebih banyak dan sebelum menetapkan margin terhadap orde eksitasi pompa.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memakai batas putaran mekanis kopling sebagai bukti bahwa resonansi torsional tidak mungkin terjadi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan Awal Kecepatan Kritis dengan Aturan Praktis Buku 04 sebagai Pembanding: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas sentrifugal dengan motor induksi, pemeriksaan silang perlu memisahkan estimasi lentur poros dari hitungan torsional agar dua jenis resonansi tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kewajaran hasil aturan praktis dengan model hitungan tangan sederhana dan memperjelas batas makna tiap hasil.</p>
  <h4>Poin bahasan</h4><p>Gunakan model massa-pegas untuk estimasi lateral hanya jika kekakuan ekuivalen dan massa efektif dapat dibenarkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah perbandingan dua pendekatan yang didasarkan pada model fisik dan asumsi yang dinyatakan, bukan sekadar pencocokan dua angka.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai estimasi lateral sederhana kipas, misalkan kekakuan ekuivalen k = 2,0 × 10⁶ N/m dan massa efektif m = 50 kg. Diperoleh ω_cr = √(2,0 × 10⁶/50) = 200 rad/s, f_n = 200/(2π) ≈ 31,83 Hz, atau sekitar 1.910 putaran/menit untuk eksitasi satu kali per putaran. Nilai ini tidak dapat langsung dipakai sebagai frekuensi alami torsional.</p>
  <h4>Batas Cakupan</h4><p>Model massa-pegas tunggal mengabaikan bentuk modus, kelenturan bantalan, redaman, dan distribusi massa.</p>
  <h4>Keterkaitan</h4><p>Jika aturan praktis Buku 04 memberikan indikasi berbeda, telusuri lebih dulu apakah aturan itu membahas mode lateral atau torsional serta apakah kondisi tumpuannya sebanding.</p>
  <h4>Kesalahan umum</h4><p>Mencampur ω_cr lateral dengan ω_n torsional menghasilkan pemeriksaan silang yang tidak bermakna meskipun keduanya memiliki satuan rad/s.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan Awal Kecepatan Kritis dengan Aturan Praktis Buku 04 sebagai Pembanding: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin penggiling dengan sabuk, perubahan tegangan sabuk dan pemasangan puli dapat mengubah kondisi dinamis sekaligus menyamarkan gejala getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kekeliruan lapangan yang membuat hasil pemeriksaan awal tidak mewakili konfigurasi mesin yang benar-benar beroperasi.</p>
  <h4>Poin bahasan</h4><p>Verifikasi putaran aktual dengan takometer, bukan hanya mengandalkan nilai pada pelat nama motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penggunaan data, model, atau aturan praktis yang tidak sesuai dengan keadaan mesin aktual, sehingga kesimpulannya tidak dapat diandalkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_t = G·I_p/L; I_p = πd⁴/32.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja d = 0,030 m (I_p = 7,952 × 10⁻⁸ m⁴, G = 80 GPa) yang panjang efektifnya salah diukur sebagai L = 0,40 m alih-alih L = 0,55 m menghasilkan k_t semu = 15.904 N·m/rad, padahal k_t aktual = 11.567 N·m/rad (galat kekakuan +37,5% dan galat f_n +17,3%). Latihan: hitung selisih f_n untuk J_1 = 0,20 kg·m² dan J_2 = 0,30 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan bengkel tidak menggantikan pengukuran bentuk modus atau analisis ketika mesin memiliki beberapa poros, puli, kopling, dan sumber eksitasi yang saling berinteraksi.</p>
  <h4>Keterkaitan</h4><p>Hasil inspeksi fisik menjadi dasar pembaruan parameter model sebelum hitungan aturan praktis dibandingkan dengan pengukuran getaran.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tegangan sabuk untuk meredakan getaran tanpa mengidentifikasi sumbernya dapat menambah beban bantalan dan menghasilkan kondisi uji yang tidak konsisten.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan Awal Kecepatan Kritis dengan Aturan Praktis Buku 04 sebagai Pembanding: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor resiprokal, keputusan desain perlu memperhitungkan pulsa torsi, orde operasi, dan kemungkinan perubahan konfigurasi setelah komponen bantu dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan keputusan desain berdasarkan risiko resonansi dan mutu data, bukan semata-mata karena hasil hitungan awal tampak jauh dari putaran nominal.</p>
  <h4>Poin bahasan</h4><p>Pertahankan desain bila pemisahan frekuensi memadai untuk seluruh rentang operasi dan ketidakpastian parameter telah dinilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan konfigurasi yang dapat diterima setelah frekuensi alami, eksitasi, ketidakpastian, batas komponen, dan kondisi operasi diperiksa bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Aturan praktis Buku 04 memperkirakan defleksi statis δ_st = 0,18 mm pada poros pompa, menghasilkan N_cr ≈ 30/√0,00018 = 2.236 rpm, sedangkan model Jeffcott (m = 18 kg, k = 9,87 × 10⁵ N/m) memberi N_cr = 2.235 rpm. Latihan: hitung batas kecepatan kerja aman 0,70·N_cr.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu margin pemisahan universal yang berlaku untuk semua mesin.</p>
  <h4>Keterkaitan</h4><p>Aturan praktis Buku 04 berperan sebagai pembanding awal.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui desain hanya karena satu frekuensi alami berada di luar putaran nominal mengabaikan rentang operasi, harmonik, dan transien.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan Awal Kecepatan Kritis dengan Aturan Praktis Buku 04 sebagai Pembanding: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada poros pengaduk tangki, pencatatan notasi yang konsisten mencegah kekakuan torsi tertukar dengan kekakuan translasi saat data desain dipindahkan antarlembar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan makna simbol dan satuan yang diperlukan untuk membaca hasil pemeriksaan awal secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Gunakan k_t untuk kekakuan torsional dalam N·m/rad dan k untuk kekakuan translasi dalam N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi adalah simbol ringkas untuk besaran fisik, sedangkan satuan menyatakan dimensi pengukurannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = 2πf_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros penggerak konveyor memiliki f_n = 28,0 Hz (1.680 rpm) dan putaran kerja 1.450 rpm (rasio r = 0,863). Karena masuk zona bahaya 0,80-1,20, diameter poros dinaikkan dari 32 mm ke 38 mm sehingga k_t naik (38/32)⁴ = 1,99 kali dan f_n naik menjadi 39,5 Hz (r = 0,612). Latihan: hitung margin pemisahan baru.</p>
  <h4>Batas Cakupan</h4><p>Simbol dapat berbeda antarstandar atau perangkat lunak; definisi lokal harus diperiksa sebelum menggabungkan tabel, spesifikasi, dan hasil analisis.</p>
  <h4>Keterkaitan</h4><p>Konsistensi notasi menjadi prasyarat untuk memeriksa persamaan kerja serta menelusuri kesalahan satuan pada hitungan tangan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan I_p seolah-olah sama dengan J adalah kekeliruan dimensi dan fisika: I_p menggambarkan geometri penampang, sedangkan J menggambarkan distribusi massa terhadap sumbu putar.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
  <details>
  <summary><h3>F. Pemeriksaan Awal Kecepatan Kritis dengan Aturan Praktis Buku 04 sebagai Pembanding: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada reduktor mesin ekstrusi, persamaan kerja harus mengikuti arah refleksi inersia dan definisi rasio transmisi yang dipakai dalam model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan dasar dan asumsi yang membuat penyaringan kecepatan kritis dapat digunakan secara bertanggung jawab.</p>
  <h4>Poin bahasan</h4><p>Model dua inersia menganggap poros penghubung memiliki kekakuan torsional terkonsentrasi dan kedua inersia terhubung melalui elemen elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah hubungan matematis yang dipakai untuk menghitung frekuensi alami dari kekakuan dan inersia, dengan asumsi model dinyatakan secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_t = G·I_p/L; I_p = πd⁴/32; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); J_eq = n²J; f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel 4-silinder berputar pada 1.500 rpm (25,0 Hz) menghasilkan eksitasi orde ke-2 sebesar 50,0 Hz. Jika frekuensi alami torsional sistem poros f_n = 48,5 Hz, rasio eksitasi r = 50,0/48,5 = 1,031 memicu resonansi. Latihan: tentukan f_n target agar r ≤ 0,75.</p>
  <h4>Batas Cakupan</h4><p>Persamaan dasar tidak dengan sendirinya mencakup kelenturan gigi, backlash, redaman material, variasi kekakuan kopling, atau eksitasi periodik. Sistem demikian mungkin membutuhkan model berparameter terdistribusi atau analisis numerik.</p>
  <h4>Keterkaitan</h4><p>Persamaan ini menyediakan kerangka hitungan tangan yang dapat dibandingkan dengan aturan praktis Buku 04 dan hasil model yang lebih lengkap.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus inersia refleksi tanpa mendefinisikan rasio dan sisi acuan dapat membalik faktor kuadrat dan menggeser frekuensi hasil secara besar.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>G. Pemeriksaan Awal Kecepatan Kritis dengan Aturan Praktis Buku 04 sebagai Pembanding: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak konveyor bergigi, prosedur berurutan membantu memastikan rasio transmisi dan inersia yang dipakai dalam estimasi torsional berasal dari sisi acuan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan urutan hitung yang dapat diaudit untuk penyaringan awal sebelum analisis sistem yang lebih rinci.</p>
  <h4>Poin bahasan</h4><p>Gambarkan lintasan torsi dan tandai komponen yang terlibat; Tentukan sisi acuan, rasio transmisi, serta inersia yang direfleksikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung langkah demi langkah adalah urutan terdokumentasi dari identifikasi model hingga penilaian hasil, dengan satuan dan asumsi yang dapat diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; J_eq = n²J; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penyaringan konveyor bergigi, ambil n = 2, inersia komponen pada sisi berkecepatan lebih rendah J = 0,010 kg·m², sehingga inersia yang direfleksikan ke sisi acuan adalah J_eq = 2² × 0,010 = 0,040 kg·m². Jika inersia sisi lainnya 0,090 kg·m² dan kekakuan poros k_t = 1.000 N·m/rad, maka ω_n = √(1.000(0,040 + 0,090)/(0,040 × 0,090)) ≈ 190,0 rad/s. Frekuensinya f_n = 190,0/(2π) ≈ 30,2 Hz.</p>
  <h4>Batas Cakupan</h4><p>Contoh memakai model dua inersia tanpa redaman dan menganggap kekakuan poros sudah diketahui.</p>
  <h4>Keterkaitan</h4><p>Urutan tersebut menghubungkan data geometri, refleksi inersia, frekuensi alami, dan aturan praktis menjadi pemeriksaan awal yang dapat ditinjau ulang.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan f_n dalam Hz sebagai putaran per menit tanpa mengalikan frekuensi dengan 60 dan tanpa memperhitungkan orde eksitasi dapat menyesatkan keputusan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengukuran Getaran Torsional dengan Strain Gauge Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran getaran torsional dengan strain gauge sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pengukuran Getaran Torsional dengan Strain Gauge Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada poros pompa sentrifugal berdiameter 30 mm, keputusan desain akhir adalah memasang dua strain gauge pada ±45° terhadap sumbu poros, menghubungkannya sebagai jembatan penuh, lalu mengirimkan data melalui telemetri nirkabel. Susunan ±45° peka terhadap regangan geser akibat torsi, sedangkan jembatan penuh membantu menekan pengaruh suhu dan regangan lentur seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan susunan sensor dan metode akuisisi yang sesuai untuk mengukur torsi dinamis pada poros berputar tanpa mengganggu operasi pompa.</p>
  <h4>Poin bahasan</h4><p>Gunakan gauge yang sesuai dengan material poros dan rentang regangan yang diperkirakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Strain gauge adalah sensor resistif yang mengubah regangan permukaan poros menjadi perubahan resistansi listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ = 2ε₄₅; τ = Gγ; T = τIₚ/r = τπd³/16; Iₚ = πd⁴/32.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros pompa dengan d = 0,030 m, G = 80 GPa, dan regangan gauge ε₄₅ = 100 με, diperoleh γ = 200 × 10⁻⁶, τ = 16 MPa, dan T = 16 × 10⁶ × π × 0,030³/16 = 84,82 N·m.</p>
  <h4>Batas Cakupan</h4><p>Hubungan di atas mengasumsikan poros pejal, material elastis linier, gauge terpasang tepat pada ±45°, dan regangan lokal mewakili kondisi penampang. Konsentrasi tegangan, ketidakselarasan gauge, serta suhu yang tidak terkompensasi dapat menimbulkan galat.</p>
  <h4>Keterkaitan</h4><p>Keputusan pemasangan sensor menentukan mutu sinyal yang selanjutnya dipakai untuk menghitung torsi, mengidentifikasi harmonik, dan menilai perubahan beban pompa.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memasang gauge sejajar sumbu poros, memakai modulus geser yang tidak sesuai material, atau menganggap sinyal jembatan telah bebas dari pengaruh suhu tanpa pemeriksaan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Getaran Torsional dengan Strain Gauge Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada poros penggerak konveyor, penyamaan notasi antara lembar kalibrasi, sistem akuisisi, dan laporan penting agar tegangan, regangan, torsi, serta frekuensi tidak tertukar. Regangan biasanya dinyatakan tanpa satuan atau dalam με, sedangkan torsi dinyatakan dalam N·m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan simbol dan satuan yang digunakan saat mengolah sinyal strain gauge dari poros konveyor.</p>
  <h4>Poin bahasan</h4><p>ε₄₅ menyatakan regangan normal yang dibaca gauge pada orientasi ±45° dan tidak berdimensi; γ menyatakan regangan geser dan tidak berdimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Regangan adalah perubahan relatif panjang, tegangan geser adalah gaya tangensial per luas, dan torsi adalah momen puntir terhadap sumbu poros. Simbol yang konsisten membuat setiap tahap konversi besaran dapat ditelusuri.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ = 2ε₄₅; τ = Gγ; T = τπd³/16; ω = 2πf.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros konveyor berdiameter 0,020 m, gunakan G = 80 GPa dan ε₄₅ = 75 με. Maka γ = 150 × 10⁻⁶, τ = 12 MPa, dan T = 12 × 10⁶ × π × 0,020³/16 = 18,85 N·m. Nilai GPa telah dikonversi menjadi Pa sebelum dikalikan dengan regangan.</p>
  <h4>Batas Cakupan</h4><p>Jangan mencampur diameter dalam mm dengan modulus dalam Pa tanpa konversi satuan.</p>
  <h4>Keterkaitan</h4><p>Notasi ini mendukung pengolahan sinyal dan perbandingan hasil pengukuran dengan model dinamika torsional konveyor.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyebut ε sebagai regangan geser, padahal ε₄₅ adalah regangan normal terukur yang menghasilkan γ = 2ε₄₅ pada kondisi geser murni.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Getaran Torsional dengan Strain Gauge Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada poros kipas industri, perubahan regangan hasil strain gauge dapat diubah menjadi torsi sesaat, kemudian digunakan untuk mengamati komponen periodik akibat ketidakseragaman beban aerodinamis. Persamaan elastis memberi hubungan torsi-regangan, sementara analisis spektrum memisahkan komponen frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan pengukuran dan asumsi yang diperlukan sebelum sinyal strain gauge ditafsirkan sebagai getaran torsional.</p>
  <h4>Poin bahasan</h4><p>Konversi listrik ke regangan memerlukan faktor gauge dan rangkaian jembatan yang telah dikalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi sesaat T(t) adalah jumlah komponen rata-rata dan komponen berubah terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ(t) = 2ε₄₅(t); τ(t) = Gγ(t); T(t) = τ(t)πd³/16; T̃(t) = T(t) − T̄.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros kipas dengan d = 0,025 m, G = 79 GPa, dan ε₄₅ = 120 με, diperoleh γ = 240 × 10⁻⁶, τ = 18,96 MPa, dan T = 18,96 × 10⁶ × π × 0,025³/16 = 58,17 N·m. Hasil ini adalah torsi pada saat regangan tersebut diukur.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengasumsikan poros pejal berbentuk silinder, material homogen dan elastis linier, serta tegangan geser dominan. Pengaruh lentur, tegangan sisa, perubahan suhu, dan geometri bertingkat perlu dievaluasi terpisah.</p>
  <h4>Keterkaitan</h4><p>Setelah T(t) dihitung, komponen T̃(t) dapat dibandingkan dengan kecepatan putar dan frekuensi harmonik untuk menilai respons torsional kipas.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan amplitudo regangan tanpa mengurangi nilai rata-rata dapat membuat torsi statik keliru dibaca sebagai amplitudo getaran.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 9</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Getaran Torsional dengan Strain Gauge Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada poros keluaran gearbox penggerak pengaduk, pengolahan dilakukan berurutan dari tegangan keluaran jembatan menuju regangan, lalu menuju torsi. Urutan tersebut memudahkan pemeriksaan satuan dan pelacakan sumber galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan urutan hitung yang dapat diterapkan pada satu rekaman pengukuran torsi poros gearbox.</p>
  <h4>Poin bahasan</h4><p>Catat diameter poros, modulus geser material, orientasi gauge, dan faktor kalibrasi jembatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian konversi terverifikasi yang mempertahankan konsistensi satuan dari sinyal listrik hingga torsi mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ = 2ε₄₅; τ = Gγ; Iₚ = πd⁴/32; T = τIₚ/(d/2) = τπd³/16.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros gearbox pejal dengan d = 0,040 m, G = 80 GPa, dan ε₄₅ = 50 με: langkah 1, γ = 100 × 10⁻⁶; langkah 2, τ = 80 × 10⁹ × 100 × 10⁻⁶ = 8 MPa; langkah 3, T = 8 × 10⁶ × π × 0,040³/16 = 100,53 N·m. Momen kutubnya adalah Iₚ = π × 0,040⁴/32 = 2,513 × 10⁻⁷ m⁴.</p>
  <h4>Batas Cakupan</h4><p>Contoh menganggap regangan yang sudah dikompensasi suhu dan telah dikonversi dari keluaran jembatan.</p>
  <h4>Keterkaitan</h4><p>Nilai torsi yang dihitung dapat dipasangkan dengan kecepatan putar gearbox untuk mengidentifikasi perubahan beban dan komponen periodik.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan d dalam mm ke persamaan SI atau menghitung torsi langsung dari ε tanpa faktor G dan geometri poros menghasilkan nilai yang salah.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Getaran Torsional dengan Strain Gauge Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada bangku uji dinamometer, keluaran telemetri dibandingkan dengan tabel kalibrasi dan grafik waktu atau spektrum. Tabel membantu memeriksa konversi tegangan ke torsi, sedangkan grafik memperlihatkan perubahan torsi selama putaran berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca hasil strain gauge secara konsisten melalui tabel kalibrasi dan grafik standar pengukuran torsional.</p>
  <h4>Poin bahasan</h4><p>Periksa satuan setiap kolom tabel, rentang kalibrasi, dan titik nol sebelum menafsirkan nilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel kalibrasi menyajikan hubungan antara keluaran listrik dan besaran torsi yang diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = (V − V₀)/S; fₙ = ωₙ/(2π); ωₙ = √(kₜ(J₁ + J₂)/(J₁J₂)).</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel kalibrasi dinamometer mencatat sensitivitas S = 2,00 mV/(N·m) dan keluaran nol V₀ = 0,010 V. Jika keluaran terukur V = 0,160 V, maka T = (0,160 − 0,010)/0,00200 = 75,0 N·m. Pada grafik waktu, nilai ini harus ditafsirkan sesuai apakah keluaran menunjukkan nilai rata-rata, puncak, atau satu sampel sesaat.</p>
  <h4>Batas Cakupan</h4><p>Persamaan sensitivitas linear hanya berlaku dalam rentang kalibrasi yang tercatat.</p>
  <h4>Keterkaitan</h4><p>Pembacaan tabel dan grafik menghubungkan sinyal strain gauge dengan respons dinamis poros serta model kekakuan dan inersia rotor.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tegangan nol, membaca mV sebagai V, atau menyamakan amplitudo puncak dengan nilai RMS dapat menghasilkan interpretasi torsi yang keliru.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary) / API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Mengabaikan Inersia Kopling dan Roda Gigi dalam Model Torsional</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesalahan mengabaikan inersia kopling dan roda gigi dalam model torsional secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Kesalahan Mengabaikan Inersia Kopling dan Roda Gigi dalam Model Torsional: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak pompa sentrifugal, kopling elastomer dan roda gigi reduksi ikut bergerak sehingga inersianya perlu dimasukkan ke model sebelum frekuensi alami dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model dua inersia yang tetap memperhitungkan inersia poros, kopling, dan roda gigi.</p>
  <h4>Poin bahasan</h4><p>Tetapkan sisi acuan dan arah positif sudut puntir; Hitung kekakuan poros dari modulus geser dan momen inersia polar penampang.</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia kopling adalah momen inersia massa bagian kopling terhadap sumbu rotasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja dengan G = 80 GPa, d = 0,020 m, dan L = 0,50 m memiliki I_p = π(0,020)⁴/32 = 1,571 × 10⁻⁸ m⁴ dan k_t ≈ 2.513 N·m/rad. Inersia motor J_1 = 0,080 kg·m² dan inersia pompa beserta kopling yang dimodelkan di sisi pompa J_2 = 0,030 kg·m² menghasilkan ω_n = √(2.513 × 0,110/(0,080 × 0,030)) ≈ 339,4 rad/s, sehingga f_n ≈ 54,0 Hz. Jika inersia kopling 0,010 kg·m² diabaikan dan J_2 dianggap 0,020 kg·m², hasilnya sekitar 63,1 Hz, atau sekitar 16,8% lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia mengasumsikan poros sebagai pegas torsional tanpa massa dan gerak kecil.</p>
  <h4>Keterkaitan</h4><p>Prosedur ini menjadi dasar pemeriksaan pemisahan frekuensi eksitasi pada subbab C dan pengecekan hitungan independen pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan inersia nominal motor dan pompa saja dapat menggeser prediksi frekuensi alami ketika kopling atau roda gigi memiliki inersia yang berarti.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Mengabaikan Inersia Kopling dan Roda Gigi dalam Model Torsional: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada meja putar mesin perkakas dengan kotak roda gigi, data inersia katalog harus dibaca bersama definisi sumbu dan kondisi pemasangan yang menyertainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan data inersia dari tabel atau grafik tanpa mencampur nilai sisi motor dengan nilai sisi keluaran.</p>
  <h4>Poin bahasan</h4><p>Periksa satuan inersia, misalnya kg·m² atau kg·cm²; Pastikan sumbu ukur sesuai dengan sumbu rotasi dalam model.</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia terpantul adalah inersia komponen yang dinyatakan terhadap kecepatan sudut sisi acuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n²J; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik pabrikan meja putar menunjukkan inersia roda gigi keluaran J = 0,012 kg·m². Kecepatan roda gigi keluaran tiga kali kecepatan sisi acuan, sehingga n = 3 dan J_eq = 3² × 0,012 = 0,108 kg·m². Nilai ini adalah kontribusi terpantul pada sisi acuan; jangan menggantinya dengan 0,012 kg·m² tanpa transformasi.</p>
  <h4>Batas Cakupan</h4><p>Hubungan J_eq = n²J berlaku untuk hubungan kinematik rasio kecepatan tetap dan transmisi ideal.</p>
  <h4>Keterkaitan</h4><p>Pembacaan data yang benar menyediakan masukan bagi pemilihan komponen pada subbab E dan mencegah ketidakcocokan antara diagram mesin dengan model hitung.</p>
  <h4>Kesalahan umum</h4><p>Salah membaca satuan atau menganggap rasio kecepatan sebagai kebalikannya dapat mengubah inersia terpantul secara kuadrat.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Mengabaikan Inersia Kopling dan Roda Gigi dalam Model Torsional: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor gas dengan kopling bergigi, pemeriksaan batas operasi harus membandingkan frekuensi eksitasi nyata dengan frekuensi alami model yang memuat inersia komponen transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pemeriksaan pemisahan frekuensi dan menjelaskan batas penerapan faktor keamanan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi harmonik torsi dari putaran mesin dan pulsa proses; Hitung frekuensi alami dengan seluruh inersia yang relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan frekuensi adalah jarak relatif antara frekuensi alami dan frekuensi eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>r = f_e/f_n; Pemisahan relatif = |f_n − f_e|/f_e × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor dengan frekuensi alami hasil model 100 Hz dan harmonik eksitasi utama 70 Hz, pemisahan relatif terhadap eksitasi adalah |100 − 70|/70 × 100% ≈ 42,9%. Nilai tersebut hanya ilustrasi perbandingan; penerimaan desain tetap mengikuti kriteria proyek dan evaluasi respons.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu ambang pemisahan yang otomatis aman bagi semua mesin.</p>
  <h4>Keterkaitan</h4><p>Hasil pemeriksaan batas menentukan apakah massa kopling perlu diubah, kekakuan poros perlu disesuaikan, atau rentang kecepatan operasi perlu dibatasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap margin frekuensi sebagai faktor keamanan universal dapat menutupi tegangan dinamis tinggi ketika eksitasi memiliki amplitudo besar atau redaman rendah.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Mengabaikan Inersia Kopling dan Roda Gigi dalam Model Torsional: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak konveyor tambang, lonjakan torsi saat mulai berjalan dapat membebani gigi reduksi dan poros meskipun tegangan puntir rata-rata tampak rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kegagalan yang mungkin timbul akibat prediksi mode torsional yang keliru.</p>
  <h4>Poin bahasan</h4><p>Tinjau kelelahan puntir pada poros dan sambungan beralur; Periksa retak gigi akibat beban berulang atau beban kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal torsional adalah bentuk kerusakan yang dipicu atau diperparah oleh respons puntir berulang, termasuk retak lelah, patah gigi, dan degradasi elemen kopling.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ = G·r·θ/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros konveyor dengan G = 80 GPa, jari-jari r = 0,015 m, panjang L = 0,60 m, dan amplitudo puntir θ = 0,010 rad, perkiraan tegangan geser elastis adalah τ = 80 × 10⁹ × 0,015 × 0,010/0,60 = 20 MPa. Nilai ini belum mencakup konsentrasi tegangan, lonjakan torsi, atau faktor kelelahan.</p>
  <h4>Batas Cakupan</h4><p>Persamaan tegangan tersebut mengasumsikan poros bulat pejal, material elastis, dan puntiran seragam.</p>
  <h4>Keterkaitan</h4><p>Identifikasi mode gagal mengarahkan pemeriksaan lapangan dan membantu menentukan apakah model harus memasukkan kelenturan gigi, redaman, atau transien penyalaan.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan poros aman hanya dari tegangan rata-rata dapat melewatkan resonansi yang memperbesar tegangan siklik pada gigi dan kopling.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Mengabaikan Inersia Kopling dan Roda Gigi dalam Model Torsional: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sirkulasi air pendingin, pemilihan kopling dari katalog perlu mempertimbangkan inersia selain torsi nominal, diameter poros, dan batas kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan data katalog untuk memilih kopling yang sesuai dengan kebutuhan mekanis dan model torsional.</p>
  <h4>Poin bahasan</h4><p>Ambil inersia dari konfigurasi hub dan elemen yang benar-benar akan dipasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Inersia katalog adalah nilai momen inersia yang dinyatakan pabrikan untuk konfigurasi produk tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_total = J_motor + J_kopling + J_pompa; ω_n = √(k_t(J_1+J_2)/(J_1J_2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Katalog kopling untuk pompa mencantumkan J_kopling = 0,004 kg·m². Jika inersia motor 0,020 kg·m² dan inersia pompa 0,030 kg·m² pada sisi acuan yang sama, jumlah inersia untuk pemeriksaan inventaris adalah 0,020 + 0,004 + 0,030 = 0,054 kg·m². Pembagian ke dalam J_1 dan J_2 tetap mengikuti lokasi elemen elastis pada model, bukan sekadar penjumlahan total.</p>
  <h4>Batas Cakupan</h4><p>Data katalog tidak selalu mencakup baut, spacer, atau adaptor yang dipilih terpisah.</p>
  <h4>Keterkaitan</h4><p>Katalog menyediakan parameter nyata untuk prosedur hitung subbab A serta menjadi masukan bagi evaluasi batas operasi subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memilih kopling hanya berdasarkan kapasitas torsi dapat menghasilkan komponen yang memenuhi beban statis tetapi menggeser frekuensi alami sistem.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>F. Kesalahan Mengabaikan Inersia Kopling dan Roda Gigi dalam Model Torsional: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada generator diesel dengan roda gila dan kopling fleksibel, pemeriksaan silang sederhana berguna untuk menemukan salah satuan sebelum model numerik dipakai untuk keputusan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi dimensi, transformasi inersia, dan frekuensi hasil model dengan hitungan tangan.</p>
  <h4>Poin bahasan</h4><p>Hitung kekakuan poros secara mandiri dari geometri dan sifat material; Pastikan seluruh inersia dinyatakan terhadap sumbu acuan yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah perhitungan independen yang digunakan untuk menguji kewajaran hasil, satuan, dan asumsi sebelum hasil analisis diterapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros generator dengan G = 80 GPa, d = 0,030 m, dan L = 0,80 m, I_p = π(0,030)⁴/32 ≈ 7,952 × 10⁻⁸ m⁴ dan k_t ≈ 7.952 N·m/rad. Dengan J_1 = 0,20 kg·m² dan J_2 = 0,10 kg·m², diperoleh ω_n = √(7.952 × 0,30/(0,20 × 0,10)) ≈ 345,4 rad/s dan f_n ≈ 55,0 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hitungan tangan dua inersia tidak menggantikan analisis sistem bercabang atau model dengan distribusi massa poros.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan independen ini menutup rangkaian pemodelan dari pembacaan data katalog hingga penilaian respons torsional.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan diameter dalam milimeter ke persamaan SI tanpa konversi ke meter akan membuat kekakuan poros meleset karena diameter berpangkat empat.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Hubungan Getaran Torsional dengan Sistem Kontinu Buku 32</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan getaran torsional dengan sistem kontinu buku 32 secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Hubungan Getaran Torsional dengan Sistem Kontinu Buku 32: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangkaian turbin gas dan gearbox, resonansi torsional dapat memperbesar tegangan siklik pada gigi dan sambungan poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mode kegagalan yang dapat dipicu oleh respons torsional sistem kontinu.</p>
  <h4>Poin bahasan</h4><p>Periksa kemungkinan resonansi antara frekuensi eksitasi pembakaran, frekuensi jala-jala, dan frekuensi alami torsional.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal torsional adalah bentuk kerusakan atau kehilangan fungsi yang dipicu oleh puntiran berulang, tegangan geser siklik, atau resonansi pada rangkaian transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k_t(J_1 + J_2)/(J_1 J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model dua inersia dengan k_t = 6000 N·m/rad, J_1 = 0,8 kg·m², dan J_2 = 1,2 kg·m², diperoleh ω_n = √(6000 × 2,0/0,96) ≈ 111,80 rad/s dan f_n ≈ 17,79 Hz. Frekuensi eksitasi yang berdekatan perlu diperiksa terhadap tegangan siklik pada gigi dan poros.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia merangkum sistem menjadi satu mode relatif dan tidak menggambarkan seluruh bentuk mode pada poros kontinu.</p>
  <h4>Keterkaitan</h4><p>Identifikasi mode gagal menjadi masukan untuk penentuan rentang operasi dan kebutuhan analisis respons paksa.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi alami yang berada di luar kecepatan nominal pasti aman tanpa memeriksa transien saat start, stop, atau perubahan beban.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Getaran Torsional dengan Sistem Kontinu Buku 32: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak kipas industri, pemilihan kopling elastomer perlu mempertimbangkan kekakuan torsional katalog, torsi operasi, dan rentang suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan cara menggunakan data katalog pabrikan sebagai parameter model torsional.</p>
  <h4>Poin bahasan</h4><p>Cocokkan kapasitas torsi nominal dan torsi puncak komponen dengan kondisi kerja mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsional katalog menyatakan hubungan antara perubahan torsi dan perubahan sudut puntir untuk kondisi pengujian atau operasi yang dijelaskan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_t = ΔT/Δθ; ω_n = √(k_t(J_1 + J_2)/(J_1 J_2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas sentrifugal memakai kopling elastomer katalog berketegaran k_t = 4.200 N·m/rad yang menghubungkan motor J_1 = 0,45 kg·m² ke impeller J_2 = 0,90 kg·m². Frekuensi alami torsional ω_n = √(4.200 × (0,45 + 0,90)/(0,45 × 0,90)) = √14.000 = 118,32 rad/s (f_n = 18,83 Hz). Latihan: hitung f_n jika J_2 diganti impeller 1,20 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Data katalog hanya berlaku pada definisi kondisi uji, konfigurasi, dan rentang operasi yang dinyatakan oleh pabrikan.</p>
  <h4>Keterkaitan</h4><p>Parameter katalog menjadi data masukan untuk pemeriksaan frekuensi alami serta evaluasi respons torsi sistem.</p>
  <h4>Kesalahan umum</h4><p>Memilih kopling hanya berdasarkan diameter poros atau torsi nominal, sementara kekakuan torsional dan torsi puncak diabaikan.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Getaran Torsional dengan Sistem Kontinu Buku 32: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada poros pengaduk kimia, hitungan tangan kekakuan poros dapat digunakan untuk memeriksa kewajaran hasil model elemen hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan estimasi analitis sederhana dengan hasil perangkat lunak sebelum hasil dipakai untuk keputusan desain.</p>
  <h4>Poin bahasan</h4><p>Pastikan panjang efektif, diameter, dan modulus geser yang dipakai sama pada kedua metode.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah pembandingan hasil model rinci dengan estimasi independen untuk menemukan kesalahan input, satuan, atau idealisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros baja padat dengan G = 80 × 10⁹ Pa, d = 0,020 m, dan L = 0,50 m, I_p = π(0,020)⁴/32 ≈ 1,5708 × 10⁻⁸ m⁴. Maka k_t = 80 × 10⁹ × 1,5708 × 10⁻⁸/0,50 ≈ 2513,27 N·m/rad. Nilai ini menjadi pembanding bagi kekakuan poros pada model numerik dengan geometri yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hitungan batang seragam tidak mencakup perubahan diameter, alur pasak, sambungan, atau distribusi massa sepanjang poros.</p>
  <h4>Keterkaitan</h4><p>Hasil pemeriksaan silang memberi dasar untuk menilai apakah perbedaan model numerik berasal dari fisika yang lebih lengkap atau dari kesalahan pemodelan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kekakuan poros seragam dari hitungan tangan dengan model perangkat lunak yang memasukkan kopling dan roda gigi tanpa memisahkan kontribusi tiap komponen.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Getaran Torsional dengan Sistem Kontinu Buku 32: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor resiprokal, perubahan kopling atau pemasangan ulang poros dapat mengubah kondisi batas dan respons torsional mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah praktik bengkel yang membuat kondisi aktual mesin menyimpang dari model analisis.</p>
  <h4>Poin bahasan</h4><p>Catat orientasi, posisi, dan konfigurasi komponen sebelum pembongkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan bengkel adalah penyimpangan dalam pemasangan, penggantian, atau inspeksi yang mengubah karakteristik dinamis sistem transmisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>τ = T r/I_p; ω_n = √(k_t(J_1 + J_2)/(J_1 J_2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros baja kontinu (d = 0,050 m, L = 1,80 m, ρ = 7.850 kg/m³, G = 80 GPa) memiliki inersia poros J_poros = ρ·I_p·L = 7.850 × 6,136×10⁻⁷ × 1,80 = 0,00867 kg·m². Jika cakram ujung memiliki J_cakram = 0,35 kg·m², rasio J_poros/J_cakram = 2,48% sehingga koreksi Rayleigh menambah inersia efektif sebesar (1/3)J_poros = 0,00289 kg·m². Latihan: hitung persen perubahan f_n akibat koreksi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan bengkel tidak menggantikan pengukuran getaran atau analisis torsional ketika terdapat indikasi resonansi maupun kerusakan berulang.</p>
  <h4>Keterkaitan</h4><p>Kesesuaian kondisi bengkel dengan konfigurasi model merupakan prasyarat agar hasil analisis tetap relevan setelah perawatan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kopling pengganti setara karena ukuran poros dan pola bautnya sama, tanpa memeriksa kekakuan torsional serta kapasitas torsi.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Getaran Torsional dengan Sistem Kontinu Buku 32: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada sistem propulsi kapal, keputusan desain perlu menimbang kecepatan operasi, harmonik baling-baling, batas torsi komponen, dan kebutuhan melewati daerah resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alasan teknis yang dapat ditelusuri untuk menerima atau merevisi rancangan transmisi.</p>
  <h4>Poin bahasan</h4><p>Bandingkan rentang operasi kontinu dan transien dengan hasil analisis frekuensi alami serta respons torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah penetapan konfigurasi komponen dan rentang operasi berdasarkan pemenuhan persyaratan kekuatan, dinamika, dan keandalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n² J; f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Batang baja jepit-bebas seragam panjang L = 3,0 m dengan c = √(G/ρ) = 3.192,4 m/s dimodelkan dengan koreksi Rayleigh 1-segmen (J_eq = (1/3) J_poros) menghasilkan f = √3·c/(2πL) = 293,3 Hz (galat +10,3%) dibanding solusi kontinu eksak jepit-bebas f_1 = c/(4L) = 266,0 Hz. Latihan: hitung frekuensi mode kedua jepit-bebas f_2 = 3c/(4L).</p>
  <h4>Batas Cakupan</h4><p>Keputusan tidak dapat didasarkan pada frekuensi alami saja.</p>
  <h4>Keterkaitan</h4><p>Dokumentasi keputusan menjadi penghubung antara hasil analisis, spesifikasi komponen, dan prosedur operasi kapal.</p>
  <h4>Kesalahan umum</h4><p>Menerima rancangan hanya karena satu frekuensi alami berada di luar kecepatan jelajah, tanpa mengevaluasi harmonik dan kondisi transien.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>F. Hubungan Getaran Torsional dengan Sistem Kontinu Buku 32: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal bertingkat, penggunaan notasi dan satuan yang seragam mencegah kekeliruan saat data poros, kopling, dan rotor digabungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan arti simbol serta satuan SI yang digunakan dalam analisis torsional.</p>
  <h4>Poin bahasan</h4><p>Gunakan θ untuk sudut puntir dalam radian dan τ untuk tegangan geser dalam pascal.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi torsional adalah sistem simbol yang membedakan besaran sudut, torsi, inersia, kekakuan, dan frekuensi agar persamaan dapat ditafsirkan secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_t = T/θ; f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam lembar data pompa, torsi T = 300 N·m dan sudut puntir θ = 0,015 rad menghasilkan k_t = 300/0,015 = 20 000 N·m/rad. Penulisan radian pada θ memperjelas bahwa kekakuan tersebut merupakan torsi per sudut.</p>
  <h4>Batas Cakupan</h4><p>Satuan dan simbol dapat berbeda antarperangkat lunak atau standar; definisi yang dipakai harus dinyatakan pada laporan.</p>
  <h4>Keterkaitan</h4><p>Notasi konsisten memungkinkan data katalog, perhitungan manual, dan hasil simulasi dibandingkan tanpa mencampur besaran yang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan I_p, yaitu momen kutub luas, dengan J, yaitu momen inersia massa, meskipun keduanya memiliki satuan dan fungsi fisik berbeda.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
  <details>
  <summary><h3>G. Hubungan Getaran Torsional dengan Sistem Kontinu Buku 32: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada konveyor tambang dengan poros penggerak panjang, persamaan kerja membantu menyederhanakan rangkaian sebelum pengaruh distribusi massa dan redaman dianalisis lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan dasar dan syarat pemakaiannya dalam model torsional.</p>
  <h4>Poin bahasan</h4><p>Gunakan kekakuan batang seragam ketika material, diameter, dan panjang efektif dapat dianggap konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah hubungan analitis yang mengaitkan geometri, sifat material, inersia, kekakuan, dan respons dinamis dalam suatu model dengan asumsi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan rambat gelombang torsional kontinu c = √(G / ρ); frekuensi alami ke-n poros bebas-bebas ω_n = n·π·c / L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model translasi ideal konveyor dengan k = 90 000 N/m dan m = 250 kg, ω_cr = √(90 000/250) = √360 ≈ 18,97 rad/s. Persamaan ini berlaku untuk model satu derajat kebebasan dan tidak dengan sendirinya menggambarkan seluruh mode torsional poros kontinu.</p>
  <h4>Batas Cakupan</h4><p>Persamaan batang seragam dan model satu derajat kebebasan mengabaikan variasi geometri, distribusi parameter, redaman, serta kopling dengan gerak lain.</p>
  <h4>Keterkaitan</h4><p>Asumsi yang dinyatakan menentukan apakah persamaan sederhana cukup untuk penyaringan awal atau perlu diganti dengan model kontinu yang lebih rinci.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan ω_cr = √(k/m) langsung pada poros torsional tanpa membangun analogi fisik dan memeriksa definisi kekakuan serta inersia.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Penutup: Poros Penggerak Kompresor dengan Dua Roda dan Satu Kopling</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas studi penutup: poros penggerak kompresor dengan dua roda dan satu kopling secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Studi Penutup: Poros Penggerak Kompresor dengan Dua Roda dan Satu Kopling: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor udara bengkel, roda puli motor dan roda puli kompresor dihubungkan oleh sabuk, sementara kopling elastis terpasang pada sisi penggerak. Pemeriksaan lapangan perlu membedakan getaran torsional dari ketidakselarasan puli dan kelonggaran dudukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kesalahan pemasangan dan pemodelan yang dapat membuat diagnosis getaran torsional meleset.</p>
  <h4>Poin bahasan</h4><p>Mengukur diameter poros pada bagian yang benar, bukan pada alur pasak atau permukaan aus.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan pengukuran, perakitan, atau pemodelan yang mengubah kekakuan torsional, inersia, atau kondisi batas aktual dari sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk poros pejal seragam, k_t = G·I_p/L dan I_p = πd⁴/32. Untuk dua inersia yang dihubungkan poros, ω_n = √(k_t(J_1+J_2)/(J_1J_2)) dan f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros kompresor berdiameter d = 0,048 m (I_p = 5,212 × 10⁻⁷ m⁴), panjang L = 1,10 m, G = 80 GPa memiliki k_t = 37.905 N·m/rad. Dengan J_1 = 0,95 kg·m² dan J_2 = 1,45 kg·m², ω_n = √(37.905 × 2,40 / 1,3775) = 257,0 rad/s (f_n = 40,9 Hz). Latihan: hitung f_n jika L diperpanjang menjadi 1,50 m.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia mengabaikan kelenturan sabuk, redaman, kelenturan lokal kopling, dan perubahan kekakuan akibat sambungan. Hasilnya merupakan pendekatan untuk pemeriksaan awal.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan geometri poros dan perakitan menjadi masukan langsung bagi keputusan desain kopling serta verifikasi frekuensi alami.</p>
  <h4>Kesalahan umum</h4><p>Menganggap roda puli sebagai massa tanpa inersia, menggunakan panjang poros total ketika sebagian poros terkunci oleh bantalan, atau mengabaikan efek sabuk dapat menghasilkan prediksi yang tidak mewakili kondisi bengkel.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Studi Penutup: Poros Penggerak Kompresor dengan Dua Roda dan Satu Kopling: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada unit kompresor refrigerasi yang digerakkan motor melalui reduksi roda gigi, keputusan akhir harus menimbang torsi puncak saat start, ketidakseragaman torsi kompresor, dan ruang pemasangan kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pilihan desain yang menjaga kapasitas torsi sekaligus mengurangi risiko eksitasi dekat frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>Memilih kopling berdasarkan torsi nominal, torsi transien, dan batas kecepatan yang dinyatakan produsennya.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan konfigurasi poros, roda, dan kopling setelah kekuatan, kekakuan, inersia, kondisi operasi, serta kemudahan perawatan dinilai bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inersia yang dirujuk melalui rasio kecepatan n adalah J_eq = n²J, dengan n = ω_bagian / ω_ref.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam model reduksi dengan n = 1,5, inersia roda pada sisi keluaran J = 0,60 kg·m² dirujuk ke sisi acuan sebagai J_eq = 1,5² × 0,60 = 1,35 kg·m². Nilai ini dipakai dalam model pada sisi acuan, dengan definisi rasio n yang dinyatakan secara eksplisit agar pemindahan inersia tidak tertukar.</p>
  <h4>Batas Cakupan</h4><p>Rasio kecepatan harus didefinisikan terhadap sisi acuan sebelum memakai J_eq.</p>
  <h4>Keterkaitan</h4><p>Keputusan pemilihan kopling mengikuti hasil identifikasi kesalahan bengkel dan menjadi dasar prosedur hitung verifikasi akhir.</p>
  <h4>Kesalahan umum</h4><p>Memilih kopling hanya dari daya motor tanpa memeriksa torsi start dan harmonik beban dapat menyebabkan elemen elastis terlalu lunak atau kapasitas transien tidak memadai.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>C. Studi Penutup: Poros Penggerak Kompresor dengan Dua Roda dan Satu Kopling: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor proses dengan dua roda inersia dan kopling cakram, konsistensi notasi diperlukan ketika data pabrikan, gambar poros, dan hasil pengukuran lapangan digabungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyamakan definisi besaran dan satuan agar perhitungan serta komunikasi desain dapat ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Gunakan d untuk diameter poros dalam meter dan L untuk panjang efektif dalam meter.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi mekanika torsional adalah himpunan simbol yang menyatakan geometri, sifat bahan, inersia, kekakuan, gerak sudut, dan respons dinamis dengan satuan yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi T dalam N·m memenuhi T = k_tθ untuk respons elastis linear. Kekakuan poros pejal seragam adalah k_t = G·I_p/L, dengan I_p = πd⁴/32.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kopling yang meneruskan torsi harmonik T = 12 N·m kepada inersia ekuivalen J = 0,30 kg·m², percepatan sudut sesaat dari persamaan T = Jα adalah α = 12/0,30 = 40 rad/s². Satuan tersebut konsisten karena N·m dibagi kg·m² setara dengan rad/s², dengan radian tak berdimensi.</p>
  <h4>Batas Cakupan</h4><p>Hubungan T = k_tθ berlaku untuk puntiran elastis linear dan sudut kecil.</p>
  <h4>Keterkaitan</h4><p>Notasi yang seragam diperlukan agar keputusan desain dan urutan hitung dapat diperiksa oleh teknisi lain tanpa menafsirkan ulang simbol.</p>
  <h4>Kesalahan umum</h4><p>Mencampur rpm dengan rad/s atau memakai diameter dalam milimeter langsung pada rumus SI dapat memberi hasil yang salah beberapa orde besaran.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 1</p>
  </details>
  <details>
  <summary><h3>D. Studi Penutup: Poros Penggerak Kompresor dengan Dua Roda dan Satu Kopling: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor sentrifugal yang menerima torsi melalui kopling fleksibel, persamaan sistem perlu dipilih sesuai tujuan: estimasi frekuensi alami, respons paksa, atau penilaian redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan persamaan dasar getaran torsional dengan asumsi yang membatasi pemakaiannya.</p>
  <h4>Poin bahasan</h4><p>Gunakan persamaan frekuensi alami dua inersia untuk pendekatan mode relatif puntir.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah model matematis yang menghubungkan torsi, sudut puntir, inersia, kekakuan, dan redaman untuk memperkirakan gerak torsional sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua inersia dan satu kekakuan penghubung, ω_n = √(k_t(J_1+J_2)/(J_1J_2)) dan f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk J_1 = 0,50 kg·m², J_2 = 1,00 kg·m², dan k_t = 9.000 N·m/rad, ω_n = √(9.000 × 1,50/(0,50 × 1,00)) = √27.000 = 164,3 rad/s. Frekuensinya f_n = 164,3/(2π) = 26,2 Hz.</p>
  <h4>Batas Cakupan</h4><p>Persamaan dua inersia mengasumsikan kekakuan linear, poros tanpa massa, dan gerak kecil.</p>
  <h4>Keterkaitan</h4><p>Asumsi model harus dicatat bersama simbol dan satuan agar hasil prosedur hitung tidak ditafsirkan sebagai prediksi yang berlaku pada semua kondisi operasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan frekuensi alami tak teredam sebagai jaminan bahwa respons paksa aman mengabaikan amplitudo eksitasi, redaman, dan kedekatan harmonik.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>E. Studi Penutup: Poros Penggerak Kompresor dengan Dua Roda dan Satu Kopling: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor piston stasioner dengan roda penggerak dan roda yang digerakkan, prosedur hitung berikut mengestimasi frekuensi alami puntir dari poros penghubung sebelum pemeriksaan model yang lebih rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur hitung yang dapat diulang dari data geometri dan inersia menuju estimasi frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>Tetapkan material, diameter poros, panjang efektif, dan inersia kedua roda; Hitung momen inersia polar penampang poros pejal.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung langkah demi langkah adalah urutan perhitungan yang menjaga masukan, satuan, rumus, dan hasil antara tetap dapat diverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil poros baja dengan G = 79 GPa, d = 0,030 m, L = 0,80 m, J_1 = 0,25 kg·m², dan J_2 = 0,45 kg·m². Langkah 1: I_p = π(0,030)⁴/32 = 7,952 × 10⁻⁸ m⁴. Langkah 2: k_t = 79 × 10⁹ × 7,952 × 10⁻⁸/0,80 = 7.853 N·m/rad. Langkah 3: ω_n = √(7.853 × 0,70/(0,25 × 0,45)) = √48.862 ≈ 221,0 rad/s. Langkah 4: f_n = 221,0/(2π) ≈ 35,2 Hz.</p>
  <h4>Batas Cakupan</h4><p>Angka tersebut merupakan estimasi model poros pejal seragam tanpa redaman dan tanpa kelenturan tambahan dari roda, kopling, bantalan, atau sambungan.</p>
  <h4>Keterkaitan</h4><p>Hasil prosedur ini dapat dipakai untuk menyaring kemungkinan kedekatan resonansi sebelum pengukuran getaran torsional atau analisis rotor yang lebih lengkap.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang keseluruhan rakitan sebagai L tanpa mengecek panjang puntir efektif dan menghilangkan inersia hub dapat menggeser hasil frekuensi alami.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Menghitung Frekuensi Torsional Sistem Dua Cakram</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas latihan menghitung frekuensi torsional sistem dua cakram secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Latihan Menghitung Frekuensi Torsional Sistem Dua Cakram: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini meninjau dua cakram pada poros penggerak pompa sentrifugal, dengan poros dianggap seragam dan elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan frekuensi alami torsional dari kekakuan poros dan inersia kedua cakram.</p>
  <h4>Poin bahasan</h4><p>Model dua cakram memiliki satu koordinat relatif torsional dan satu frekuensi alami nonnol.</p>
  <h4>Definisi &amp; notasi</h4><p>G adalah modulus geser, I_p adalah momen inersia polar penampang poros, L adalah panjang efektif poros, sedangkan J_1 dan J_2 adalah momen inersia massa cakram.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa memiliki poros baja dengan G = 80 GPa, d = 0,020 m, L = 1,20 m, J_1 = 0,12 kg·m², dan J_2 = 0,08 kg·m². I_p = π(0,020)⁴/32 = 1,5708 × 10⁻⁸ m⁴; k_t = 80 × 10⁹ · 1,5708 × 10⁻⁸/1,20 = 1.047,2 N·m/rad. Maka ω_n = √(1.047,2(0,12+0,08)/(0,12·0,08)) = 147,7 rad/s dan f_n = 147,7/(2π) = 23,5 Hz.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini sesuai untuk getaran kecil, poros elastis linear, dan cakram yang dapat dianggap kaku.</p>
  <h4>Keterkaitan</h4><p>Hasil frekuensi alami menjadi dasar untuk membandingkan respons pompa terhadap harmonik torsi dari penggerak.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter luar yang bukan diameter efektif poros atau memasukkan satuan panjang dalam milimeter tanpa konversi akan menghasilkan kekakuan yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Latihan Menghitung Frekuensi Torsional Sistem Dua Cakram: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini memakai rotor kompresor yang menghubungkan cakram motor dan cakram beban melalui poros pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan hitung yang dapat diperiksa dari data geometri hingga frekuensi dalam hertz.</p>
  <h4>Poin bahasan</h4><p>Samakan satuan geometri, modulus, dan inersia sebelum menghitung; Hitung I_p, lalu k_t, kemudian ω_n dan f_n.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω_n dinyatakan dalam rad/s, sedangkan frekuensi siklik f_n dinyatakan dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor, G = 79 GPa, d = 0,016 m, L = 0,80 m, J_1 = 0,060 kg·m², dan J_2 = 0,100 kg·m². Langkah 1: I_p = π(0,016)⁴/32 = 6,434 × 10⁻⁹ m⁴. Langkah 2: k_t = 79 × 10⁹ · 6,434 × 10⁻⁹/0,80 = 635,4 N·m/rad. Langkah 3: J_eq = J_1J_2/(J_1+J_2) = 0,0375 kg·m². Langkah 4: ω_n = √(635,4/0,0375) = 130,2 rad/s, sehingga f_n = 130,2/(2π) = 20,7 Hz.</p>
  <h4>Batas Cakupan</h4><p>Nilai J_eq dapat dipakai untuk sistem dua cakram tanpa inersia poros yang signifikan.</p>
  <h4>Keterkaitan</h4><p>Urutan ini menyediakan nilai rujukan untuk pengujian coast-down dan analisis spektrum getaran kompresor.</p>
  <h4>Kesalahan umum</h4><p>Membagi ω_n dengan 60 secara langsung tidak mengubah rad/s menjadi Hz; konversi yang benar menggunakan 2π.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>C. Latihan Menghitung Frekuensi Torsional Sistem Dua Cakram: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Skenario ini menggunakan unit pengaduk industri dengan dua cakram inersia dan poros baja paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan perhitungan analitis dengan pembacaan kurva atau tabel frekuensi alami yang disusun untuk parameter nondimensional.</p>
  <h4>Poin bahasan</h4><p>Tabel standar hanya dapat diterapkan jika kondisi tumpuan dan definisi inersianya sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pembacaan tabel biasanya memuat rasio inersia dan rasio kekakuan; angka tabel bukan pengganti pemeriksaan model fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pengaduk memiliki G = 80 GPa, d = 0,025 m, L = 1,50 m, J_1 = 0,20 kg·m², dan J_2 = 0,30 kg·m². I_p = π(0,025)⁴/32 = 3,835 × 10⁻⁸ m⁴ dan k_t = 80 × 10⁹ · 3,835 × 10⁻⁸/1,50 = 2.045,3 N·m/rad. Inersia ekuivalen relatifnya 0,20·0,30/(0,20+0,30) = 0,12 kg·m². Karena itu ω_n = √(2.045,3/0,12) = 130,5 rad/s dan f_n = 20,8 Hz. Nilai tabel atau grafik yang digunakan untuk konfigurasi setara semestinya mendekati hasil tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kurva yang disusun untuk poros bertingkat atau kondisi tumpuan berbeda tidak boleh dibaca seolah-olah mewakili poros seragam dua cakram.</p>
  <h4>Keterkaitan</h4><p>Pembacaan grafik berguna sebagai pemeriksaan independen sebelum jadwal operasi pengaduk ditetapkan.</p>
  <h4>Kesalahan umum</h4><p>Menginterpolasi frekuensi dari sumbu yang memakai rpm tanpa mengonversi ke Hz dapat membuat perbandingan tidak konsisten.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 9</p>
  </details>
  <details>
  <summary><h3>D. Latihan Menghitung Frekuensi Torsional Sistem Dua Cakram: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini mengevaluasi poros penggerak kipas pendingin yang menerima pulsa torsi dari mesin diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai jarak frekuensi alami terhadap frekuensi eksitasi dan menjelaskan penggunaan margin desain.</p>
  <h4>Poin bahasan</h4><p>Daftar sumber eksitasi mencakup frekuensi putaran dan harmonik torsi mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pemisahan frekuensi dapat dinyatakan sebagai |f_n−f_e|/f_e, dengan f_e sebagai frekuensi eksitasi yang sedang diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π); Margin relatif = |f_n−f_e|/f_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros transmisi d = 0,026 m (I_p = 4,487 × 10⁻⁸ m⁴), L = 1,05 m, G = 80 GPa memberi k_t = 3.419 N·m/rad. Dengan J_1 = 0,14 kg·m² dan J_2 = 0,10 kg·m², ω_n = √(3.419 × 0,24 / 0,014) = 242,1 rad/s (f_n = 38,5 Hz). Latihan: hitung f_n jika J_2 menjadi 0,20 kg·m².</p>
  <h4>Batas Cakupan</h4><p>Kriteria penerimaan harus ditentukan dari standar yang berlaku, karakteristik redaman, rentang kecepatan, dan konsekuensi kegagalan kipas.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan margin membantu memilih rentang kecepatan operasi yang menghindari penguatan respons dekat resonansi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap faktor keamanan material yang tinggi otomatis menjamin jarak resonansi memadai adalah kekeliruan desain.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>E. Latihan Menghitung Frekuensi Torsional Sistem Dua Cakram: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Ilustrasi ini membahas penggerak konveyor yang mengalami fluktuasi torsi saat material masuk secara berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan resonansi torsional dengan risiko kerusakan poros, pasak, dan sambungan.</p>
  <h4>Poin bahasan</h4><p>Eksitasi berulang dekat frekuensi alami dapat menaikkan amplitudo puntir; Tegangan siklik pada perubahan penampang dapat memicu retak lelah.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal yang relevan meliputi retak lelah torsional, kegagalan pasak, kerusakan kopling, dan pelonggaran sambungan akibat respons berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pengaduk d = 0,028 m (I_p = 6,032 × 10⁻⁸ m⁴), L = 1,35 m, G = 80 GPa memberi k_t = 3.575 N·m/rad. Dengan J_1 = 0,22 kg·m² dan J_2 = 0,16 kg·m², ω_n = √(3.575 × 0,38 / 0,0352) = 196,4 rad/s (f_n = 31,3 Hz). Latihan: hitung rasio amplitudo θ_1/θ_2 = J_2/J_1.</p>
  <h4>Batas Cakupan</h4><p>Frekuensi alami saja tidak menentukan umur lelah; spektrum beban, konsentrasi tegangan, material, dan redaman harus ikut dinilai.</p>
  <h4>Keterkaitan</h4><p>Analisis ini mendasari inspeksi berkala pada akar pasak, alur poros, dan elemen elastomer kopling.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan harmonik beban yang lebih tinggi dapat melewatkan kondisi resonansi meskipun frekuensi putaran dasar tampak jauh.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>F. Latihan Menghitung Frekuensi Torsional Sistem Dua Cakram: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Contoh pemilihan ini berfokus pada kopling bergigi antara motor dan rotor blower dengan rasio transmisi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai data katalog inersia dan kekakuan komponen untuk memperkirakan perubahan frekuensi torsional sistem.</p>
  <h4>Poin bahasan</h4><p>Catat rasio transmisi, inersia setiap komponen, dan kekakuan torsional kopling dari katalog.</p>
  <h4>Definisi &amp; notasi</h4><p>J_eq = n²J adalah inersia yang direfleksikan melalui rasio kecepatan n, dengan definisi sisi acuan rasio harus dinyatakan secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n² J; I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Blower memakai rasio kecepatan n = 0,80 dan katalog motor mencantumkan J = 0,10 kg·m² pada sisi motor. Inersia refleksi pada sisi keluaran adalah J_eq = 0,80² · 0,10 = 0,064 kg·m². Dengan inersia rotor blower J_2 = 0,15 kg·m² dan poros keluaran G = 80 GPa, d = 0,020 m, L = 1,20 m, diperoleh k_t = 1.047,2 N·m/rad. Maka ω_n = √(1.047,2(0,064+0,15)/(0,064·0,15)) = 152,8 rad/s dan f_n = 24,3 Hz.</p>
  <h4>Batas Cakupan</h4><p>Konvensi rasio transmisi katalog dapat berbeda antarprodusen.</p>
  <h4>Keterkaitan</h4><p>Data katalog yang tervalidasi memungkinkan evaluasi awal pilihan kopling sebelum uji torsional pada unit blower.</p>
  <h4>Kesalahan umum</h4><p>Merefleksikan inersia dengan n alih-alih n² menghasilkan nilai dinamis yang salah.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Peredam Torsional Viskos pada Ujung Poros Engkol Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peredam torsional viskos pada ujung poros engkol sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Peredam Torsional Viskos pada Ujung Poros Engkol Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin diesel generator empat langkah yang beroperasi lama pada beban tetap, batas aman peredam harus dinilai terhadap torsi bolak-balik, suhu kerja, dan rentang putaran, bukan hanya terhadap torsi rata-rata poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pemeriksaan keselamatan awal sebelum peredam dipasang pada poros engkol.</p>
  <h4>Poin bahasan</h4><p>Bandingkan torsi bolak-balik hasil analisis dengan kapasitas dinamis yang dinyatakan pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio kapasitas yang diizinkan terhadap tuntutan desain yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>n_s = T_izin / T_tuntut; T_izin adalah kapasitas dinamis yang diizinkan, sedangkan T_tuntut adalah amplitudo torsi bolak-balik pada kondisi desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki amplitudo torsi bolak-balik desain 420 N·m. Jika kapasitas dinamis peredam yang dinyatakan pabrikan adalah 600 N·m, maka n_s = 600/420 ≈ 1,43. Nilai ini hanya memenuhi kriteria bila faktor minimum proyek tidak melebihi 1,43 dan kondisi suhu serta putaran juga sesuai.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kapasitas terhadap tuntutan tidak menggantikan analisis respons torsional seluruh sistem atau verifikasi umur lelah poros engkol.</p>
  <h4>Keterkaitan</h4><p>Hasil pemeriksaan batas aman menjadi masukan untuk pemilihan komponen katalog dan keputusan desain akhir.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas torsi puncak sesaat sebagai kapasitas dinamis kontinu dapat memberi kesan aman yang keliru.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>B. Peredam Torsional Viskos pada Ujung Poros Engkol Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin pompa lumpur yang mengalami perubahan beban berulang, pemanasan fluida peredam dan degradasi sambungan dapat berkembang sebelum gejala terlihat pada getaran rumah mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme kerusakan yang dapat mengurangi kemampuan peredam menyerap energi torsional.</p>
  <h4>Poin bahasan</h4><p>Kebocoran atau kehilangan fluida mengurangi disipasi energi dan mengubah karakteristik peredam.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme fisik yang menyebabkan komponen kehilangan fungsi, kapasitas, atau integritas struktural selama operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_d = T_v · ω_rel; P_d adalah daya disipasi, T_v adalah torsi yang didisipasikan, dan ω_rel adalah kecepatan sudut relatif antara bagian inersial dan rumah peredam.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peredam pada pompa lumpur mendisipasikan torsi 18 N·m pada kecepatan sudut relatif 12 rad/s, daya yang berubah menjadi panas adalah P_d = 18 × 12 = 216 W. Panas tersebut perlu dibuang sesuai rancangan termal pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Persamaan daya disipasi tidak menentukan suhu kesetimbangan tanpa data kapasitas panas, luas pelepasan panas, dan kondisi aliran udara.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan mode gagal harus dihubungkan dengan inspeksi berkala, batas suhu, serta catatan perubahan getaran mesin.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan warna, kebocoran, atau kelonggaran karena mesin masih dapat beroperasi menunda deteksi kerusakan yang berkembang.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 3.3 (Mechanical Vibrations, 6th ed., Pearson) dan API 684 Pasal 2.5.</p>
  </details>
  <details>
  <summary><h3>C. Peredam Torsional Viskos pada Ujung Poros Engkol Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin kapal bantu dengan ruang pemasangan terbatas, pilihan katalog harus mencocokkan dimensi hub, putaran maksimum, amplitudo torsi, dan kondisi termal secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun proses pemilihan peredam katalog yang dapat ditelusuri dan diverifikasi.</p>
  <h4>Poin bahasan</h4><p>Ambil nomor model, kurva kapasitas, rentang putaran, dan batas suhu dari dokumen pabrikan yang berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan katalog adalah pencocokan kebutuhan sistem terhadap batas performa dan antarmuka mekanis yang dipublikasikan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_total = J_poros + J_peredam; Notasi J_poros berarti momen inersia bagian poros yang dimodelkan; ejaan dengan spasi ini hanya penanda nama besaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghindari ambiguitas notasi, momen inersia gabungan dapat ditulis J_total = J_shaft + J_damper. Jika J_shaft = 0,42 kg·m² dan J_damper = 0,08 kg·m², maka J_total = 0,50 kg·m². Nilai katalog tersebut tetap harus dimasukkan ke model torsional yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Katalog tidak selalu menyediakan data cukup untuk menghitung respons seluruh rangkaian poros.</p>
  <h4>Keterkaitan</h4><p>Data katalog terverifikasi menjadi dasar pemeriksaan silang terhadap hitungan tangan dan gambar pemasangan.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen hanya dari diameter luar tanpa memeriksa batas putaran dan kapasitas dinamis berisiko menghasilkan komponen yang tidak sesuai.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>D. Peredam Torsional Viskos pada Ujung Poros Engkol Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin kompresor udara dua silinder, pemeriksaan hitungan tangan dapat membantu mendeteksi kesalahan satuan atau data inersia sebelum model numerik yang lebih rinci dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kewajaran frekuensi alami torsional model dua inersia yang dihubungkan poros elastis.</p>
  <h4>Poin bahasan</h4><p>Gunakan geometri poros dan modulus geser dengan satuan konsisten; Periksa apakah momen inersia kedua sisi mengacu pada sumbu yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami torsional adalah frekuensi osilasi bebas yang ditentukan oleh kekakuan puntir dan momen inersia sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros peredam d = 0,024 m (I_p = 3,257 × 10⁻⁸ m⁴), L = 0,65 m, G = 80 GPa memberi k_t = 4.009 N·m/rad. Dengan J_1 = 0,15 kg·m² dan J_2 = 0,09 kg·m², ω_n = √(4.009 × 0,24 / 0,0135) = 266,9 rad/s (f_n = 42,5 Hz). Latihan: tentukan redaman c_t untuk ζ = 0,12.</p>
  <h4>Batas Cakupan</h4><p>Model dua inersia tidak mencakup seluruh distribusi massa, kekakuan, redaman, maupun eksitasi periodik mesin kompresor.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini memberi nilai pembanding awal bagi model analisis torsional multitingkat.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan diameter dalam milimeter sementara panjang poros dinyatakan dalam meter membuat kekakuan puntir meleset besar karena diameter berpangkat empat.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2</p>
  </details>
  <details>
  <summary><h3>E. Peredam Torsional Viskos pada Ujung Poros Engkol Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin truk yang menerima penggantian peredam di bengkel lapangan, prosedur pemasangan dan kebersihan dudukan menentukan apakah komponen baru bekerja sesuai rancangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kerusakan akibat praktik pemasangan dan penanganan yang tidak sesuai.</p>
  <h4>Poin bahasan</h4><p>Gunakan alat penarik atau pemasang yang ditentukan agar hub tidak menerima pukulan langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan dari prosedur pemasangan atau penanganan yang dapat merusak komponen maupun mengubah kondisi kerja sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_baut harus mengikuti nilai dan metode pengencangan yang ditetapkan pabrikan untuk sambungan terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut pengikat hub peredam viskos M12 kelas 10.9 (diameter nominal 12 mm, koefisien torsi K = 0,20) memerlukan gaya prakencang F_i = 42.000 N. Torsi pengencangan T = K·F_i·d = 0,20 × 42.000 × 0,012 = 100,8 N·m. Latihan: hitung torsi jika baut dilumasi sehingga K turun menjadi 0,15.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada nilai torsi baut universal karena kapasitas sambungan dipengaruhi ukuran, kelas baut, pelumasan, dan geometri sambungan.</p>
  <h4>Keterkaitan</h4><p>Catatan pemasangan perlu disimpan bersama nomor seri komponen agar inspeksi dan penelusuran kegagalan dapat dilakukan.</p>
  <h4>Kesalahan umum</h4><p>Memukul peredam hingga masuk ke poros dapat merusak bantalan, hub, atau elemen internal tanpa tanda kerusakan langsung.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10 tentang pemasangan hub dan poros.</p>
  </details>
  <details>
  <summary><h3>F. Peredam Torsional Viskos pada Ujung Poros Engkol Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin penggerak konveyor pabrik semen, keputusan desain harus menimbang hasil analisis torsional, keterbatasan ruang, kemampuan pemasangan, dan ketersediaan komponen pengganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merekam dasar teknis keputusan menerima, mengubah, atau menolak konfigurasi peredam.</p>
  <h4>Poin bahasan</h4><p>Nyatakan konfigurasi poros, inersia, kekakuan, redaman, dan rentang putaran yang dianalisis.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah penetapan konfigurasi yang dipilih setelah kebutuhan, hasil analisis, batas komponen, dan risiko operasi ditinjau bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n²J; n adalah rasio kecepatan yang didefinisikan sebagai kecepatan sisi acuan dibagi kecepatan sisi komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah komponen pada sisi roda gigi memiliki J = 0,015 kg·m² dan rasio kecepatan yang dirujuk ke poros mesin adalah n = 2, maka J_eq = 2² × 0,015 = 0,060 kg·m². Nilai refleksi ini dapat membantu menyusun model konveyor, dengan definisi rasio tetap dicatat agar arah transformasi tidak tertukar.</p>
  <h4>Batas Cakupan</h4><p>Refleksi inersia ideal tidak memasukkan kelonggaran gigi, kehilangan daya, fleksibilitas poros, atau redaman sambungan.</p>
  <h4>Keterkaitan</h4><p>Alasan keputusan akhir menjadi jejak audit bagi perubahan komponen dan evaluasi setelah mesin beroperasi.</p>
  <h4>Kesalahan umum</h4><p>Mengubah ukuran peredam berdasarkan satu puncak respons tanpa memeriksa ulang seluruh rentang operasi dapat memindahkan masalah ke kondisi putaran lain.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>G. Peredam Torsional Viskos pada Ujung Poros Engkol Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin uji laboratorium dengan motor penggerak dan kopling elastis, notasi yang konsisten mencegah kekeliruan saat data sensor sudut, torsi, dan putaran dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan makna simbol dan satuan yang diperlukan untuk membaca analisis torsional.</p>
  <h4>Poin bahasan</h4><p>Gunakan rad sebagai satuan sudut dalam persamaan, meskipun rad secara dimensional tidak berdimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi adalah sistem simbol dan satuan yang memberi arti tidak ambigu pada besaran dalam model dan hasil pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = 2πf; ω_cr = √(k/m); ω_cr adalah frekuensi sudut alami translasi untuk kekakuan k dan massa m, bukan frekuensi alami torsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian motor laboratorium dengan frekuensi 30 Hz, ω = 2π × 30 ≈ 188,5 rad/s. Jika sensor sudut mencatat amplitudo θ = 0,01 rad, besaran tersebut setara dengan sekitar 0,573° karena 0,01 × 180/π ≈ 0,573°.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ω_cr = √(k/m) berlaku untuk model translasi satu derajat kebebasan dan tidak boleh digunakan langsung sebagai rumus torsional.</p>
  <h4>Keterkaitan</h4><p>Notasi yang seragam menghubungkan data eksperimen, hitungan tangan, katalog, dan laporan analisis.</p>
  <h4>Kesalahan umum</h4><p>Mencampur Hz dengan rad/s tanpa faktor 2π menyebabkan salah tafsir frekuensi resonansi.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas Aman Jarak Putaran Kerja terhadap Kecepatan Kritis Torsional</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas aman jarak putaran kerja terhadap kecepatan kritis torsional secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Batas Aman Jarak Putaran Kerja terhadap Kecepatan Kritis Torsional: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada generator diesel dengan poros baja pejal, pemeriksaan silang dapat dilakukan dengan membandingkan kekakuan poros dan inersia dua massa yang terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan estimasi kecepatan kritis torsional dari model dua inersia konsisten dengan hitungan tangan sebelum hasil dipakai untuk menilai jarak operasi.</p>
  <h4>Poin bahasan</h4><p>Untuk poros pejal, hitung momen inersia polar penampang dari diameternya.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak relatif terhadap kecepatan kritis dihitung sebagai |N_op − N_cr| ÷ N_cr × 100%, dengan N_op sebagai putaran kerja dan N_cr sebagai putaran kritis torsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π); N_cr = 60ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros turbin-generator d = 0,055 m (I_p = 8,982 × 10⁻⁷ m⁴), L = 1,40 m, G = 79 GPa memiliki k_t = 50.684 N·m/rad. Dengan J_1 = 1,60 kg·m² dan J_2 = 2,40 kg·m², ω_n = √(50.684 × 4,00 / 3,84) = 229,8 rad/s (f_n = 36,6 Hz). Latihan: cek jarak aman terhadap putaran kerja 1.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini berlaku sebagai estimasi model dua inersia dengan poros seragam dan tumpuan yang tidak menambahkan kekakuan torsional signifikan; jarak 31,6% bukan bukti tunggal bahwa operasi aman.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan hitungan tangan menjadi pembanding awal bagi model transfer-matrix atau model elemen hingga yang memasukkan beberapa massa dan beberapa segmen poros.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur satuan diameter milimeter dengan panjang meter saat menghitung I_p dan k_t, sebab kekeliruan skala pada diameter berpangkat empat dapat sangat mengubah hasil.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Batas Aman Jarak Putaran Kerja terhadap Kecepatan Kritis Torsional: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada rangkaian motor, gearbox, dan pompa sentrifugal, kesalahan lapangan kerap muncul ketika putaran dan inersia di sisi gearbox dipindahkan ke sisi acuan yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kekeliruan penerapan yang dapat membuat pemisahan antara putaran kerja dan kecepatan kritis terlihat lebih besar atau lebih kecil daripada keadaan sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Tentukan dahulu sisi acuan untuk semua putaran, inersia, dan kekakuan sebelum melakukan reduksi model.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan acuan terjadi ketika besaran pada dua sisi transmisi dibandingkan tanpa transformasi rasio yang konsisten, sehingga estimasi frekuensi alami tidak mewakili sistem fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>J_eq = n²J; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); N = 60ω/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gearbox pompa dengan rasio kecepatan acuan n = 3 dan inersia rotor pompa J = 0,20 kg·m², inersia ekuivalen pada sisi acuan menurut konvensi tersebut adalah J_eq = 3² × 0,20 = 1,80 kg·m². Memasukkan 0,20 kg·m² langsung sebagai inersia sisi acuan akan mengabaikan transformasi rasio dan dapat menggeser estimasi frekuensi alami.</p>
  <h4>Batas Cakupan</h4><p>Relasi reduksi inersia itu hanya tepat untuk definisi rasio n yang dinyatakan dan transmisi ideal.</p>
  <h4>Keterkaitan</h4><p>Setelah acuan besaran dipastikan, hasil pengukuran tachometer dan analisis orde dapat digunakan untuk membedakan resonansi torsional dari getaran yang bersumber pada komponen lain.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang lazim ialah memakai rpm motor untuk menilai resonansi sisi pompa tanpa mengubah basis kecepatan, atau menganggap setiap puncak spektrum pada putaran tertentu sebagai kecepatan kritis torsional.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>C. Batas Aman Jarak Putaran Kerja terhadap Kecepatan Kritis Torsional: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada paket turbin uap dan kompresor, keputusan akhir perlu mempertimbangkan seluruh rentang putaran, harmonik eksitasi, serta kondisi transien saat mesin melewati resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dasar keputusan desain yang mengaitkan jarak frekuensi alami dengan sumber eksitasi dan kondisi operasi aktual, bukan hanya dengan satu angka batas umum.</p>
  <h4>Poin bahasan</h4><p>Petakan putaran kontinu, rentang start-up, rentang coast-down, dan putaran trip.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah penetapan konfigurasi dan batas operasi berdasarkan pemisahan resonansi yang terverifikasi terhadap sumber eksitasi serta kriteria tegangan dan keandalan yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemisahan relatif = |N_op − N_cr|/N_cr × 100%; ω_n = √(k_t(J_1+J_2)/(J_1J_2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor dengan kecepatan kritis torsional hasil analisis 2.400 rpm, titik operasi 1.800 rpm memiliki pemisahan relatif |1.800 − 2.400|/2.400 × 100% = 25%. Titik operasi 3.600 rpm memiliki pemisahan 50%. Angka tersebut hanya menunjukkan jarak putaran terhadap satu mode; keputusan tetap memerlukan pemeriksaan harmonik torsi dan tegangan siklik.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu persentase pemisahan yang otomatis menjamin aman untuk semua turbin dan kompresor.</p>
  <h4>Keterkaitan</h4><p>Keputusan ini meneruskan hasil identifikasi mode dan sumber eksitasi menjadi persyaratan desain, pengujian, dan pembatasan rentang operasi.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan desain hanya dari jarak putaran kontinu dapat melewatkan resonansi yang dilalui saat akselerasi atau resonansi harmonik yang tetap berada dekat dengan frekuensi eksitasi.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>D. Batas Aman Jarak Putaran Kerja terhadap Kecepatan Kritis Torsional: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada meja rol penggilingan yang digerakkan motor dan kopling, konsistensi notasi membantu teknisi, perancang, dan analis membandingkan hasil pengukuran dengan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan arti simbol dan satuan agar perhitungan kekakuan, inersia, frekuensi, serta putaran kritis tidak tercampur antarlembar kerja.</p>
  <h4>Poin bahasan</h4><p>Gunakan rad/s untuk kecepatan sudut ketika memasukkan nilai ke persamaan dinamis.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi adalah pemetaan simbol ke besaran fisik beserta satuannya dan basis acuannya, sehingga setiap variabel dalam model dapat ditafsirkan secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_t: kekakuan torsional, N·m/rad; J: momen inersia massa, kg·m²; G: modulus geser, Pa; I_p: momen inersia polar luas, m⁴; ω_n: frekuensi sudut alami, rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rol yang berputar 900 rpm, kecepatan sudutnya adalah ω = 2π × 900/60 = 30π rad/s ≈ 94,25 rad/s. Menuliskan nilai itu sebagai 900 rad/s akan mencampur satuan putaran per menit dengan kecepatan sudut.</p>
  <h4>Batas Cakupan</h4><p>Satuan rad sering diperlakukan tak berdimensi dalam analisis dimensional, tetapi pencantumannya pada besaran sudut tetap membantu mencegah kekeliruan konversi.</p>
  <h4>Keterkaitan</h4><p>Notasi yang seragam memungkinkan hasil pengukuran sudut puntir dan torsi pada rol dicocokkan dengan parameter model dinamis.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan notasi yang umum ialah memakai simbol N untuk kecepatan putaran sekaligus gaya dalam catatan yang sama tanpa memberi indeks atau keterangan.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
  <details>
  <summary><h3>E. Batas Aman Jarak Putaran Kerja terhadap Kecepatan Kritis Torsional: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada transmisi konveyor tambang, model awal dapat memakai beberapa inersia yang terhubung oleh poros dan kopling, tetapi tiap asumsi perlu dicatat sebelum hasilnya dijadikan batas operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan kerja untuk estimasi mode torsional dan kondisi ketika persamaan tersebut perlu diganti atau dilengkapi dengan model yang lebih rinci.</p>
  <h4>Poin bahasan</h4><p>Model dua inersia menganggap tiap inersia terkonsentrasi pada satu simpul dan poros penghubung memiliki kekakuan torsional terwakili.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah hubungan analitis yang digunakan untuk memperoleh estimasi frekuensi alami torsional dengan asumsi geometri, sifat material, dan susunan massa yang dinyatakan secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>I_p = πd⁴/32; k_t = G·I_p/L; ω_n = √(k_t(J_1+J_2)/(J_1J_2)); f_n = ω_n/(2π); J_eq = n²J.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu bentang poros konveyor dengan G = 79 × 10⁹ Pa, d = 0,03 m, dan L = 0,8 m, I_p = π(0,03)⁴/32 = 7,952 × 10⁻⁸ m⁴. Kekakuannya adalah k_t = 79 × 10⁹ × 7,952 × 10⁻⁸/0,8 ≈ 7.853 N·m/rad. Nilai ini dapat dipakai sebagai kekakuan elemen dalam model, tetapi belum menentukan frekuensi alami tanpa nilai inersia yang terhubung.</p>
  <h4>Batas Cakupan</h4><p>Persamaan batang seragam tidak menangkap distribusi massa kontinu, perubahan diameter, kelenturan gigi, kondisi sambungan, maupun redaman; ketidakpastian parameter harus diperhitungkan saat menilai margin operasi.</p>
  <h4>Keterkaitan</h4><p>Estimasi analitis menjadi masukan awal untuk model rotor yang lebih lengkap dan untuk menentukan kebutuhan pengukuran torsi atau getaran selama pengujian.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan dua inersia pada konveyor panjang tanpa memeriksa mode tambahan dapat melewatkan resonansi yang timbul dari bentang poros dan massa antara.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengukuran Kecepatan Kritis Lateral dengan Uji Lari Naik (Run-Up) Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran kecepatan kritis lateral dengan uji lari naik (run-up) sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pengukuran Kecepatan Kritis Lateral dengan Uji Lari Naik (Run-Up) Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal multitingkat, pencatatan satuan yang konsisten membantu membedakan putaran poros dari frekuensi getaran lateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali besaran dan satuan yang lazim dipakai saat menyiapkan pengukuran run-up.</p>
  <h4>Poin bahasan</h4><p>N menyatakan kecepatan putar dalam putaran per menit (rpm); f menyatakan frekuensi getaran dalam hertz (Hz), sedangkan ω menyatakan frekuensi sudut dalam rad/s; x menyatakan perpindahan lateral dalam meter (m) atau mikrometer (µm); A menyatakan amplitudo getaran; m adalah massa efektif dalam kilogram (kg), dan k adalah kekakuan lateral dalam newton per meter (N/m); Transduser perpindahan, sensor kecepatan, atau akselerometer harus dipilih sesuai rentang frekuensi dan kebutuhan pengukuran.</p>
  <h4>Definisi &amp; notasi</h4><p>kecepatan_kritis_lateral = Kecepatan putar ketika frekuensi eksitasi terkait putaran berimpit atau mendekati frekuensi alami lateral rotor dan penyangganya; run_up = Pengujian dengan menaikkan kecepatan mesin secara terkendali sambil merekam respons getaran dan putaran; frekuensi_1X = Frekuensi komponen getaran yang muncul satu kali untuk setiap putaran poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>f₁X = N/60; ω₁X = 2πN/60; ω_cr = 2πN_cr/60.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa yang berputar 1800 rpm, frekuensi 1X adalah 1800/60 = 30 Hz, sedangkan frekuensi sudutnya 2π × 30 ≈ 188,50 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Nilai putaran dari tachometer harus menggunakan basis yang sama dengan data getaran.</p>
  <h4>Keterkaitan</h4><p>Notasi ini menjadi dasar untuk menghubungkan pembacaan tachometer dengan spektrum getaran dan kurva amplitudo terhadap putaran.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan rpm, Hz, dan rad/s dapat menghasilkan penentuan lokasi puncak respons yang keliru.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary)</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Kecepatan Kritis Lateral dengan Uji Lari Naik (Run-Up) Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Untuk kipas industri dengan bantalan lentur, model satu derajat kebebasan dapat memberi perkiraan awal sebelum respons rotordinamik yang lebih lengkap digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan dasar yang mengaitkan kekakuan, massa, dan frekuensi alami lateral.</p>
  <h4>Poin bahasan</h4><p>Model sederhana menganggap rotor dan penyangga dapat diwakili oleh massa efektif m serta kekakuan lateral k.</p>
  <h4>Definisi &amp; notasi</h4><p>massa_efektif = Massa ekuivalen yang berpartisipasi dominan dalam mode lateral yang sedang ditinjau.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_cr = √(k/m); f_n = ω_n/(2π); N_cr = 60f_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas, gunakan k = 1.600.000 N/m dan m = 100 kg. Maka ω_cr = √(1.600.000/100) = √16.000 ≈ 126,49 rad/s, f_n = 126,49/(2π) ≈ 20,13 Hz, dan N_cr ≈ 60 × 20,13 = 1208 rpm.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan tersebut mengandaikan sistem linear dengan satu mode dominan.</p>
  <h4>Keterkaitan</h4><p>Hasil model dapat dibandingkan dengan puncak amplitudo dan perubahan fase yang terukur selama run-up.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak amplitudo selalu tepat sama dengan frekuensi alami tak teredam mengabaikan pengaruh redaman dan laju sapuan putaran.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Kecepatan Kritis Lateral dengan Uji Lari Naik (Run-Up) Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada turbin kecil berpenggerak motor, urutan pemeriksaan dan pencatatan yang disiplin mengurangi risiko salah menafsirkan lonjakan getaran sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur pengolahan data run-up dari pemeriksaan awal sampai estimasi kecepatan kritis.</p>
  <h4>Poin bahasan</h4><p>Periksa pemasangan sensor, arah ukur lateral, kalibrasi, dan kanal tachometer sebelum mesin dijalankan.</p>
  <h4>Definisi &amp; notasi</h4><p>puncak_respons = Nilai amplitudo lokal yang menonjol pada kurva getaran terhadap putaran dan perlu diperiksa terhadap data fase serta spektrum; tachometer = Alat yang menyediakan referensi putaran poros untuk mengaitkan respons dinamik dengan kecepatan operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>f₁X = N/60; ω₁X = 2πN/60; N_cr ≈ N_puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin kecil, puncak respons lateral yang konsisten terukur pada 2400 rpm. Frekuensi 1X pada titik itu adalah 2400/60 = 40 Hz dan frekuensi sudutnya 2π × 40 ≈ 251,33 rad/s; estimasi awal kecepatan kritis adalah 2400 rpm.</p>
  <h4>Batas Cakupan</h4><p>Puncak tunggal tidak cukup untuk menetapkan mode kritis apabila gangguan proses, perubahan beban, atau kualitas sinyal dapat menjelaskan lonjakan tersebut.</p>
  <h4>Keterkaitan</h4><p>Langkah ini menerapkan notasi pada subbab A dan memakai interpretasi model sederhana yang dibahas pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai maksimum dari satu kanal tanpa memeriksa tachometer, fase, atau pengulangan sapuan dapat menandai gangguan sebagai resonansi.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Kecepatan Kritis Lateral dengan Uji Lari Naik (Run-Up) Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor proses, grafik bode dan peta frekuensi membantu membedakan komponen 1X dari komponen getaran lain selama kenaikan putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tabel data run-up serta grafik standar untuk menemukan daerah respons lateral yang menonjol.</p>
  <h4>Poin bahasan</h4><p>Tabel run-up sebaiknya memuat waktu, putaran, amplitudo getaran, fase, dan status kondisi operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>grafik_bode = Penyajian amplitudo dan fase respons sebagai fungsi frekuensi atau kecepatan putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>f₁X = N/60; N = 60f₁X.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam tabel kompresor, puncak respons tercatat pada 3600 rpm. Konversinya adalah 3600/60 = 60 Hz; pada peta frekuensi, titik tersebut perlu dicocokkan dengan garis 1X dan perubahan fase yang bersesuaian.</p>
  <h4>Batas Cakupan</h4><p>Skala grafik, resolusi frekuensi, dan interval pencatatan putaran memengaruhi ketelitian pembacaan lokasi puncak.</p>
  <h4>Keterkaitan</h4><p>Penyajian grafik merangkum data yang dikumpulkan melalui prosedur run-up dan membantu memeriksa konsistensi antar kanal.</p>
  <h4>Kesalahan umum</h4><p>Membaca puncak pada grafik tanpa memeriksa skala sumbu atau jenis komponen spektrum dapat menyebabkan salah identifikasi frekuensi kritis.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Kecepatan Kritis Lateral dengan Uji Lari Naik (Run-Up) Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor generator, keputusan melewati daerah kritis harus mempertimbangkan batas getaran yang berlaku, rancangan mesin, dan ketentuan operasi fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara menilai jarak operasi terhadap kecepatan kritis tanpa mengabaikan kriteria penerimaan yang relevan.</p>
  <h4>Poin bahasan</h4><p>Tentukan kecepatan kritis dari data tervalidasi dan identifikasi rentang ketidakpastian pengukurannya.</p>
  <h4>Definisi &amp; notasi</h4><p>faktor_pemisahan = Ukuran jarak antara kecepatan operasi dan kecepatan kritis menurut definisi yang ditetapkan dalam standar atau spesifikasi; batas_getaran = Kriteria penerimaan atau tindakan yang ditetapkan untuk amplitudo getaran pada kondisi operasi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_n = N_cr/60; S = |N_op − N_cr|/N_cr.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator memiliki kecepatan kritis terukur 3000 rpm dan kecepatan operasi kontinu 3600 rpm. Faktor pemisahan menurut definisi S di atas adalah |3600 − 3000|/3000 = 0,20 atau 20 persen. Penerimaan nilai tersebut tetap harus diperiksa terhadap kriteria proyek yang berlaku.</p>
  <h4>Batas Cakupan</h4><p>Nilai faktor pemisahan pada contoh bukan batas universal.</p>
  <h4>Keterkaitan</h4><p>Penilaian keselamatan menggunakan hasil estimasi kritis dan pembacaan grafik, lalu menerjemahkannya menjadi keputusan operasi yang terdokumentasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu angka faktor pemisahan sebagai aturan umum untuk semua mesin dapat menghasilkan keputusan operasi yang tidak sesuai.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>F. Pengukuran Kecepatan Kritis Lateral dengan Uji Lari Naik (Run-Up) Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Saat menguji blower berkecepatan tinggi, perlindungan personel dan integritas rotor harus menjadi prioritas sebelum pencarian puncak respons dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi yang dapat merusak mesin atau membuat hasil run-up tidak dapat dipercaya.</p>
  <h4>Poin bahasan</h4><p>Hentikan pengujian jika getaran meningkat tajam, muncul bunyi benturan, atau terjadi indikasi gesekan rotor dengan komponen diam.</p>
  <h4>Definisi &amp; notasi</h4><p>sinyal_jenuh = Kondisi ketika keluaran sensor atau sistem akuisisi mencapai batas rentangnya sehingga amplitudo sebenarnya tidak lagi terwakili; gesekan_rotor = Kontak tidak diinginkan antara bagian rotor dan bagian stasioner yang dapat menimbulkan panas, kerusakan, dan perubahan respons.</p>
  <h4>Rumus &amp; prosedur</h4><p>f₁X = N/60.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blower, alarm getaran aktif saat pembacaan putaran 1500 rpm. Frekuensi 1X pada saat itu adalah 1500/60 = 25 Hz. Pengujian dihentikan dan kondisi mesin diperiksa, bukan diteruskan hanya untuk mencari puncak yang lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Penghentian uji harus mengikuti batas proteksi mesin dan prosedur keselamatan fasilitas.</p>
  <h4>Keterkaitan</h4><p>Pencegahan mode gagal melindungi mesin sekaligus menjaga agar data run-up yang dipakai untuk menetapkan kecepatan kritis tetap sahih.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan proteksi atau meneruskan pengujian setelah tanda bahaya muncul dapat meningkatkan risiko kerusakan rotor dan membahayakan personel.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Mode Gagal Lelah Poros akibat Resonansi Torsional yang Terlewat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mode gagal lelah poros akibat resonansi torsional yang terlewat secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Mode Gagal Lelah Poros akibat Resonansi Torsional yang Terlewat: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak kompresor reciprocating, grafik amplitudo respons torsional harus dibaca bersama frekuensi eksitasi harmonik, bukan sebagai kurva kecepatan putar saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah puncak respons torsional berimpit dengan harmonik torsi kompresor dan mengenali kondisi yang dapat memicu retak lelah poros.</p>
  <h4>Poin bahasan</h4><p>Catat satuan frekuensi pada grafik, misalnya Hz, rad/s, atau siklus per menit, sebelum membandingkan nilainya.</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi torsional terjadi ketika frekuensi eksitasi torsi berada dekat frekuensi alami torsional sehingga respons sudut atau tegangan bolak-balik meningkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua inersia yang dihubungkan poros elastis, k_t = G·I_p/L, I_p = πd⁴/32, ω_n = √(k_t(J_1+J_2)/(J_1J_2)), dan f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pompa berdiameter d = 0,036 m (I_p = 1,649 × 10⁻⁷ m⁴), L = 0,75 m, G = 80 GPa memberi k_t = 17.589 N·m/rad. Dengan J_1 = 0,18 kg·m² dan J_2 = 0,11 kg·m², ω_n = √(17.589 × 0,29 / 0,0198) = 507,6 rad/s (f_n = 80,8 Hz). Latihan: hitung tegangan geser dinamik untuk amplitudo puntir 0,008 rad.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dua inersia merupakan penyederhanaan; poros bertingkat, kopling fleksibel, dan beberapa massa rotor memerlukan model sistem dengan banyak derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Hasil pembacaan grafik menjadi masukan untuk evaluasi batas aman tegangan bolak-balik dan penentuan rentang kecepatan terlarang.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan putaran poros dalam rpm langsung dengan frekuensi alami dalam Hz tanpa konversi dan tanpa memperhitungkan orde harmonik.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5</p>
  </details>
  <details>
  <summary><h3>B. Mode Gagal Lelah Poros akibat Resonansi Torsional yang Terlewat: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada transmisi roda gigi mesin pengangkat, pemeriksaan batas aman perlu memasukkan torsi transien ketika beban mulai terangkat, bukan hanya torsi rata-rata selama operasi stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kriteria penerimaan yang menghubungkan tegangan geser bolak-balik, kekuatan lelah terkoreksi, dan faktor keamanan.</p>
  <h4>Poin bahasan</h4><p>Bedakan torsi rata-rata dari amplitudo torsi bolak-balik yang menghasilkan siklus lelah.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan lelah adalah rasio kapasitas lelah yang diizinkan terhadap tegangan lelah yang dihitung untuk kondisi dan umur desain yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk poros pejal berdiameter d, tegangan geser nominal akibat torsi T adalah τ = 16T/(πd³).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros pejal berdiameter 0,03 m dengan amplitudo torsi 18 N·m, tegangan geser nominal bolak-balik ialah τ_a = 16 × 18/(π × 0,03³) = 3,40 × 10⁶ Pa, atau 3,40 MPa. Nilai ini belum memasukkan faktor konsentrasi tegangan maupun koreksi permukaan.</p>
  <h4>Batas Cakupan</h4><p>Nilai tegangan nominal saja tidak cukup untuk menyatakan aman.</p>
  <h4>Keterkaitan</h4><p>Kriteria batas aman mengubah hasil analisis resonansi menjadi persyaratan dimensi poros, material, dan pembatasan operasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap faktor keamanan terhadap luluh statis otomatis menjamin umur lelah saat poros menerima torsi siklik dekat resonansi.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>C. Mode Gagal Lelah Poros akibat Resonansi Torsional yang Terlewat: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada poros penggerak kipas menara pendingin, retak dapat berawal dari alur pasak lalu berkembang akibat siklus torsi berulang yang diperkuat ketidakstabilan kecepatan motor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk kerusakan yang berhubungan dengan resonansi torsional agar inspeksi dan tindakan pencegahan diarahkan ke lokasi serta mekanisme yang tepat.</p>
  <h4>Poin bahasan</h4><p>Retak lelah torsional dapat bermula di diskontinuitas geometri dan berkembang melintang atau mengikuti bidang geser.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal lelah torsional adalah kerusakan progresif akibat tegangan geser berulang, yang pada akhirnya mengurangi luas penampang efektif sampai poros patah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan geser nominal pada poros pejal dapat diperkirakan dengan τ = 16T/(πd³); tegangan lokal meningkat oleh konsentrasi tegangan dan respons dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros kipas pejal berdiameter 0,05 m yang menerima amplitudo torsi 120 N·m, τ_a = 16 × 120/(π × 0,05³) = 4.889.000 Pa, atau sekitar 4,89 MPa. Angka nominal tersebut tidak mencakup penguatan tegangan di dasar alur pasak.</p>
  <h4>Batas Cakupan</h4><p>Pola permukaan patah tidak boleh digunakan sendirian untuk memastikan penyebab.</p>
  <h4>Keterkaitan</h4><p>Identifikasi lokasi awal retak membantu menentukan apakah mitigasi harus berupa perubahan geometri, peredaman, pengaturan kecepatan, atau perbaikan sambungan.</p>
  <h4>Kesalahan umum</h4><p>Mengganti poros yang patah dengan komponen berdimensi sama tanpa menyelidiki sumber eksitasi yang menyebabkan siklus tegangan berulang.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 9</p>
  </details>
  <details>
  <summary><h3>D. Mode Gagal Lelah Poros akibat Resonansi Torsional yang Terlewat: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada mixer industri dengan kopling elastomer, angka torsi nominal pada katalog tidak dengan sendirinya membuktikan bahwa kopling cocok untuk spektrum torsi berdenyut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kopling berdasarkan kapasitas torsi, rentang kecepatan, kekakuan torsional, batas suhu, dan kesesuaian dengan kondisi dinamis mesin.</p>
  <h4>Poin bahasan</h4><p>Baca definisi kapasitas torsi katalog dan pastikan apakah nilainya kontinu, puncak, atau hanya berlaku untuk durasi singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsional komponen adalah perubahan torsi yang diperlukan untuk menghasilkan perubahan sudut puntir tertentu, dan nilainya memengaruhi respons dinamis sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika katalog memberikan kekakuan torsional k_t dan inersia yang terhubung J_1 serta J_2, pendekatan dua inersia memberi ω_n = √(k_t(J_1+J_2)/(J_1J_2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kopling dengan k_t = 12.000 N·m/rad yang menghubungkan rotor mixer J_1 = 0,20 kg·m² dan beban J_2 = 0,30 kg·m², ω_n = √(12.000 × 0,50/(0,20 × 0,30)) = √100.000 = 316,2 rad/s. Frekuensi alami pendekatannya adalah f_n = 316,2/(2π) = 50,3 Hz.</p>
  <h4>Batas Cakupan</h4><p>Data katalog hanya berlaku untuk konfigurasi, suhu, dan kondisi pemasangan yang dinyatakan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Pemilihan komponen harus diselaraskan dengan analisis sistem lengkap agar komponen pengganti tidak memindahkan resonansi ke rentang operasi.</p>
  <h4>Kesalahan umum</h4><p>Memilih kopling hanya karena diameter lubang dan torsi nominalnya cocok, sementara kekakuan torsional atau batas kecepatan tidak diperiksa.</p>
  <p><strong>Sumber:</strong> Norton (2020) Machine Design: An Integrated Approach (6th ed., Pearson) Bab 10</p>
  </details>
  <details>
  <summary><h3>E. Mode Gagal Lelah Poros akibat Resonansi Torsional yang Terlewat: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pompa sentrifugal berpenggerak motor, model komputasi perlu diperiksa silang dengan estimasi sederhana agar kesalahan satuan atau inersia tidak luput dari peninjauan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kewajaran keluaran model dengan hitungan tangan yang transparan dan dapat diulang oleh perancang lain.</p>
  <h4>Poin bahasan</h4><p>Tuliskan semua inersia dalam kg·m² dan kekakuan torsional dalam N·m/rad.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi independen terhadap hasil analisis utama dengan metode sederhana yang menggunakan asumsi dan satuan yang dapat dilacak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk poros pejal seragam, k_t = G·I_p/L dan I_p = πd⁴/32; untuk dua inersia, ω_n = √(k_t(J_1+J_2)/(J_1J_2)) dan f_n = ω_n/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros baja dengan G = 80 × 10⁹ Pa, d = 0,03 m, dan L = 0,6 m, I_p = π(0,03)⁴/32 = 7,952 × 10⁻⁸ m⁴ dan k_t = 80 × 10⁹ × 7,952 × 10⁻⁸/0,6 = 10.603 N·m/rad. Jika J_1 = 0,10 kg·m² dan J_2 = 0,15 kg·m², ω_n = √(10.603 × 0,25/(0,10 × 0,15)) = 420,2 rad/s, sehingga f_n = 420,2/(2π) = 66,9 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hitungan tangan mengabaikan fleksibilitas lokal, redaman, dan mode tambahan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan silang memberikan dasar untuk menilai apakah keluaran perangkat lunak konsisten dengan fisika sistem sebelum keputusan desain dibuat.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan momen inersia massa dalam kg·m² sebagai momen kutub luas dalam m⁴ pada rumus kekakuan poros.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4</p>
  </details>
  <details>
  <summary><h3>F. Mode Gagal Lelah Poros akibat Resonansi Torsional yang Terlewat: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin penghancur di bengkel perawatan, pemasangan kopling dengan ketidakselarasan dan pengencangan baut yang tidak merata dapat menambah getaran serta memperburuk beban siklik poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah praktik pemasangan dan perbaikan yang mengubah kondisi batas sistem atau menimbulkan konsentrasi tegangan baru.</p>
  <h4>Poin bahasan</h4><p>Jaga keselarasan poros dan ikuti urutan serta torsi pengencangan yang ditentukan pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan di bengkel adalah penyimpangan proses pemasangan atau perbaikan yang mengubah geometri, kekakuan, redaman, atau kondisi kerja sistem poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi torsi puntir poros pejal, τ = 16T/(πd³); perubahan diameter lokal yang kecil dapat menaikkan tegangan nominal secara nyata karena ketergantungan pada d³.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros pejal berdiameter 0,04 m dengan torsi 80 N·m, τ = 16 × 80/(π × 0,04³) = 6.366.000 Pa, atau 6,37 MPa. Jika diameter efektif pada bagian yang dikerjakan turun menjadi 0,038 m, tegangan nominal menjadi 16 × 80/(π × 0,038³) = 7,42 MPa.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tersebut menganggap poros bulat pejal dan torsi seragam.</p>
  <h4>Keterkaitan</h4><p>Mutu pelaksanaan menentukan apakah kondisi nyata tetap sesuai asumsi analisis dan spesifikasi komponen.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan bekas retak dengan menggerinda tanpa memeriksa kedalaman retak, diameter akhir, radius transisi, dan kelayakan poros untuk dipakai kembali.</p>
  <p><strong>Sumber:</strong> API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
  <details>
  <summary><h3>G. Mode Gagal Lelah Poros akibat Resonansi Torsional yang Terlewat: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada rangkaian turbin uap dan generator, keputusan akhir perlu mempertimbangkan perubahan kecepatan selama start-up serta kebutuhan melewati daerah resonansi dengan prosedur yang terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun keputusan desain yang dapat ditelusuri dari hasil analisis, batas operasi, dan konsekuensi kegagalan.</p>
  <h4>Poin bahasan</h4><p>Pilih perubahan desain berdasarkan penyebab dominan, seperti pemisahan frekuensi, pengurangan eksitasi, atau penambahan redaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan konfigurasi dan batas operasi yang memenuhi persyaratan kekuatan, umur lelah, fungsi, serta keselamatan berdasarkan bukti analisis yang terdokumentasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk poros pejal seragam, k_t = G·I_p/L dengan I_p = πd⁴/32; frekuensi alami harus dibandingkan dengan frekuensi eksitasi dan harmoniknya sepanjang rentang operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk poros generator dengan G = 80 × 10⁹ Pa, d = 0,06 m, dan L = 1,2 m, I_p = π(0,06)⁴/32 = 1,272 × 10⁻⁶ m⁴, sehingga k_t = 80 × 10⁹ × 1,272 × 10⁻⁶/1,2 = 84.823 N·m/rad. Nilai ini dapat dipakai sebagai masukan model, tetapi belum cukup untuk menetapkan frekuensi alami tanpa inersia rotor dan generator.</p>
  <h4>Batas Cakupan</h4><p>Keputusan akhir tidak boleh didasarkan pada frekuensi alami poros terisolasi saja.</p>
  <h4>Keterkaitan</h4><p>Dokumentasi keputusan menghubungkan analisis resonansi, kriteria lelah, pemilihan komponen, dan prosedur operasi menjadi satu dasar persetujuan desain.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui rancangan hanya karena frekuensi alami nominal berada di luar putaran operasi normal, tanpa memeriksa harmonik, transien, dan variasi parameter.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2 (Mechanical Vibration Vocabulary) / API 684 Pasal 2.6 (Tutorial on Rotordynamics)</p>
  </details>
</details>
