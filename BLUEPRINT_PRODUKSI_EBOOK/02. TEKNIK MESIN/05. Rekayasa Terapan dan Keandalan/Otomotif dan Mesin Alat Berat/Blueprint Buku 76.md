<h1>Kontak dengan Jalan: Ban dan Roda</h1>

<h2>Daftar Bab Buku 76</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas ban dan roda kendaraan: enam fungsi utama ban, lingkaran gesekan, hambatan gulir, konstruksi bias dan radial, kode ukuran metrik, Load Index, Speed Rating, tekanan dan suhu operasi (termasuk TPMS dan nitrogen), cengkeraman kering/basah dan aquaplaning, pola aus tapak, perbaikan aman (patch-plug) vs penggantian wajib, rotasi dan torsi mur roda, armada truk/bus (CPK, retreading, tire cage), ban alat berat OTR (TKPH), pengujian/label energi, serta pembuangan/daur ulang singkat (rujuk Bidang 09). Penyetelan alignment dan suspensi dibahas pada Buku 75; drivetrain pada Buku 77.</p>

<details>
<summary><h2>Bab 1: Peran Ban dan Roda sebagai Satu-Satunya Kontak ke Jalan</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan enam fungsi utama ban pneumatik dan batas cengkeraman pada area kontak kecil.</p>
  <details>
  <summary><h3>A. Enam fungsi utama ban pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan peran menanggung beban, meneruskan torsi, mengerem, membelok, meredam kejutan, dan menjaga efisiensi gulir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan peran menanggung beban, meneruskan torsi, mengerem, membelok, meredam kejutan, dan menjaga efisiensi gulir.</p>
  <h4>Poin bahasan</h4><p>Ban adalah komponen serbaguna yang menahan beban vertikal kendaraan sekaligus menghasilkan gaya longitudinal dan lateral melalui area kontak kecil. (Pacejka, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Contact patch; F_x (traksi/rem); F_y (lateral); F_z (beban normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi gaya utama yang sedang bekerja (akselerasi, rem, atau belok). 2. Ingat batas lingkaran gesekan gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada mobil 1.600 kg (~15.700 N) dengan tekanan 220 kPa, luas total keempat area kontak sekitar 0,071 m^2 (~178 cm^2 per ban). Hitung tekanan rata-rata bila total luas kontak terukur 0,064 m^2.</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar fungsi ban makro.</p>
  <h4>Keterkaitan</h4><p>Pembuka utama seluruh Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mengira performa mobil hanya ditentukan tenaga mesin tanpa mutu ban.</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran gesekan (friction circle / Kamm circle)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa total gaya pengereman dan gaya belok tidak dapat melampaui batas gesekan ban-aspal secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa total gaya pengereman dan gaya belok tidak dapat melampaui batas gesekan ban-aspal secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Hubungan akar(F_x^2 + F_y^2) kurang dari atau sama dengan mu × F_z menunjukkan trade-off nyata saat mengerem keras di dalam tikungan. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>mu = koefisien gesekan; F_z = beban normal ban.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung gaya gesek maksimum mu × F_z. 2. Alokasikan porsi pengereman vs belok di dalam batas lingkaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: bila mu = 0,80 dan F_z = 4.000 N, gaya maksimum adalah 3.200 N. Jika pengereman memakai F_x = 2.400 N, sisa gaya belok maksimum hanyalah akar(3200^2 - 2400^2) = 2.117 N. Hitung sisa gaya belok jika F_x = 3.000 N.</p>
  <h4>Batas Cakupan</h4><p>Model gesekan isotropik ideal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 75 (understeer/oversteer) ke ban Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mengerem mendadak penuh di tengah tikungan licin lalu heran mobil meluncur lurus.</p>
  </details>
  <details>
  <summary><h3>C. Hambatan gulir (rolling resistance) dan efisiensi energi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rugi energi akibat deformasi siklik karet (histeresis) saat tapak ban bergulir di aspal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rugi energi akibat deformasi siklik karet (histeresis) saat tapak ban bergulir di aspal.</p>
  <h4>Poin bahasan</h4><p>Hambatan gulir F_r = C_rr × F_z menyumbang porsi signifikan konsumsi bahan bakar mobil penumpang dan jarak tempuh EV. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>C_rr tipikal ban mobil penumpang modern = 0,007 hingga 0,012.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah beban total kendaraan ke Newton. 2. Kalikan dengan koefisien C_rr untuk memperoleh daya rugi gulir F_r × v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mobil 1.500 kg (14.715 N) dengan C_rr = 0,010 melaju 100 km/jam (27,8 m/s) mengalami F_r = 147 N dan rugi daya 4,09 kW. Hitung rugi daya jika tekanan kurang menaikkan C_rr ke 0,014.</p>
  <h4>Batas Cakupan</h4><p>Fokus efisiensi mekanik gulir; kimia karet di rumpun Polimer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke analisis efisiensi jarak tempuh ban EV pada Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ban tekanan rendah tidak berpengaruh pada borosnya bahan bakar.</p>
  </details>
  <details>
  <summary><h3>D. Batas cakupan buku terhadap Buku 75 dan ilmu polimer</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pembagian materi dengan sistem kemudi/suspensi (Buku 75) serta kimia karet (rumpun Polimer).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan pembagian materi dengan sistem kemudi/suspensi (Buku 75) serta kimia karet (rumpun Polimer).</p>
  <h4>Poin bahasan</h4><p>Buku 76 berfokus pada konstruksi ban, kode ukuran, tekanan/suhu, pola aus, penggantian/retread, dan armada niaga. (Halderman, 2020; UNECE, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 75 (alignment/suspensi) vs Buku 76 (ban/roda) vs Bidang 09 (limbah ban).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Rujuk Buku 75 saat sumber masalah ada pada camber/caster/toe. 2. Rujuk Bidang 09 untuk pengolahan limbah ban akhir pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Masalah ban aus bahu dalam dapat dipicu sudut camber (Buku 75) atau tekanan kurang (Buku 76). Sebutkan dua parameter yang menjadi fokus utama Buku 76.</p>
  <h4>Batas Cakupan</h4><p>Menjaga bebas duplikasi lintas buku.</p>
  <h4>Keterkaitan</h4><p>Penghubung Buku 75 ke Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mencari detail kimia vulkanisasi karet di dalam buku servis roda.</p>
  </details>
  <details>
  <summary><h3>E. Standar dan pelabelan keselamatan ban global</h3></summary>
  <p><strong>Catatan:</strong> Mengenali penandaan wajib DOT, ECE, SNI, dan indikator batas keausan tapak (TWI).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali penandaan wajib DOT, ECE, SNI, dan indikator batas keausan tapak (TWI).</p>
  <h4>Poin bahasan</h4><p>Di Indonesia, ban yang beredar wajib memenuhi SNI dan kode produksi DOT/minggu-tahun pembuatan untuk melacak umur simpan karet. (Halderman, 2020; UNECE, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>TWI = Tread Wear Indicator (tonjolan 1,6 mm di dalam alur utama); DOT WWYY.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca 4 digit akhir kode DOT (minggu dan tahun produksi). 2. Periksa kedalaman alur dibanding tonjolan TWI.</p>
  <h4>Contoh &amp; latihan</h4><p>Ban berkode akhir '1424' diproduksi pada minggu ke-14 tahun 2024. Sebutkan satu alasan mengapa ban baru yang tersimpan lama bertahun-tahun tetap mengalami penuaan karet (hardening).</p>
  <h4>Batas Cakupan</h4><p>Orientasi regulasi mutu dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembacaan spesifikasi ukuran Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membeli ban stok gudang tua hanya karena alur tapaknya masih tampak tebal.</p>
  </details>
  <details>
  <summary><h3>F. Anatomi dasar roda: ban dan pelek sebagai satu sistem</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagian bead, sidewall, shoulder, tread, belt, carcass, serta rim flange dan valve stem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagian bead, sidewall, shoulder, tread, belt, carcass, serta rim flange dan valve stem.</p>
  <h4>Poin bahasan</h4><p>Kesatuan kedap udara antara bead ban tubeless dan bahu pelek (bead seat) menentukan keamanan tekanan sepanjang perjalanan. (Halderman, 2020; UNECE, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Tubeless vs tube-type; rim width; bead seat; valve stem.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi karet pentil (valve stem) setiap kali ganti ban. 2. Pastikan ukuran lebar pelek sesuai rentang yang diizinkan pabrikan ban.</p>
  <h4>Contoh &amp; latihan</h4><p>Pentil karet yang getas retak dapat menyebabkan kebocoran halus misterius di kecepatan tinggi meski tapak ban tidak tertusuk paku. Sebutkan fungsi lapisan inner liner pada ban tubeless.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 1 dan membuka konstruksi ban Bab 2.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasang ban terlalu lebar pada pelek sangat sempit sehingga bead tidak duduk sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Konstruksi Ban: Bias, Radial, dan Komponen Internal</h2></summary>
<p><strong>Catatan:</strong> Membandingkan susunan benang karkas ban bias dan radial serta peran lapisan sabuk baja.</p>
  <details>
  <summary><h3>A. Konstruksi ban bias (diagonal-ply)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lapisan kain nilon yang disusun menyilang 30° hingga 40° dari bead ke bead.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan lapisan kain nilon yang disusun menyilang 30° hingga 40° dari bead ke bead.</p>
  <h4>Poin bahasan</h4><p>Ban bias memiliki dinding samping sangat kuat menahan benturan samping namun menghasilkan panas lebih tinggi dan stabilitas belok lebih rendah dibanding radial. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Bias-ply; sudut benang 30-40°; kekuatan sidewall tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ban bias hanya untuk aplikasi kecepatan lambat, forklift tertentu, atau off-road ekstrem khusus. 2. Hindari mencampur ban bias dan radial pada satu sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat ban bias bergulir, lapisan kain yang menyilang saling bergesekan sehingga menghasilkan gesekan internal (histeresis) dan keausan lebih cepat. Sebutkan satu keunggulan utama ban bias untuk alat berat lambat di lahan berbatu.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan historis dan aplikasi khusus.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 2 (Konstruksi Ban).</p>
  <h4>Kesalahan umum</h4><p>Mencampur ban bias di kiri dan radial di kanan pada satu poros kemudi.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi ban radial dan keunggulan sabuk baja</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan benang karkas tegak lurus 90° yang dipadukan sabuk baja (steel belt) kaku di bawah tapak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan benang karkas tegak lurus 90° yang dipadukan sabuk baja (steel belt) kaku di bawah tapak.</p>
  <h4>Poin bahasan</h4><p>Struktur radial memisahkan fungsi kelenturan dinding samping dari kekakuan tapak sehingga hambatan gulir turun dan umur tapak jauh lebih panjang. (Pacejka, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Radial-ply (simbol R); steel belt; cap ply nilon.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan mobil penumpang modern memakai ban radial sesuai spesifikasi. 2. Periksa deformasi rata tapak saat berbelok.</p>
  <h4>Contoh &amp; latihan</h4><p>Sabuk baja pada ban radial mencegah tapak menguncup saat menikung sehingga area kontak tetap rata dan cengkeraman basah meningkat signifikan. Mengapa dinding samping ban radial tampak sedikit 'mengembung' meski tekanannya sudah benar?</p>
  <h4>Batas Cakupan</h4><p>Konstruksi standar mobil dan truk modern.</p>
  <h4>Keterkaitan</h4><p>Membandingkan langsung Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Menambah tekanan ban radial berlebihan hanya karena melihat dinding sampingnya tampak agak melendung.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi tapak (tread pattern) dan pembuangan air</h3></summary>
  <p><strong>Catatan:</strong> Membedakan alur melingkar (circumferential), alur lateral, dan sipes mikro untuk memecah film air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan alur melingkar (circumferential), alur lateral, dan sipes mikro untuk memecah film air.</p>
  <h4>Poin bahasan</h4><p>Alur utama berfungsi menyalurkan air ke belakang agar tapak tetap menyentuh aspal basah dan mencegah aquaplaning. (Pacejka, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Sipes; void ratio; symmetric, asymmetric, directional tread.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih pola ban sesuai iklim (jalan hujan tropis vs kering). 2. Perhatikan penanda arah panah 'Rotation' atau sisi 'Outside' saat pemasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ban asimetris memiliki blok luar besar untuk stabilitas tikungan kering dan alur dalam rapat untuk membuang air hujan. Mengapa ban berpola searah (directional) kehilangan performa pembuangan air bila dipasang terbalik?</p>
  <h4>Batas Cakupan</h4><p>Hubungan pola tapak dan keselamatan basah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke risiko aquaplaning Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasang ban asimetris dengan tulisan 'Inside' menghadap keluar.</p>
  </details>
  <details>
  <summary><h3>D. Ban run-flat (RFT) dan ban khusus kendaraan listrik (EV)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penguat dinding samping (self-supporting) pada ban RFT dan lapisan busa peredam suara pada ban EV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penguat dinding samping (self-supporting) pada ban RFT dan lapisan busa peredam suara pada ban EV.</p>
  <h4>Poin bahasan</h4><p>Ban RFT mampu menopang bobot mobil sementara saat tekanan nol (umumnya hingga ~80 km pada 80 km/jam), sedangkan ban EV menekankan rendah bising dan beban tinggi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>RFT = Run-Flat Tire; HL = High Load; foam acoustic absorber.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Wajibkan sistem TPMS aktif pada mobil pemakai ban RFT. 2. Evaluasi kompromi bobot lebih berat dan bantingan lebih keras.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa lampu peringatan TPMS, pengemudi mobil ber-RFT sering tidak menyadari bahwa satu bannya telah kempes total karena dinding sampingnya tetap kaku. Mengapa ban EV cenderung memakai busa peredam suara di bagian dalam tapak?</p>
  <h4>Batas Cakupan</h4><p>Teknologi konstruksi ban modern.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju pembahasan tren konstruksi ban masa depan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menambal ban RFT sembarangan setelah dijalankan jauh dalam kondisi tanpa angin.</p>
  </details>
  <details>
  <summary><h3>E. Peran pelek baja, aluminium cor, dan forged</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kekuatan terhadap benturan, bobot tak tersuspensi, dan biaya pembuatan ketiga jenis pelek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kekuatan terhadap benturan, bobot tak tersuspensi, dan biaya pembuatan ketiga jenis pelek.</p>
  <h4>Poin bahasan</h4><p>Pelek aluminium forged jauh lebih ringan dan kuat dibanding cor biasa sehingga menurunkan massa unsprung dan respons suspensi membaik. (Reimpell et al., 2001)</p>
  <h4>Definisi &amp; notasi</h4><p>Steel rim; cast alloy; flow-formed; forged alloy; PCD &amp; center bore.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan nilai PCD, center bore, dan offset (ET) cocok penuh dengan hub roda. 2. Gunakan hub-centric ring bila center bore pelek lebih besar dari hub.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelek baja penyok di jalan berlubang masih dapat diperbaiki ketuk, sedangkan pelek aluminium cor cenderung retak dan rawan bocor halus. Mengapa center bore yang tidak pas dapat memicu getaran meski baut roda sudah kencang?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2 dan membuka kode ukuran Bab 3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi integrasi ban-pelek Bab 1F.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hanya baut roda (lug-centric) pada pelek aftermarket ber-center bore terlalu besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Membaca Ukuran Ban, Load Index, dan Speed Rating</h2></summary>
<p><strong>Catatan:</strong> Melatih penguraian kode samping ban (misal 205/55R16 91V) beserta perhitungan diameter luar dan kapasitas beban.</p>
  <details>
  <summary><h3>A. Arti kode dimensi ban metrik (205/55R16)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lebar tapak, tinggi dinding samping (aspect ratio), dan diameter luar total ban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar tapak, tinggi dinding samping (aspect ratio), dan diameter luar total ban.</p>
  <h4>Poin bahasan</h4><p>Tinggi dinding samping adalah persentase aspect ratio terhadap lebar tapak, bukan angka tetap dalam milimeter. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>OD = (2 × W × AR/100) + (D_rim × 25,4) dalam mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ubah diameter pelek inci ke mm (×25,4). 2. Hitung tinggi dinding samping. 3. Jumlahkan dua sisi dinding + diameter pelek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ban 205/55R16 memiliki dinding samping 205 × 0,55 = 112,75 mm; diameter pelek 16 × 25,4 = 406,4 mm; sehingga diameter luar total OD = 2(112,75) + 406,4 = 631,9 mm. Hitung OD untuk ban 225/45R17.</p>
  <h4>Batas Cakupan</h4><p>Standar penomoran ban penumpang ISO/metrik.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi evaluasi ganti ukuran Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka '55' pada 205/55R16 berarti tebal dinding samping tepat 55 mm.</p>
  </details>
  <details>
  <summary><h3>B. Load Index (indeks beban) dan margin keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan beban maksimum aman per ban dari tabel Load Index standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan beban maksimum aman per ban dari tabel Load Index standar.</p>
  <h4>Poin bahasan</h4><p>Ban tidak boleh memiliki kapasitas beban lebih rendah dari spesifikasi pabrikan kendaraan untuk menghindari panas berlebih dan pecah ban. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh umum: LI 84 (500 kg), LI 91 (615 kg), LI 95 (690 kg), LI 100 (800 kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari bobot sumbu maksimum (GAWR) pada pelat pintu. 2. Bagi dua untuk mendapat beban minimum per ban. 3. Pilih LI sama atau lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika GAWR belakang sebuah MPV adalah 1.150 kg, beban minimum per ban adalah 575 kg sehingga minimal memerlukan LI 89 (580 kg) atau lebih aman LI 91 (615 kg). Cek apakah ban LI 84 (500 kg) aman dipasang pada sumbu tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan beban struktural ban.</p>
  <h4>Keterkaitan</h4><p>Melengkapi manajemen beban Buku 75 Bab 12E.</p>
  <h4>Kesalahan umum</h4><p>Memilih ban dengan LI lebih rendah hanya karena harga lebih murah atau tampilan tipis.</p>
  </details>
  <details>
  <summary><h3>C. Speed Rating (peringkat kecepatan) dan struktur sabuk</h3></summary>
  <p><strong>Catatan:</strong> Memahami kode huruf batas kecepatan maksimum kontinu (H, V, W, Y) dan pengaruhnya pada kekakuan dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kode huruf batas kecepatan maksimum kontinu (H, V, W, Y) dan pengaruhnya pada kekakuan dinding.</p>
  <h4>Poin bahasan</h4><p>Ban ber-speed rating lebih tinggi dilengkapi lapisan penguat ekstra (nilon cap ply) agar tahan gaya sentrifugal dan suhu tinggi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>S (180), T (190), H (210), V (240), W (270), Y (300 km/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih speed rating minimal setara rekomendasi pabrikan mobil. 2. Catat bahwa penurunan tekanan angin menurunkan batas kecepatan aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang ban kode Q (160 km/jam) pada sedan yang dirancang untuk ban V (240 km/jam) tidak hanya mengurangi batas kecepatan tetapi juga melemahkan ketajaman respons belok. Sebutkan satu dampak pada suhu ban bila dijalankan melampaui speed rating.</p>
  <h4>Batas Cakupan</h4><p>Kesesuaian performa kecepatan dan termal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka speed rating tinggi otomatis membuat ban lebih awet aus di jalan kota.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung deviasi speedometer saat ganti ukuran ban</h3></summary>
  <p><strong>Catatan:</strong> Menilai persentase perubahan keliling roda dan kesalahan baca speedometer ketika mengganti ukuran ban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai persentase perubahan keliling roda dan kesalahan baca speedometer ketika mengganti ukuran ban.</p>
  <h4>Poin bahasan</h4><p>Aturan praktis bengkel menjaga selisih diameter luar total OD di bawah +/- 2% hingga 3% agar odometer dan ABS tetap akurat. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>%ΔOD = [(OD_baru - OD_lama) / OD_lama] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung OD_lama dan OD_baru dalam mm. 2. Hitung persentase selisih. 3. Tolak ukuran bila melampaui +/- 3% atau rawan menggesek spatbor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: mengganti 205/55R16 (631,9 mm) ke 225/50R17 (656,8 mm) memberi selisih +24,9 mm (+3,94%) sehingga saat speedometer menunjukkan 100 km/jam, laju asli mobil sekitar 103,9 km/jam. Hitung %ΔOD jika beralih ke 225/45R17 (634,3 mm).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan langsung kompatibilitas ukuran.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3A secara kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Memasang ban jauh lebih besar sehingga kecepatan asli melampaui bacaan speedometer dan memicu tilang.</p>
  </details>
  <details>
  <summary><h3>E. Memahami kode ban truk dan kendaraan niaga (LT/PR)</h3></summary>
  <p><strong>Catatan:</strong> Membaca perbedaan penandaan ban tugas berat seperti Ply Rating (PR), Load Range (C/D/E), serta kode ban ganda (dual).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca perbedaan penandaan ban tugas berat seperti Ply Rating (PR), Load Range (C/D/E), serta kode ban ganda (dual).</p>
  <h4>Poin bahasan</h4><p>Ban truk memakai tekanan jauh lebih tinggi (65 hingga 120 psi) dan menyertakan dua angka load index: konfigurasi ban tunggal (single) dan ganda (dual). (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>LT (Light Truck); Load Range E (10 PR); contoh 11R22.5 148/145L.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perhatikan angka kedua (lebih kecil) saat ban dipasang ganda di sumbu belakang truk. 2. Pastikan jarak antar-ban ganda cukup agar tidak saling bergesekan saat mengembang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ban truk berkode 148/145L, kapasitas beban per ban sedikit lebih kecil saat dipasang ganda (145 = 2.900 kg) dibanding tunggal (148 = 3.150 kg) karena panas saling terperangkap di celah antar-ban. Mengapa ban kembar belakang harus selalu memiliki diameter yang hampir sama?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3 dan membuka tekanan/suhu Bab 4.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke pembahasan armada truk Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan ukuran ban dalam dan luar pada konfigurasi dual truk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Tekanan Angin, Suhu Operasi, dan Sistem TPMS</h2></summary>
<p><strong>Catatan:</strong> Menganalisis perubahan tekanan akibat suhu, bahaya underinflation, dan pemantauan otomatis tekanan ban.</p>
  <details>
  <summary><h3>A. Mengapa tekanan angin wajib diukur saat ban dingin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh hukum gas ideal (hukum Gay-Lussac) saat suhu ban naik selama perjalanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh hukum gas ideal (hukum Gay-Lussac) saat suhu ban naik selama perjalanan.</p>
  <h4>Poin bahasan</h4><p>Setiap kenaikan suhu udara ban sekitar 5,5 °C (10 °F) menaikkan tekanan ban sekitar 1 psi (~7 kPa). (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>P_1 / T_1 = P_2 / T_2 (tekanan absolut dan suhu Kelvin).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur tekanan pagi hari sebelum mobil melaju lebih dari 2 km. 2. Jangan pernah mengempiskan ban yang panas di rest area tol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ban bertekanan dingin 32 psi (220 kPa gauge; ~321 kPa absolut) pada 25 °C (298 K) naik ke 55 °C (328 K) saat melaju kencang; tekanan absolut naik menjadi 321 × 328/298 = 353 kPa (~37 psi gauge, naik +5 psi). Hitung kenaikan bila suhu naik ke 65 °C.</p>
  <h4>Batas Cakupan</h4><p>Fisika termodinamika dasar ban.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 4 (Tekanan &amp; Suhu).</p>
  <h4>Kesalahan umum</h4><p>Melepas angin ban panas di jalan tol karena mengira tekanan terbaca +4 psi berlebih.</p>
  </details>
  <details>
  <summary><h3>B. Bahaya kurang tekanan (underinflation) dan pecah ban</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pelenturan berlebih dinding samping yang memicu penumpukan panas ekstrem dan separasi tapak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pelenturan berlebih dinding samping yang memicu penumpukan panas ekstrem dan separasi tapak.</p>
  <h4>Poin bahasan</h4><p>Kurang tekanan angin adalah penyebab paling sering ban meledak di jalan tol karena suhu internal dapat merusak ikatan karet-baja. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Underinflation; sidewall flexing; heat build-up; tread separation.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Patuhi label tekanan stiker pilar pintu (bukan angka max psi di dinding ban). 2. Periksa tekanan minimal sebulan sekali dan sebelum perjalanan jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Berkendara kencang dengan tekanan 20% di bawah standar meningkatkan defleksi karet tiap putaran roda sehingga suhu inti melonjak tajam dan menguras umur ban secara drastis. Mengapa angka 'Max Press 44 psi' di dinding ban bukan tekanan pakai harian?</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kecelakaan pecah ban paling utama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke pola edge wear Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengisi tekanan ban sesuai angka maksimum dinding samping atau asal tebak dari bentuk luar.</p>
  </details>
  <details>
  <summary><h3>C. Dampak kelebihan tekanan (overinflation)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi penyusutan area kontak tengah, bantingan keras, dan kerentanan terhadap benjol saat menghantam lubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi penyusutan area kontak tengah, bantingan keras, dan kerentanan terhadap benjol saat menghantam lubang.</p>
  <h4>Poin bahasan</h4><p>Tekanan berlebihan memusatkan beban di bagian tengah tapak sehingga cengkeraman pengereman turun dan aus tengah dipercepat. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Center wear; reduced contact patch; harsh ride.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hanya naikkan tekanan sedikit sesuai rekomendasi pabrikan bila mobil membawa muatan penuh atau kecepatan tol tinggi. 2. Kembalikan ke standar saat muatan kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Ban belakang mobil kota yang selalu diisi 40 psi saat kosong cepat botak tepat di garis tengah sementara sisi kiri-kanannya masih tebal. Sebutkan satu bahaya tambahan ban overinflation saat menghantam lubang tajam.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi Bab 4B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali prinsip kekakuan seri Bab 18 Buku 75.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan makin keras makin irit bahan bakar tanpa batas risiko keselamatan.</p>
  </details>
  <details>
  <summary><h3>D. Udara biasa versus pengisian nitrogen (N2)</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara objektif manfaat dan batasan nitrogen murni pada ban penumpang dibanding ban pesawat/tambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara objektif manfaat dan batasan nitrogen murni pada ban penumpang dibanding ban pesawat/tambang.</p>
  <h4>Poin bahasan</h4><p>Molekul nitrogen kering memiliki laju rembesan sedikit lebih lambat dan bebas uap air, namun pengisian udara biasa tetap aman bila rutin dicek tekanan bulanannya. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Udara atmosfer sudah mengandung ~78% N2; kemurnian target N2 ~95%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Utamakan ketepatan dan konsistensi pengecekan tekanan dibanding jenis gas semata. 2. Gunakan N2 untuk ban pesawat/dump truck tambang guna mencegah oksidasi dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Keuntungan terbesar nitrogen di dunia industri berat berasal dari ketiadaan kelembapan uap air yang membuat tekanan tidak berfluktuasi liar pada panas ekstrem. Apakah aman menambahkan udara biasa ke ban mobil ber-nitrogen saat darurat di jalan?</p>
  <h4>Batas Cakupan</h4><p>Evaluasi berbasis bukti tanpa mitos pemasaran.</p>
  <h4>Keterkaitan</h4><p>Memperkuat literasi teknis pemilik kendaraan.</p>
  <h4>Kesalahan umum</h4><p>Percaya bahwa ban berisi nitrogen tidak perlu dicek tekanannya selama setahun penuh.</p>
  </details>
  <details>
  <summary><h3>E. Sistem pemantauan tekanan ban (TPMS langsung vs tak langsung)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sensor tekanan fisik di dalam pentil (direct) dari algoritma kecepatan roda ABS (indirect).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sensor tekanan fisik di dalam pentil (direct) dari algoritma kecepatan roda ABS (indirect).</p>
  <h4>Poin bahasan</h4><p>TPMS langsung menampilkan angka psi pasti tiap roda bahkan saat mobil diam, sedangkan TPMS tak langsung hanya mendeteksi perbedaan putaran roda saat berjalan. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Direct TPMS (sensor RF 315/433 MHz); Indirect TPMS (berbasis ABS).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lakukan reset/relearn TPMS setiap kali rotasi atau ganti ban. 2. Waspadai baterai sensor RF yang umumnya habis dalam 5 hingga 8 tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>TPMS tak langsung dapat terlambat memberi peringatan bila keempat ban sama-sama mengempis secara perlahan karena putaran keempatnya tetap sama cepat. Mengapa lampu peringatan TPMS wajib segera dicek saat menyala di tengah perjalanan?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 dan mengantar ke cengkeraman/aquaplaning Bab 5.</p>
  <h4>Keterkaitan</h4><p>Integrasi keselamatan aktif ban.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lampu peringatan TPMS kuning atau menutupnya dengan stiker hitam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Dinamika Cengkeraman Ban: Kering, Basah, dan Aquaplaning</h2></summary>
<p><strong>Catatan:</strong> Membahas mekanisme gesekan karet viskoelastis, model dasar slip ratio, dan bahaya mengambang di atas air.</p>
  <details>
  <summary><h3>A. Dua mekanisme gesekan karet-aspal (adhesi dan histeresis)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana karet lunak mencengkeram kekasaran makro dan mikro permukaan jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana karet lunak mencengkeram kekasaran makro dan mikro permukaan jalan.</p>
  <h4>Poin bahasan</h4><p>Adhesi dominan pada aspal kering bersih, sedangkan histeresis (deformasi karet) sangat menentukan cengkeraman di aspal basah. (Pacejka, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Kompon lunak (high grip, cepat aus) vs kompon keras (tahan lama, grip lebih rendah).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sesuaikan jenis kompon ban dengan kebutuhan iklim dan gaya berkendara. 2. Ganti ban yang sudah mengeras retak rambut karena daya adhesinya anjlok.</p>
  <h4>Contoh &amp; latihan</h4><p>Karet ban yang berumur lebih dari 6 tahun dan sering terjemur matahari kehilangan kelenturan plastisnya sehingga terasa licin di aspal basah walau kembangannya masih tebal. Sebutkan perbedaan utama adhesi dan histeresis pada permukaan jalan.</p>
  <h4>Batas Cakupan</h4><p>Fisika dasar kontak karet viskoelastis.</p>
  <h4>Keterkaitan</h4><p>Landasan untuk memahami cengkeraman Bab 5B-C.</p>
  <h4>Kesalahan umum</h4><p>Menilai daya cengkeram ban hanya dari dalamnya alur tapak tanpa memeriksa kekerasan karet.</p>
  </details>
  <details>
  <summary><h3>B. Slip ratio longitudinal dan kurva gaya pengereman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa gaya rem maksimum tercapai saat roda sedikit selip (sekitar 10% hingga 20%), bukan saat roda terkunci mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa gaya rem maksimum tercapai saat roda sedikit selip (sekitar 10% hingga 20%), bukan saat roda terkunci mati.</p>
  <h4>Poin bahasan</h4><p>Ban terkunci penuh (slip 100%) kehilangan sekitar 20% hingga 30% gaya rem sekaligus menghilangkan kemampuan kemudi sepenuhnya. (Pacejka, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>Slip ratio s = (v - omega×R) / v × 100%; puncak mu sekitar 10-20% slip.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Manfaatkan sistem ABS untuk mempertahankan slip di dekat puncak traksi. 2. Hindari mengocok pedal rem secara manual pada mobil ber-ABS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada mobil melaju 25 m/s (90 km/jam), saat roda berputar pada kecepatan keliling 21 m/s, slip ratio adalah (25 - 21)/25 = 16% (mendekati puncak pengereman optimal). Hitung slip ratio bila kecepatan keliling roda turun menjadi 10 m/s.</p>
  <h4>Batas Cakupan</h4><p>Prinsip kuantitatif utama sistem ABS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1B ke kerja pengereman.</p>
  <h4>Kesalahan umum</h4><p>Menekan-lepas pedal rem sendiri saat mobil sudah dilengkapi ABS.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena aquaplaning (hydroplaning) dan rumus kecepatan kritis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ambang kecepatan saat lapisan air tidak sempat dibuang alur ban sehingga ban mengambang penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ambang kecepatan saat lapisan air tidak sempat dibuang alur ban sehingga ban mengambang penuh.</p>
  <h4>Poin bahasan</h4><p>Saat terjadi aquaplaning, koefisien gesekan jatuh mendekati nol sehingga setir dan rem mendadak tidak merespons. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus empiris NASA/Horne: v_hydro (mph) ≈ 10,35 × akar(P_psi), setara dengan v_hydro (km/jam) ≈ 16,66 × akar(P_psi) = 6,34 × akar(P_kPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kurangi kecepatan drastis saat hujan lebat dan genangan air. 2. Pastikan kedalaman alur ban di atas 3 mm untuk musim hujan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: rumus empiris menunjukkan ban bertekanan 32 psi (220 kPa) mulai berisiko aquaplaning di genangan tebal pada kecepatan sekitar 94 km/jam (6,34 × akar(220) ≈ 94 km/jam). Hitung ambang kecepatan jika tekanan ban turun menjadi 24 psi (165 kPa).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi genangan air tebal tanpa aliran alur.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan bahaya ganda ban botak + kurang angin di musim hujan.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan cruise control atau mengerem keras saat melewati genangan air dalam di tol.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kedalaman alur tapak terhadap jarak pengereman basah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan performa pembuangan air ban baru (8 mm), setengah pakai (4 mm), dan batas hukum (1,6 mm).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan performa pembuangan air ban baru (8 mm), setengah pakai (4 mm), dan batas hukum (1,6 mm).</p>
  <h4>Poin bahasan</h4><p>Di atas genangan hujan deras, jarak pengereman ban berkedalaman 1,6 mm dapat memanjang puluhan meter dibanding ban baru 8 mm. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman baru ~7-8 mm; batas rekomendasi aman basah ~3 mm; batas legal TWI 1,6 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur alur memakai tread depth gauge di 3 posisi (dalam, tengah, luar). 2. Rencanakan ganti ban sebelum menyentuh batas legal bila sering berkendara hujan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mobil pada 80 km/jam di jalan basah membutuhkan ruang jauh lebih panjang untuk berhenti ketika alur tapaknya sudah menipis mendekati 1,6 mm. Mengapa uji batas minimum di daerah tropis sebaiknya lebih ketat dari 1,6 mm?</p>
  <h4>Batas Cakupan</h4><p>Hubungan langsung kondisi tapak dan jarak berhenti.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke TWI Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menunggu benang nilon/kawat baja terlihat baru mengganti ban.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan permukaan jalan: aspal kasar, beton, dan marka cat</h3></summary>
  <p><strong>Catatan:</strong> Menyadari penurunan drastis koefisien gesekan pada marka jalan basah, pelat besi sambungan jembatan, dan debu pasir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari penurunan drastis koefisien gesekan pada marka jalan basah, pelat besi sambungan jembatan, dan debu pasir.</p>
  <h4>Poin bahasan</h4><p>Perbedaan gesekan kiri dan kanan (split-mu) dapat menarik kemudi tajam saat pengereman darurat tanpa ESC. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>mu kering (~0,8-1,0), basah (~0,4-0,6), marka basah (~0,2-0,3).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hindari pengereman keras atau miring tajam tepat di atas garis marka basah atau pasir halus. 2. Antisipasi jarak aman berlipat saat hujan baru turun 10 menit pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Sepuluh menit pertama hujan sering menjadi saat paling licin karena air baru bercampur dengan tipisnya residu oli dan debu karet di permukaan jalan. Mengapa pengendara disarankan menjaga jarak lebih jauh pada awal gerimis?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 dan membuka diagnosis pola aus Bab 6.</p>
  <h4>Keterkaitan</h4><p>Kesadaran keselamatan lingkungan berkendara.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh jenis aspal berwarna hitam memiliki daya cengkeram identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pola Aus Tapak Ban dan Diagnosis Cepat</h2></summary>
<p><strong>Catatan:</strong> Mengenali sembilan pola keausan/kerusakan ban beserta penyebab utamanya (tekanan, kaki-kaki, atau gaya berkendara).</p>
  <details>
  <summary><h3>A. Center wear dan edge wear (masalah tekanan angin)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi simetri aus tengah akibat kelebihan angin dan aus kedua bahu akibat kurang angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi simetri aus tengah akibat kelebihan angin dan aus kedua bahu akibat kurang angin.</p>
  <h4>Poin bahasan</h4><p>Pola simetris di kedua tepi atau tepat di tengah hampir selalu menunjukkan ketidaktepatan tekanan angin, bukan kerusakan suspensi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Center wear = overinflation; Both-edge wear = underinflation.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa simetri kiri-kanan tapak. 2. Sesuaikan tekanan dingin sesuai stiker pintu dan evaluasi kembali tiap 2.000 km.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila kedua bahu ban depan sudah botak licin sementara bagian tengahnya masih menyisakan 5 mm, periksa dulu kebiasaan pengecekan tekanan angin serta potensi kelebihan beban. Sebutkan satu dampak pada hambatan gulir akibat edge wear.</p>
  <h4>Batas Cakupan</h4><p>Pola aus tekanan angin paling klasik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 4B-C.</p>
  <h4>Kesalahan umum</h4><p>Melakukan spooring berulang kali untuk mengatasi ban yang aus simetris di kedua tepi.</p>
  </details>
  <details>
  <summary><h3>B. One-side wear, feathering, dan cupping (ringkas rujuk Buku 75)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pola aus asimetris satu sisi, bergigi tajam, dan cekung mangkuk dengan pemeriksaan sasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pola aus asimetris satu sisi, bergigi tajam, dan cekung mangkuk dengan pemeriksaan sasis.</p>
  <h4>Poin bahasan</h4><p>Satu sisi aus mulus mengarah ke camber, tepi tajam satu arah mengarah ke toe, dan cekung melingkar mengarah ke damper lemah. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Rujuk detail penyetelan sudut ke Buku 75 Bab 2 &amp; Bab 11.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Usap telapak tangan melintang untuk membedakan aus halus vs berbulu tajam. 2. Bila ditemukan pola sasis, jadwalkan pemeriksaan kaki-kaki dan spooring.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanda paling jelas perlunya spooring adalah feathering wear karena kesalahan toe menyeret karet terus-menerus di sepanjang jalan lurus. Mengapa mengganti ban baru tanpa memperbaiki penyebab aus sasis merugikan pemilik?</p>
  <h4>Batas Cakupan</h4><p>Penghubung ringkas tanpa duplikasi Buku 75.</p>
  <h4>Keterkaitan</h4><p>Menjaga bebas tumpang tindih dengan Buku 75.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti 4 ban baru tanpa memeriksa print-out spooring terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Flat spotting akibat pengereman terkunci atau parkir lama</h3></summary>
  <p><strong>Catatan:</strong> Membedakan permukaan rata lokal karena roda terkunci saat rem keras dari deformasi sementara parkir berbulan-bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan permukaan rata lokal karena roda terkunci saat rem keras dari deformasi sementara parkir berbulan-bulan.</p>
  <h4>Poin bahasan</h4><p>Mobil non-ABS yang mengunci roda saat rem darurat mengikis satu titik tapak hingga rata dan menimbulkan bunyi 'duk-duk' tiap putaran. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Flat spot permanen (abrasi) vs temporer (parkir lama).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bila akibat parkir lama, jalankan pelan beberapa kilometer hingga karet hangat kembali bulat. 2. Bila akibat abrasi terkunci dalam, pertimbangkan ganti ban.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan proyek yang jarang bergerak berbulan-bulan di lantai beton dingin sering bergetar ringan di 5 km pertama lalu kembali halus. Mengapa sistem ABS modern hampir menghilangkan kasus flat spot abrasi?</p>
  <h4>Batas Cakupan</h4><p>Diagnosis kerusakan bentuk tapak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke prinsip slip ratio Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Membuang ban yang hanya mengalami flat spot sementara karena parkir 2 minggu.</p>
  </details>
  <details>
  <summary><h3>D. Kerusakan dinding samping: benjol (bulge) dan sobek</h3></summary>
  <p><strong>Catatan:</strong> Mengenali putusnya benang karkas internal akibat menghantam lubang atau trotoar tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali putusnya benang karkas internal akibat menghantam lubang atau trotoar tajam.</p>
  <h4>Poin bahasan</h4><p>Benjol di dinding samping adalah tanda kerusakan struktural karkas serius yang tidak dapat ditambal aman dan wajib segera diganti. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Sidewall bubble/impact break; pinch cut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa sisi dalam dan luar dinding ban. 2. Jika terdapat benjol sebesar koin sekalipun, segera turunkan kecepatan dan ganti ban.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat ban menghantam tepi lubang tajam pada tekanan rendah, karet dinding samping terjepit antara bibir pelek dan aspal sehingga benang nilon dalamnya putus membentuk benjol. Mengapa ban berbenjol sangat berbahaya jika terus dipakai di jalan tol?</p>
  <h4>Batas Cakupan</h4><p>Indikator keselamatan penggantian wajib.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke batas kerusakan kritis Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menusuk atau menambal benjol dinding samping ban dengan lem karet.</p>
  </details>
  <details>
  <summary><h3>E. Retak penuaan (dry rot / weather checking)</h3></summary>
  <p><strong>Catatan:</strong> Menilai retakan halus akibat paparan ozon, sinar UV, dan usia simpan karet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai retakan halus akibat paparan ozon, sinar UV, dan usia simpan karet.</p>
  <h4>Poin bahasan</h4><p>Retak rambut dangkal di dekat bead atau celah alur menandakan karet kehilangan antioksidan alaminya sehingga rentan pecah saat tertekuk panas. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Dry rot; ozon cracking; batas tinjau usia 5-6 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa tahun kode DOT dan kedalaman retak. 2. Lindungi kendaraan yang lama parkir dari terik matahari langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan yang jarang dipakai namun sering diparkir di lapangan terbuka dapat memiliki ban retak parah walau kilometer tempuh baru 15.000 km. Sebutkan satu bahan kimia pembersih ban yang dapat mempercepat retak bila dipakai berlebihan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 dan membuka perbaikan/penggantian Bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penentuan masa pakai Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat tebal kembang tanpa memeriksa keretakan dinding samping.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perbaikan Tambal Ban yang Aman vs Penggantian Wajib</h2></summary>
<p><strong>Catatan:</strong> Membedakan metode perbaikan permanen dari dalam (patch-plug) dari tambal cacing darurat, serta batas lokasi luka ban.</p>
  <details>
  <summary><h3>A. Zona aman perbaikan ban (crown area vs bahu dan dinding)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara tegas bagian ban yang boleh diperbaiki dan area yang wajib langsung dibuang/diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara tegas bagian ban yang boleh diperbaiki dan area yang wajib langsung dibuang/diganti.</p>
  <h4>Poin bahasan</h4><p>Perbaikan permanen hanya diizinkan pada area tengah tapak (crown) untuk lubang paku kecil berdiameter maksimal sekitar 6 mm. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Max puncture diameter ~6 mm (1/4 inci); area bahu/sidewall = non-repairable.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lepas ban dari pelek untuk memeriksa kerusakan inner liner. 2. Tolak perbaikan jika luka berada di bahu, dinding samping, atau berdekatan dengan tambalan lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Paku yang menusuk area bahu mengalami tekukan siklik ekstrem saat bergulir sehingga tambalan apa pun mudah lepas dan membahayakan. Mengapa pemeriksaan bagian dalam ban wajib dilakukan sebelum memutuskan menambal?</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan tambal ban industri.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 7 (Perbaikan &amp; Penggantian).</p>
  <h4>Kesalahan umum</h4><p>Menambal luka sobek panjang 2 cm di dinding samping dengan lem atau tambal panas.</p>
  </details>
  <details>
  <summary><h3>B. Tambal payung (patch-plug) versus tambal cacing (string plug)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan kombinasi patch-plug dari dalam jauh lebih aman untuk menutup kebocoran sekaligus mencegah korosi sabuk baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan kombinasi patch-plug dari dalam jauh lebih aman untuk menutup kebocoran sekaligus mencegah korosi sabuk baja.</p>
  <h4>Poin bahasan</h4><p>Tambal cacing hanya menyumbat lubang sementara dari luar tanpa menutup inner liner atau mencegah air merembes masuk mengkaratkan sabuk baja. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Combination patch-plug (internal repair); rubber cement.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan kanal lubang memakai reamer halus. 2. Ratakan dan bersihkan permukaan dalam. 3. Tarik batang plug sekaligus tempelkan patch kedap udara. 4. Gulung rata memakai roller.</p>
  <h4>Contoh &amp; latihan</h4><p>Air yang masuk melalui lubang luar yang tidak tertutup batang karet akan merambat ke sabuk baja dan memicu separasi tapak berbulan-bulan kemudian. Kapan penggunaan tambal cacing boleh dianggap wajar (hanya darurat sementara ke bengkel terdekat)?</p>
  <h4>Batas Cakupan</h4><p>Prosedur perbaikan permanen standar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas aman Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tambal cacing pinggir jalan tahan seumur hidup ban untuk perjalanan tol cepat.</p>
  </details>
  <details>
  <summary><h3>C. Dampak cairan sealant darurat terhadap sensor TPMS</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keuntungan kepraktisan kit penambal cairan dibanding risiko menyumbat sensor TPMS dan mengotori pelek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan kepraktisan kit penambal cairan dibanding risiko menyumbat sensor TPMS dan mengotori pelek.</p>
  <h4>Poin bahasan</h4><p>Beberapa cairan anti-bocor murah melapisi bagian dalam ban dengan residu lengket yang mengganggu keseimbangan roda dan merusak sensor TPMS. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Tire sealant kit; TPMS clogging.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan hanya saat tidak ada ban serep atau kondisi darurat berbahaya. 2. Segera beritahu teknisi bengkel saat ban dibuka agar bagian dalam dibersihkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengemudi mobil modern yang tidak membawa ban serep wajib membaca batas kecepatan (umumnya max 80 km/jam) setelah memakai cairan sealant darurat. Sebutkan satu dampak pada balancing bila sisa cairan sealant mengumpul di satu sisi ban.</p>
  <h4>Batas Cakupan</h4><p>Praktik darurat kendaraan modern.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke TPMS Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Memakai cairan sealant terus-menerus tanpa segera melakukan perbaikan permanen dari dalam.</p>
  </details>
  <details>
  <summary><h3>D. Penggantian sepasang atau empat ban sekaligus (terutama AWD)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya perbedaan diameter luar ban kiri-kanan atau depan-belakang pada gardan dan sistem penggerak 4 roda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya perbedaan diameter luar ban kiri-kanan atau depan-belakang pada gardan dan sistem penggerak 4 roda.</p>
  <h4>Poin bahasan</h4><p>Pada kendaraan AWD/4WD, selisih tebal tapak antara ban baru dan ban lama dapat memaksa kopling tengah bekerja terus-menerus hingga panas berlebih. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi beda keliling AWD umumnya sangat ketat (sering di bawah 2-3 mm tebal tapak).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jika satu ban rusak parah saat yang lain sudah sangat tipis, ganti minimal sepasang pada sumbu yang sama. 2. Pada mobil AWD, periksa aturan toleransi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang dua ban baru di bagian belakang memberikan stabilitas ekstra saat pengereman dan belok basah dibanding memasang ban baru hanya di depan. Mengapa hal ini berlaku bahkan pada mobil penggerak depan (FWD)?</p>
  <h4>Batas Cakupan</h4><p>Aturan keselamatan penggantian ban.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke diferensial Buku 77.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu ban baru gres berpasangan dengan satu ban hampir botak di sumbu penggerak.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur aman pemasangan ban pada pelek (mounting)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah cedera ledakan bead saat pengisian angin pemasangan serta menjaga sensor TPMS tetap utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah cedera ledakan bead saat pengisian angin pemasangan serta menjaga sensor TPMS tetap utuh.</p>
  <h4>Poin bahasan</h4><p>Pelek dan ban wajib dilumasi pelumas khusus pemasangan dan tidak melampaui tekanan aman seat-bead (umumnya 40 psi untuk penumpang) saat mengunci bibir ban. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Bead seating; lubricant pasta; tire cage (untuk truk).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Lumasi kedua sisi bead dan bahu pelek. 2. Pastikan posisi sensor TPMS berjarak aman dari kepala pengungkit. 3. Lepas inti pentil saat perlu aliran cepat dan jauhkan jari dari celah bead.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ban truk bertekanan tinggi, pengisian angin wajib dilakukan di dalam kerangka baja pengaman (tire safety cage) karena kegagalan bead dapat melontarkan pelek dengan kekuatan ledakan mematikan. Sebutkan satu alasan mengapa pelumas minyak bumi dilarang dipakai saat memasang ban.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 dan membuka perawatan/armada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Kewaspadaan K3 bengkel ban.</p>
  <h4>Kesalahan umum</h4><p>Memaksa bead ban yang tidak mau duduk dengan mengisi tekanan 70 psi pada ban penumpang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Bongkar Pasang, Torsi Mur Roda, dan Rotasi</h2></summary>
<p><strong>Catatan:</strong> Menguraikan urutan pengencangan bintang, kebersihan permukaan hub, dan jadwal perawatan roda.</p>
  <details>
  <summary><h3>A. Pengencangan mur roda pola bintang dan kunci torsi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan silang merata agar pelek dan cakram rem tidak melengkung akibat tegangan tak seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan silang merata agar pelek dan cakram rem tidak melengkung akibat tegangan tak seimbang.</p>
  <h4>Poin bahasan</h4><p>Pengencangan baut memakai impact gun berlebih dapat meregangkan ulir stud hingga putus di jalan atau membuat cakram rem bergelombang. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Star pattern (pola silang); torque wrench terkalibrasi (tipikal mobil penumpang 90-120 N·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Putar mur dengan tangan terlebih dahulu untuk mencegah ulir miring (cross-thread). 2. Kencangkan bertahap pola bintang memakai kunci torsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mur roda yang dikencangkan 200 N·m dengan impact gun tidak hanya merusak ulir tetapi menyulitkan pengemudi melepas ban serep dengan kunci standar saat pecah ban di pinggir jalan. Mengapa pemeriksaan ulang torsi (re-torque) setelah 100 km pertama penting untuk pelek baru?</p>
  <h4>Batas Cakupan</h4><p>Keterampilan dasar perawatan roda.</p>
  <h4>Keterkaitan</h4><p>Menerapkan ketelitian torsi serupa Buku 75 Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Mengoleskan gemuk tebal pada ulir mur roda padahal spesifikasi torsi berlaku untuk ulir kering.</p>
  </details>
  <details>
  <summary><h3>B. Membersihkan permukaan kontak hub-pelek dari karat</h3></summary>
  <p><strong>Catatan:</strong> Menghindari run-out lateral semu dan getaran akibat kerak karat tebal di belakang pelek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari run-out lateral semu dan getaran akibat kerak karat tebal di belakang pelek.</p>
  <h4>Poin bahasan</h4><p>Karat tak rata setebal 0,2 mm di permukaan hub dapat menghasilkan goyangan beberapa milimeter di lingkar luar ban. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Mating surface; sikat kawat halus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sikat kerak karat tipis pada hub dan sisi dalam tengah pelek. 2. Pastikan permukaan kontak rata kering tanpa residu kotoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kasus getaran setir misterius yang tidak sembuh pasca-balancing ternyata berasal dari ganjalan karat tipis atau sisa timah kotoran pada permukaan dudukan hub. Mengapa pelek aluminium yang menempel langsung pada hub baja sangat rentan korosi galvanik?</p>
  <h4>Batas Cakupan</h4><p>Detail presisi perakitan roda.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke diagnosis getaran Buku 75 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksa merapatkan pelek yang miring hanya dengan mengencangkan satu mur baut terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Pola rotasi ban untuk FWD, RWD, AWD, dan ban serep</h3></summary>
  <p><strong>Catatan:</strong> Memilih skema perpindahan ban tepat sesuai jenis penggerak dan kesimetrisan arah tapak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih skema perpindahan ban tepat sesuai jenis penggerak dan kesimetrisan arah tapak.</p>
  <h4>Poin bahasan</h4><p>Rotasi meratakan laju keausan antara roda penggerak, roda kemudi, dan roda pengikut sehingga seluruh set ban habis bersamaan. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Forward cross (FWD); Rearward cross (RWD/4WD); Front-to-rear (directional).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek apakah ban berpola searah atau ukuran depan-belakang berbeda (staggered). 2. Jalankan rotasi setiap 8.000 hingga 10.000 km.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mobil berpenggerak depan berpola simetris, dua ban depan berpindah lurus ke belakang sedangkan dua ban belakang menyilang ke depan. Bagaimana bila kendaraan memiliki ukuran ban belakang lebih lebar daripada depan (staggered)?</p>
  <h4>Batas Cakupan</h4><p>Perawatan pencegahan umur ban.</p>
  <h4>Keterkaitan</h4><p>Menyambung singkat Bab 11E Buku 75.</p>
  <h4>Kesalahan umum</h4><p>Menyilang ban berpola searah (directional) sehingga alur pembuangan airnya berbalik arah.</p>
  </details>
  <details>
  <summary><h3>D. Pentingnya ban serep (full-size vs space-saver donut)</h3></summary>
  <p><strong>Catatan:</strong> Memahami batasan kecepatan dan jarak pakai ban serep sementara serta jadwal pengecekan tekanannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batasan kecepatan dan jarak pakai ban serep sementara serta jadwal pengecekan tekanannya.</p>
  <h4>Poin bahasan</h4><p>Ban serep tipis (space-saver) umumnya dibatasi maksimal 80 km/jam dan hanya untuk jarak pendek menuju bengkel terdekat. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Space-saver (tekanan tinggi ~60 psi); full-size spare.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa tekanan ban serep minimal setiap 3 bulan. 2. Segera perbaiki dan kembalikan ban utama setelah darurat selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Tidak ada yang lebih merepotkan daripada mendapati ban serep ikut kempes total saat mobil pecah ban di malam hari. Mengapa ban serep space-saver sebaiknya tidak dipasang lama di roda penggerak depan bila memungkinkan?</p>
  <h4>Batas Cakupan</h4><p>Kesiapan darurat kendaraan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik penggantian Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Melaju 120 km/jam di jalan tol memakai ban serep sementara berukuran kecil.</p>
  </details>
  <details>
  <summary><h3>E. Penyimpanan ban musiman atau cadangan agar awet</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teknik penumpukan (dengan atau tanpa pelek) di ruang sejuk, kering, dan jauh dari ozon motor listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik penumpukan (dengan atau tanpa pelek) di ruang sejuk, kering, dan jauh dari ozon motor listrik.</p>
  <h4>Poin bahasan</h4><p>Sinar matahari langsung, panas tinggi, dan uap ozon dari kompresor atau motor listrik mempercepat kerapuhan dan retak karet. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Storage vertical (tanpa pelek) vs stacked/hung (dengan pelek).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bersihkan dan keringkan ban sebelum disimpan. 2. Bungkus kantong kedap cahaya dan putar posisi sebulan sekali bila disimpan berdiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Ban yang masih terpasang di pelek sebaiknya ditumpuk mendatar atau digantung, sedangkan ban tanpa pelek disarankan berdiri agar bead tidak tertekan miring. Sebutkan satu sumber ozon tak terduga di dekat gudang bengkel.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 dan membuka ban armada truk/bus Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mencegah penuaan prematur Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 10 ban tinggi-tinggi di halaman terbuka yang terkena hujan dan terik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ban Armada Truk, Bus, dan Kendaraan Niaga</h2></summary>
<p><strong>Catatan:</strong> Membahas manajemen biaya per kilometer (CPK), konfigurasi dual, retreading, dan keselamatan pengisian tekanan tinggi.</p>
  <details>
  <summary><h3>A. Metrik biaya per kilometer (Cost Per Kilometer / CPK)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efektivitas finansial ban armada berdasarkan harga beli, umur tempuh, dan potensi vulkanisir ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efektivitas finansial ban armada berdasarkan harga beli, umur tempuh, dan potensi vulkanisir ulang.</p>
  <h4>Poin bahasan</h4><p>Armada logistik besar tidak memilih ban dari harga beli termurah melainkan dari biaya per kilometer terendah termasuk efisiensi bahan bakar. (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>CPK = (Harga ban + biaya servis - nilai sisa karkas) / total km tempuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat odometer pemasangan dan pencabutan setiap nomor seri ban. 2. Bandingkan CPK antar-merek pada rute beban serupa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ban A seharga Rp3.000.000 menempuh 60.000 km memberi CPK = Rp50/km; Ban B seharga Rp4.200.000 menempuh 100.000 km memberi CPK = Rp42/km (16% lebih hemat). Hitung CPK Ban B bila karkasnya mampu divulkanisir ulang sekali lagi seharga Rp1.500.000 untuk tambahan 80.000 km.</p>
  <h4>Batas Cakupan</h4><p>Alat pengambilan keputusan ekonomi armada.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 9 (Armada Truk &amp; Bus).</p>
  <h4>Kesalahan umum</h4><p>Hanya memilih merek ban truk termurah tanpa mencatat umur tempuh aktual per kilometer.</p>
  </details>
  <details>
  <summary><h3>B. Teknologi vulkanisir ulang (retreading) yang aman</h3></summary>
  <p><strong>Catatan:</strong> Membedakan metode cold-cure (pre-cured) vs hot-cure serta syarat mutlak kelaikan karkas (casing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan metode cold-cure (pre-cured) vs hot-cure serta syarat mutlak kelaikan karkas (casing).</p>
  <h4>Poin bahasan</h4><p>Vulkanisir memanfaatkan kembali karkas ban truk berkualitas tinggi sehingga memangkas biaya sekaligus limbah karet dan energi produksi. (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Inspection shearography/NDT casing; pre-cured tread; drive/trailer axle.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kondisi karkas dengan teliti sebelum divulkanisir. 2. Utamakan pemakaian ban vulkanisir di sumbu penggerak (drive) atau trailer, bukan sumbu kemudi bus penumpang.</p>
  <h4>Contoh &amp; latihan</h4><p>Proses retreading truk modern memakai mesin inspeksi tak merusak untuk mendeteksi pemisahan lapisan dalam karkas sebelum tapak baru ditempelkan. Mengapa standar kualitas vulkanisir sangat bergantung pada riwayat tekanan angin ban selama pemakaian pertama?</p>
  <h4>Batas Cakupan</h4><p>Praktik berkelanjutan industri transportasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke keberlanjutan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang ban vulkanisir sembarangan pada sumbu depan kemudi bus cepat antarkota.</p>
  </details>
  <details>
  <summary><h3>C. Regrooving (pengukiran ulang alur tapak)</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan ban truk bertanda 'Regroovable' yang memiliki lapisan karet ekstra di bawah alur dari ban penumpang biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan ban truk bertanda 'Regroovable' yang memiliki lapisan karet ekstra di bawah alur dari ban penumpang biasa.</p>
  <h4>Poin bahasan</h4><p>Regrooving hanya boleh dilakukan oleh operator terlatih pada ban truk khusus bertanda regroovable untuk memperpanjang jarak tempuh sebelum karkas divulkanisir. (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda cetakan dinding 'REGROOVABLE'; batas sisa karet di atas sabuk baja.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan tertulis REGROOVABLE pada dinding samping. 2. Ukur kedalaman alur sisa agar pisau panas tidak menyentuh sabuk baja teratas.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengukir alur terlalu dalam hingga menggores sabuk baja memungkinkan air masuk mengkaratkan kawat baja dan memicu ledakan ban fatal. Mengapa ban mobil penumpang dilarang keras untuk di-regroove?</p>
  <h4>Batas Cakupan</h4><p>Batas teknis perpanjangan umur ban truk.</p>
  <h4>Keterkaitan</h4><p>Melengkapi praktik retreading Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengukir ulang ban mobil botak biasa demi menunda pembelian ban baru.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan ban kembar (dual matching) dan batu terselip</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko keausan tak rata jika dua ban kembar belakang berbeda diameter atau tekanan serta bahaya batu terjepit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan risiko keausan tak rata jika dua ban kembar belakang berbeda diameter atau tekanan serta bahaya batu terjepit.</p>
  <h4>Poin bahasan</h4><p>Perbedaan diameter lebih dari beberapa milimeter memaksa ban yang lebih besar menanggung hampir seluruh beban dan cepat panas berlebih. (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Dual spacing; valve stem extender; stone ejector.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasangkan dua ban kembar dengan selisih diameter sekecil mungkin dan tekanan serupa. 2. Periksa celah antar-ban secara rutin untuk menyingkirkan batu tajam terjepit.</p>
  <h4>Contoh &amp; latihan</h4><p>Batu tajam yang terjepit di antara dua ban belakang truk dapat menusuk dinding samping saat ban mengembang panas atau melontar ke kaca mobil di belakangnya di jalan tol. Mengapa pengemudi truk wajib mengecek juga ban sisi dalam yang sulit terlihat?</p>
  <h4>Batas Cakupan</h4><p>Inspeksi harian armada berat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kode dual Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa tekanan ban luar sambil membiarkan ban dalam kempes total tanpa diketahui.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya ledakan tekanan tinggi dan penggunaan tire cage</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan prosedur keselamatan wajib saat mengisi ulang ban truk bertekanan 90 hingga 120 psi pasca-perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan prosedur keselamatan wajib saat mengisi ulang ban truk bertekanan 90 hingga 120 psi pasca-perbaikan.</p>
  <h4>Poin bahasan</h4><p>Ban truk menyimpan energi udara bertekanan jauh lebih besar dibanding ban penumpang sehingga wajib diisi di dalam sangkar baja pengaman. (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Tire safety cage; clip-on chuck; selang panjang minimal 3 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan selalu selang pengisi dengan ujung klip (clip-on) sehingga teknisi berdiri jauh di luar garis lemparan pelek. 2. Wajib periksa zipper failure pada dinding samping ban yang pernah jalan kempes.</p>
  <h4>Contoh &amp; latihan</h4><p>Fenomena zipper failure terjadi ketika benang kawat baja dinding ban truk patah berantai akibat pernah melaju jauh kurang angin lalu meledak hebat saat dipompa kembali. Mengapa dilarang berdiri sejajar lurus di depan dinding samping saat memompa ban truk?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 dan mengantar ke ban alat berat/off-road Bab 10.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip line of fire Buku 63.</p>
  <h4>Kesalahan umum</h4><p>Mengisi angin ban truk sambil berjongkok tepat di samping ring pengunci pelek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Ban Alat Berat (OTR), Pertanian, dan Off-Road</h2></summary>
<p><strong>Catatan:</strong> Mengulas karakteristik ban raksasa pertambangan, indikator TKPH, serta traksi tanah lunak.</p>
  <details>
  <summary><h3>A. Klasifikasi ban OTR dan parameter TKPH</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan indeks Ton-Kilometer-Per-Hour (TKPH) untuk mencegah panas berlebih pada dump truck tambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan indeks Ton-Kilometer-Per-Hour (TKPH) untuk mencegah panas berlebih pada dump truck tambang.</p>
  <h4>Poin bahasan</h4><p>Setiap ban tambang raksasa memiliki batas TKPH maksimum berdasarkan kombinasi beban rata-rata dan kecepatan rata-rata harian agar karet tidak meleleh dari dalam. (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>TKPH = Q_rata (ton) × V_rata (km/jam); syarat TKPH ban ≥ TKPH lokasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung beban rata-rata kosong dan isi. 2. Hitung kecepatan rata-rata siklus angkut termasuk waktu berhenti. 3. Pastikan TKPH situs tidak melampaui rating ban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dump truck membawa beban ban rata-rata Q = 25 ton pada kecepatan rata-rata siklus V = 18 km/jam memiliki kebutuhan TKPH = 25 × 18 = 450. Hitung TKPH baru jika kecepatan rata-rata naik ke 24 km/jam akibat jalan diperhalus.</p>
  <h4>Batas Cakupan</h4><p>Parameter krusial operasi tambang terbuka.</p>
  <h4>Keterkaitan</h4><p>Pembuka Bab 10 (OTR &amp; Off-Road).</p>
  <h4>Kesalahan umum</h4><p>Menambah kecepatan haul truck tambang di cuaca panas tanpa memeriksa batas TKPH ban.</p>
  </details>
  <details>
  <summary><h3>B. Traksi dan tekanan rendah pada ban off-road serta pertanian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa penurunan tekanan angin terkendali memperluas tapak di pasir, lumpur, dan tanah sawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa penurunan tekanan angin terkendali memperluas tapak di pasir, lumpur, dan tanah sawah.</p>
  <h4>Poin bahasan</h4><p>Memperluas area kontak menekan ground pressure sehingga ban tidak mudah amblas ke dalam tanah gembur atau pasir. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Ground pressure (kPa); pemadatan tanah (soil compaction); beadlock rim.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Turunkan tekanan sementara hanya saat melaju pelan di medan lunak. 2. Segera pompa kembali ke tekanan normal sebelum masuk jalan aspal cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan off-road memakai pelek beadlock khusus agar bibir ban tidak terlepas dari pelek saat melaju pada tekanan sangat rendah di bebatuan curam. Sebutkan satu dampak pada traktor pertanian jika tekanan ban terlalu tinggi saat membajak ladang.</p>
  <h4>Batas Cakupan</h4><p>Fokus mekanika kontak tanah lunak.</p>
  <h4>Keterkaitan</h4><p>Membandingkan kebutuhan tekanan rendah medan lunak vs aspal Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Melaju kencang di jalan raya setelah lupa memompa ulang ban off-road yang habis dikempiskan.</p>
  </details>
  <details>
  <summary><h3>C. Ban padat (solid rubber) pada forklift gudang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ban pneumatik berisi udara dari ban karet padat bebas bocor untuk lantai industri rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ban pneumatik berisi udara dari ban karet padat bebas bocor untuk lantai industri rata.</p>
  <h4>Poin bahasan</h4><p>Forklift dalam ruangan memilih ban karet padat atau cushion karena kebal terhadap tusukan paku/potongan besi dan stabil saat mengangkat tinggi. (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Solid resilient tire; non-marking rubber; cushion tire.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ban non-marking putih/abu bila lantai pabrik makanan/farmasi harus bebas bekas hitam. 2. Ganti ban bila garis indikator aus samping tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena tidak memiliki rongga udara peredam, ban forklift padat menyalurkan hampir seluruh getaran lantai berlubang langsung ke tulang belakang operator dan beban rak. Sebutkan satu alasan mengapa ban padat tidak cocok untuk kecepatan jalan raya.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi ban khusus industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konstruksi ban Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai ban padat di halaman berbatu tajam berlubang besar yang cepat merobek bongkahan karet.</p>
  </details>
  <details>
  <summary><h3>D. Kode ketahanan sayat (cut resistance) dan pola tapak OTR</h3></summary>
  <p><strong>Catatan:</strong> Mengenal kode E (earthmover), L (loader), G (grader), serta kedalaman alur standar (100% vs 150% vs 250%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal kode E (earthmover), L (loader), G (grader), serta kedalaman alur standar (100% vs 150% vs 250%).</p>
  <h4>Poin bahasan</h4><p>Alat muat di area tambang batu tajam memakai kompon tahan sayat dan alur ekstra dalam (L-5) dibanding ban kecepatan angkut jarak jauh (E-3). (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>TRA codes: E-3, E-4, L-3, L-5; rantai pelindung ban (tire chain).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cocokkan kode kompon terhadap risiko utama: panas kecepatan (haul) atau sobekan batu (loading). 2. Bersihkan jalan angkut dari pecahan batu tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasang ban berpola tapak sangat tebal (L-5) pada dump truck pengangkut jarak jauh justru memperburuk penumpukan panas karena karet tebal sulit melepas kalor. Mengapa road housekeeping sangat menentukan umur ban tambang bernilai ratusan juta rupiah?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan spesifik ban alat berat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke efisiensi biaya Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alur paling tebal selalu paling cocok untuk semua jenis alat berat.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya sambaran listrik dan penanganan panas ban raksasa</h3></summary>
  <p><strong>Catatan:</strong> Memahami risiko ledakan pirolisis internal (self-ignition) bila ban OTR raksasa terkena panas ekstrem atau korsleting listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami risiko ledakan pirolisis internal (self-ignition) bila ban OTR raksasa terkena panas ekstrem atau korsleting listrik.</p>
  <h4>Poin bahasan</h4><p>Jika alat berat menyentuh kabel listrik tegangan tinggi atau mengalami rem terbakar, pengemudi diinstruksikan menjaga jarak evakuasi aman ratusan meter selama berjam-jam. (Goodyear OTR Data Book; Wong, 2024)</p>
  <h4>Definisi &amp; notasi</h4><p>Pyrolysis explosion; exclusion zone; nitrogen fill.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Terapkan zona aman darurat segera bila ban raksasa mengeluarkan asap putih/bau karet terbakar. 2. Jangan mendekati ban panas dari arah dinding samping.</p>
  <h4>Contoh &amp; latihan</h4><p>Gas mudah terbakar dapat terbentuk dari karet panas di dalam rongga ban OTR yang terisi udara biasa; itulah sebabnya pengisian nitrogen murni sangat direkomendasikan untuk alat berat tambang. Sebutkan satu langkah wajib sebelum memadamkan kebakaran ban OTR.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 dan membuka manajemen roda/ban berkelanjutan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip keselamatan risiko tinggi Buku 63.</p>
  <h4>Kesalahan umum</h4><p>Mendekati ban dump truck berasap dengan ember air untuk memeriksa suhunya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengukuran, Pengujian, dan Pemodelan Ban Ringkas</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan uji tapak, kekasaran jalan, indikator label energi ban (EU/SNI), dan pengantar kurva Pacejka.</p>
  <details>
  <summary><h3>A. Membaca label efisiensi energi ban (gulir, basah, bising)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti peringkat kelas A hingga E pada hambatan gulir, cengkeraman pengereman basah, dan angka desibel luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti peringkat kelas A hingga E pada hambatan gulir, cengkeraman pengereman basah, dan angka desibel luar.</p>
  <h4>Poin bahasan</h4><p>Label ban resmi membantu pembeli menilai secara objektif kompromi antara hemat bahan bakar, jarak rem basah, dan kebisingan jalan. (UNECE, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Rolling resistance class; wet grip class; external rolling noise (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Prioritaskan kelas wet grip tinggi untuk daerah bercurah hujan lebat. 2. Pertimbangkan hambatan gulir rendah untuk armada jarak jauh dan EV.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbedaan jarak pengereman basah antara ban kelas A dan kelas E pada 80 km/jam dapat mencapai belasan meter dalam pengujian standar. Sebutkan kompromi klasik dalam desain kompon antara hambatan gulir rendah dan cengkeraman basah.</p>
  <h4>Batas Cakupan</h4><p>Literasi pemilihan ban berbasis data standar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke efisiensi Bab 1C dan keselamatan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih ban hanya dari motif kembang yang terlihat sporty tanpa memeriksa label kinerja basah.</p>
  </details>
  <details>
  <summary><h3>B. Pengantar model empiris ban 'Magic Formula' Pacejka</h3></summary>
  <p><strong>Catatan:</strong> Memahami gagasan bahwa gaya lateral atau longitudinal ban dapat dimodelkan sebagai kurva halus berbasis data uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami gagasan bahwa gaya lateral atau longitudinal ban dapat dimodelkan sebagai kurva halus berbasis data uji.</p>
  <h4>Poin bahasan</h4><p>Model Magic Formula digunakan luas oleh insinyur sasis dan simulator mobil untuk memprediksi gaya ban terhadap sudut selip dan beban normal. (Pacejka, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>F(x) = D × sin(C × arctan(B×x - E×(B×x - arctan(B×x)))).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kenali arti fisik parameter puncak D (gaya maksimum), kekakuan B×C×D (kemiringan awal), dan bentuk kurva C/E. 2. Gunakan perangkat lunak simulasi untuk fitting data.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sudut selip kecil, kurva lateral naik hampir linier sesuai cornering stiffness, lalu melandai mencapai puncak gesekan D sebelum sedikit turun saat ban mulai tergelincir penuh. Mengapa insinyur membutuhkan data eksperimen mesin uji ban untuk mengisi parameter B, C, D, E?</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual tanpa penurunan aljabar penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 75 Bab 7A ke pemodelan ban modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus Pacejka adalah penurunan fisika murni tanpa perlu data uji ban nyata.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur kedalaman alur dan suhu permukaan ban</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan pemakaian tread depth gauge serta termometer inframerah/probe untuk memantau kesehatan ban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan pemakaian tread depth gauge serta termometer inframerah/probe untuk memantau kesehatan ban.</p>
  <h4>Poin bahasan</h4><p>Pembacaan kedalaman alur di tiga titik (dalam, tengah, luar) mendeteksi dini pola aus miring sebelum terlihat jelas oleh mata telanjang. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Tread depth gauge (mm); I-M-O temperature reading.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur di minimal tiga alur utama dan di beberapa posisi keliling ban. 2. Catat selisih paling dalam dan paling tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Selisih kedalaman alur 1,5 mm antara sisi dalam (3,0 mm) dan luar (4,5 mm) sudah cukup menjadi sinyal kuat untuk segera menjadwalkan pemeriksaan camber atau toe. Mengapa termometer jarum probe lebih akurat daripada inframerah permukaan untuk membaca suhu ban?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran perawatan prediktif ban.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke diagnosis Buku 75 Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur hanya satu alur di satu posisi keliling ban lalu menyimpulkan kondisi seluruh ban.</p>
  </details>
  <details>
  <summary><h3>D. Uji kebocoran halus, run-out pelek, dan kebisingan ban</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri penyebab kehilangan angin perlahan lewat air sabun pada pentil, bead, dan dinding pelek korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri penyebab kehilangan angin perlahan lewat air sabun pada pentil, bead, dan dinding pelek korosi.</p>
  <h4>Poin bahasan</h4><p>Pelek aluminium tua sering mengalami oksidasi tipis di dudukan bead yang membuat angin turun 3 psi per minggu tanpa adanya paku. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Soap-bubble leak test; radial/lateral run-out pelek (dial indicator).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Semprot air sabun di tapak, pentil, inti pentil, dan sekeliling bibir pelek. 2. Ukur run-out pelek jika getaran muncul pasca-balancing.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran mikro di bibir pelek dapat diatasi tuntas dengan melepas ban, mengampelas oksidasi halus, dan mengoleskan bead sealer tipis. Sebutkan satu alasan mengapa pelek dengan run-out radial besar wajib diperbaiki atau diganti.</p>
  <h4>Batas Cakupan</h4><p>Keterampilan diagnosis bengkel harian.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1F dan Buku 75 Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyemprot air sabun di bagian tapak luar sambil melupakan pangkal pentil karet.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar pengujian keausan UTQG (Treadwear, Traction, Temperature)</h3></summary>
  <p><strong>Catatan:</strong> Membaca peringkat UTQG AS sebagai pembanding relatif ketahanan aus antar-ban dari pabrikan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca peringkat UTQG AS sebagai pembanding relatif ketahanan aus antar-ban dari pabrikan yang sama.</p>
  <h4>Poin bahasan</h4><p>Nilai Treadwear 400 secara teoretis menunjukkan umur aus dua kali lipat dari ban berangka 200 dalam pengujian pabrikan yang sama, meski tidak baku lintas merek. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>UTQG: Treadwear (angka), Traction (AA/A/B/C), Temperature (A/B/C).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan nilai Traction dan Temperature sebagai indikator tambahan ketahanan panas dan rem basah. 2. Jangan membandingkan angka Treadwear mentah lintas merek berbeda tanpa bukti uji independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Ban performa tinggi sering memiliki angka Treadwear rendah (200) karena memakai kompon karet lunak demi cengkeraman maksimal, sedangkan ban touring bisa mencapai 600+. Sebutkan satu keterbatasan utama membandingkan angka Treadwear antar-merek berbeda.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 dan membuka keberlanjutan Bab 12.</p>
  <h4>Keterkaitan</h4><p>Pelengkap informasi dinding samping ban.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ban berangka Treadwear 700 otomatis lebih bagus pengereman basahnya dibanding angka 300.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Keberlanjutan, Limbah Ban, dan Inovasi Masa Depan</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan pengelolaan akhir pakai ban (rujuk Bidang 09), ban tanpa udara, serta ban pintar terhubung.</p>
  <details>
  <summary><h3>A. Dampak lingkungan dan rujukan pengelolaan limbah ban</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan umur ban lebih panjang lewat perawatan dengan pengurangan tumpukan limbah karet non-biodegradable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan umur ban lebih panjang lewat perawatan dengan pengurangan tumpukan limbah karet non-biodegradable.</p>
  <h4>Poin bahasan</h4><p>Tumpukan ban bekas yang dibakar terbuka atau dibiarkan menampung air hujan menimbulkan pencemaran asap beracun dan sarang nyamuk; pengolahan akhir dirujuk ke Bidang 09 Ilmu Lingkungan. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Crumb rubber (campuran aspal/lapangan); pirolisis terkontrol; EPR.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perpanjang umur pakai lewat tekanan tepat, rotasi, dan retreading armada. 2. Salurkan ban bekas ke fasilitas daur ulang berizin (bukan dibakar terbuka).</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanfaatan remah karet ban bekas (crumb rubber) sebagai campuran aspal jalan mampu mengurangi kebisingan jalan sekaligus menyerap limbah ban. Sebutkan satu alasan mengapa menimbun ban utuh di TPA sangat merugikan ruang lingkungan.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan menuju Bidang 09.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perawatan kendaraan ke dampak lingkungan.</p>
  <h4>Kesalahan umum</h4><p>Membakar ban bekas secara terbuka di lahan kosong.</p>
  </details>
  <details>
  <summary><h3>B. Ban tanpa udara (airless / non-pneumatic tire)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal struktur jari-jari polimer elastis yang menopang beban tanpa risiko pecah atau kempes akibat paku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal struktur jari-jari polimer elastis yang menopang beban tanpa risiko pecah atau kempes akibat paku.</p>
  <h4>Poin bahasan</h4><p>Ban airless sangat menjanjikan untuk armada otonom, kendaraan utilitas, dan forklift luar ruang meski tantangan kebisingan serta panas kecepatan tinggi masih dikembangkan. (Wong, 2024; UNECE, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>NPT = Non-Pneumatic Tire; deformable polymer spokes.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi keunggulan bebas bocor pada lokasi banyak paku/serpihan besi. 2. Bandingkan kenyamanan dan efisiensi gulir terhadap ban pneumatik tradisional.</p>
  <h4>Contoh &amp; latihan</h4><p>Kelemahan utama ban tanpa udara pada mobil penumpang jalan tol saat ini adalah getaran tambahan, hambatan gulir, serta risiko kerikil terjebak di celah jari-jari. Sebutkan satu sektor yang paling cepat mengadopsi ban tanpa udara.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan inovasi struktur roda.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perkembangan RFT Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Mengira ban tanpa udara langsung menggantikan seluruh ban penumpang konvensional tahun ini.</p>
  </details>
  <details>
  <summary><h3>C. Ban cerdas (smart tire) dan sensor tertanam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan integrasi sensor suhu, beban aktual, keausan tapak, dan kondisi jalan langsung di dalam lapisan dalam ban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan integrasi sensor suhu, beban aktual, keausan tapak, dan kondisi jalan langsung di dalam lapisan dalam ban.</p>
  <h4>Poin bahasan</h4><p>Data waktu nyata dari dalam ban memungkinkan sistem ABS/ESC menyesuaikan strategi pengereman secara otomatis saat aspal berubah dari kering ke basah. (Wong, 2024; UNECE, 2025)</p>
  <h4>Definisi &amp; notasi</h4><p>Intelligent tire; in-tire strain &amp; temperature sensor; V2V road hazard alert.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami manfaat peringatan dini kondisi aquaplaning dan aus kritis. 2. Pertimbangkan tantangan ketahanan sensor terhadap jutaan siklus guncangan dan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Armada logistik yang menggunakan sensor beban dan suhu tertanam mampu mencegah ledakan ban tol sekaligus menghitung efisiensi muatan aktual. Sebutkan satu manfaat data kondisi gesekan ban bagi pengembangan mobil otonom.</p>
  <h4>Batas Cakupan</h4><p>Jembatan ke teknologi otomotif digital.</p>
  <h4>Keterkaitan</h4><p>Perluasan dari TPMS Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor pintar menggantikan kewajiban inspeksi visual sobekan dinding ban.</p>
  </details>
  <details>
  <summary><h3>D. Tantangan material ban berkelanjutan (silika nabati &amp; karet daur ulang)</h3></summary>
  <p><strong>Catatan:</strong> Melihat arah industri menuju pengurangan minyak fosil lewat silika sekam padi dan karbon hitam hasil pirolisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat arah industri menuju pengurangan minyak fosil lewat silika sekam padi dan karbon hitam hasil pirolisis.</p>
  <h4>Poin bahasan</h4><p>Penggunaan silika terdispersi tinggi sudah terbukti menurunkan hambatan gulir sekaligus mempertahankan cengkeraman basah ban modern (green tire). (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Green tire; silica compound; recycled carbon black (rCB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kenali label efisiensi energi ban hijau. 2. Pantau kompromi ketahanan abrasi partikel mikroplastik ban (TRWP).</p>
  <h4>Contoh &amp; latihan</h4><p>Partikel halus debu keausan ban (Tire and Road Wear Particles) kini menjadi perhatian lingkungan baru seiring meningkatnya bobot kendaraan listrik. Mengapa pengurangan hambatan gulir tidak boleh mengorbankan keamanan pengereman basah?</p>
  <h4>Batas Cakupan</h4><p>Tren material masa depan ban (detail kimia di rumpun Polimer).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan efisiensi Bab 1C ke inovasi material.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ban berwarna hijau pemasaran pasti lebih tahan aus tanpa data uji.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi perawatan ban dengan jarak tempuh kendaraan listrik (EV)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa ban khusus EV dirancang lebih kuat menahan torsi instan, lebih sunyi, dan sangat rendah hambatan gulir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa ban khusus EV dirancang lebih kuat menahan torsi instan, lebih sunyi, dan sangat rendah hambatan gulir.</p>
  <h4>Poin bahasan</h4><p>Penurunan hambatan gulir sebesar beberapa persen dapat langsung menambah jarak tempuh baterai EV belasan hingga puluhan kilometer per pengisian penuh. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>EV-specific tire; low noise; high load index.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan kode load index dan rekomendasi tekanan EV terpenuhi. 2. Lakukan rotasi sedikit lebih sering bila torsi instan sering dipakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Suara deru angin dan ban terdengar jauh lebih jelas di dalam kabin EV yang tidak memiliki suara mesin bensin sehingga desain alur senyap dan busa peredam menjadi krusial. Sebutkan tiga tuntutan utama yang membedakan ban EV dari ban mobil bensin biasa.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 dan mengantar ke studi kasus Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke tantangan bobot EV Buku 75 Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Memasang ban murah berhambatan gulir tinggi pada EV sehingga jarak tempuh baterai anjlok nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perbandingan Kelas Ban: Touring, Sport, All-Terrain, dan Mud-Terrain</h2></summary>
<p><strong>Catatan:</strong> Menyandingkan trade-off cengkeraman kering/basah, umur tapak, kebisingan, dan ketahanan medan kasar antar-kategori ban.</p>
  <details>
  <summary><h3>A. Ban touring dan kenyamanan jalan raya (HT/Touring)</h3></summary>
  <p><strong>Catatan:</strong> Mengutamakan kebisingan rendah, umur tapak panjang, dan efisiensi bahan bakar untuk pemakaian aspal harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengutamakan kebisingan rendah, umur tapak panjang, dan efisiensi bahan bakar untuk pemakaian aspal harian.</p>
  <h4>Poin bahasan</h4><p>Ban touring memakai kompon lebih tahan aus serta alur rapat membulat untuk meredam getaran dan suara jalan. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>H/T = Highway Terrain; fokus kenyamanan dan umur pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ban touring bila lebih dari 90% rute berupa aspal rata. 2. Bandingkan label kebisingan eksternal (dB) antar-kandidat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sedan keluarga yang menempuh 25.000 km per tahun di jalan tol jauh lebih hemat dan nyaman menggunakan ban touring daripada ban sport lunak. Sebutkan dua keunggulan utama ban touring dibanding ban UHP.</p>
  <h4>Batas Cakupan</h4><p>Kelas ban paling umum mobil kota.</p>
  <h4>Keterkaitan</h4><p>Melengkapi panduan label energi Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Memasang ban M/T bising pada mobil yang tidak pernah turun ke jalan tanah.</p>
  </details>
  <details>
  <summary><h3>B. Ban performa tinggi (UHP / Sport)</h3></summary>
  <p><strong>Catatan:</strong> Menilai keunggulan cengkeraman kering/basah dan respons kemudi tajam dengan kompromi umur tapak lebih pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keunggulan cengkeraman kering/basah dan respons kemudi tajam dengan kompromi umur tapak lebih pendek.</p>
  <h4>Poin bahasan</h4><p>Kompon silika lunak dan dinding samping kaku memangkas jarak rem tetapi lebih cepat habis dan rentan benjol di lubang tajam. (Pacejka, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>UHP = Ultra High Performance; dinding samping kaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa peringkat Traction AA/A dan Speed Rating V/W/Y. 2. Pastikan kondisi kaki-kaki dan tekanan selalu prima agar ban mahal tidak aus miring.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengereman darurat 100 km/jam ke nol, ban UHP mampu berhenti beberapa meter lebih pendek dibanding ban ekonomis keras. Mengapa ban sport sering memiliki nilai Treadwear lebih rendah?</p>
  <h4>Batas Cakupan</h4><p>Fokus performa dinamika aspal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke Bab 5A dan Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ban sport keras dipakai harian tanpa penurunan kenyamanan.</p>
  </details>
  <details>
  <summary><h3>C. Ban All-Terrain (A/T) untuk jalur campuran</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan ketahanan terhadap kerikil tajam dan traksi tanah kering dengan kenyamanan aspal moderat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan ketahanan terhadap kerikil tajam dan traksi tanah kering dengan kenyamanan aspal moderat.</p>
  <h4>Poin bahasan</h4><p>Blok tapak sedikit lebih lebar dan dinding samping lebih tebal melindungi ban saat melintasi jalan proyek berbatu namun tetap aman di kecepatan tol. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>A/T = All-Terrain; rasio desain kira-kira 60% aspal / 40% tanah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih ban A/T untuk SUV atau pikap kabin ganda yang rutin keluar-masuk proyek. 2. Pantau keseimbangan suara dengung seiring ban menipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Ban A/T menjadi pilihan serbaguna terbaik bagi insinyur lapangan yang menempuh jalan raya lalu masuk akses kebun atau tambang ringan. Sebutkan satu kompromi efisiensi bahan bakar dibanding ban H/T.</p>
  <h4>Batas Cakupan</h4><p>Pilihan kompromi SUV dan pikap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Memakai ban A/T dengan beban melebihi rating karena mengira dinding tebal berarti bebas batas muatan.</p>
  </details>
  <details>
  <summary><h3>D. Ban Mud-Terrain (M/T) untuk lumpur berat</h3></summary>
  <p><strong>Catatan:</strong> Mengenali blok tapak besar berjarak lebar (void ratio tinggi) untuk menggaruk dan melempar lumpur tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali blok tapak besar berjarak lebar (void ratio tinggi) untuk menggaruk dan melempar lumpur tebal.</p>
  <h4>Poin bahasan</h4><p>Celah blok lebar memudahkan lumpur terlempar keluar (self-cleaning) saat roda berputar, tetapi memperpanjang jarak rem di aspal basah dan menghasilkan suara dengung keras. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>M/T = Mud-Terrain; void ratio tinggi; side-biters.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan M/T hanya untuk armada off-road/perkebunan berlumpur berat. 2. Jaga jarak pengereman ekstra jauh saat melaju di jalan aspal hujan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengemudi truk ringan perkebunan yang memakai ban M/T harus ekstra waspada saat masuk aspal licin karena area kontak karet aktual lebih sempit daripada ban aspal biasa. Mengapa blok lebar ban M/T terasa sangat berisik di kecepatan 80 km/jam?</p>
  <h4>Batas Cakupan</h4><p>Ban khusus medan ekstrem.</p>
  <h4>Keterkaitan</h4><p>Membandingkan langsung karakteristik tapak kasar ini dengan ban All-Terrain (A/T) pada Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Mengira ban M/T otomatis paling mencengkeram di jalan beton basah.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan ban sesuai profil rute dan cuaca</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan keempat kategori dalam satu panduan keputusan praktis berbasis persentase aspal, hujan, dan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan keempat kategori dalam satu panduan keputusan praktis berbasis persentase aspal, hujan, dan beban.</p>
  <h4>Poin bahasan</h4><p>Pemilihan kelas ban yang tepat memberi hasil keselamatan dan biaya per kilometer jauh lebih optimal dibanding sekadar mengikuti tren tampilan. (Gillespie, 2021; Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter keputusan: % aspal vs tanah, curah hujan, target umur, kenyamanan, dan biaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan 2 prioritas utama rute harian. 2. Saring kelas ban yang sesuai. 3. Pastikan ukuran, LI, dan SR memenuhi spesifikasi pelat pintu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mobil listrik perkotaan di iklim hujan tropis, ban H/T khusus EV berhambatan gulir rendah dan wet grip kelas A jauh lebih tepat dibanding ban A/T gagah. Pilih kelas ban terbaik untuk kendaraan teknisi tambang dengan rute 50% aspal dan 50% batu kerikil.</p>
  <h4>Batas Cakupan</h4><p>Penghubung praktis menuju studi kasus diagnosis dan pemilihan ban nyata pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh bab jenis ban.</p>
  <h4>Kesalahan umum</h4><p>Membeli ban semata karena motif dinding samping agresif tanpa mempertimbangkan keselamatan aspal basah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Diagnosis dan Pemilihan Ban Nyata</h2></summary>
<p><strong>Catatan:</strong> Melatih penerapan ukuran, indeks beban, tekanan, dan diagnosis aus pada skenario nyata.</p>
  <details>
  <summary><h3>A. Kasus 1: Memilih ukuran upgrade pelek untuk sedan harian</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kandidat ukuran ban agar %ΔOD aman di bawah 3% serta beban dan kenyamanan terjaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kandidat ukuran ban agar %ΔOD aman di bawah 3% serta beban dan kenyamanan terjaga.</p>
  <h4>Poin bahasan</h4><p>Mengganti ban 195/65R15 (634,5 mm) dengan 205/55R16 (631,9 mm) hanya selisih -0,41% sehingga speedometer sangat akurat dan handling lebih responsif. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Cek OD, Load Index, Speed Rating, Offset (ET), dan clearance.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung OD lama dan kandidat baru. 2. Pastikan LI tidak turun. 3. Periksa ruang putar roda penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila ban 195/65R15 diganti 225/55R16 (653,9 mm), selisih mencapai +3,06% dan berpotensi menggesek spatbor serta membuat tarikan awal lebih berat. Mengapa pilihan 205/55R16 lebih bijak untuk pemakaian harian?</p>
  <h4>Batas Cakupan</h4><p>Studi kasus modifikasi ban aman.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 3A-D dan Buku 75 Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Hanya memilih lebar ban maksimal tanpa memeriksa perubahan diameter luar dan offset.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Armada van pengiriman sering pecah ban belakang</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri kombinasi beban berlebih, kurang tekanan, dan suhu jalan tol sebagai akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri kombinasi beban berlebih, kurang tekanan, dan suhu jalan tol sebagai akar masalah.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan armada sering mengungkap tekanan aktual jauh di bawah standar saat beban penuh sehingga dinding samping terlipat panas hingga pecah. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Audit tekanan dingin; cek GAWR; cek suhu ban pasca-rute.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Timbang beban aktual per sumbu. 2. Ukur tekanan ban dingin seluruh armada sebelum berangkat. 3. Ganti ban dengan load index memadai bila beban meningkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu van bermuatan penuh yang kehilangan 25% tekanan angin di jalan tol panas menghadapi risiko separasi tapak sangat tinggi pada kecepatan di atas 90 km/jam. Sebutkan dua tindakan preventif manajemen armada paling hemat biaya.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus keselamatan armada niaga.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 3B, Bab 4B, dan Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti merek ban tanpa pernah menimbang beban aktual dan mengecek tekanan dingin.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Mobil penumpang baru cepat haus bahu dalam</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah memisahkan salah tekanan angin dari masalah camber atau toe pabrik/benturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah memisahkan salah tekanan angin dari masalah camber atau toe pabrik/benturan.</p>
  <h4>Poin bahasan</h4><p>Pengukuran alur tiga titik dan pengecekan riwayat tekanan dingin memandu kapan masalah diselesaikan di tukang tambal vs meja spooring. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Simetris kedua bahu → tekanan; satu sisi + feathering → spooring.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ukur tekanan dingin dan kedalaman alur 3 titik. 2. Usap telapak tangan untuk mengecek tepi tajam. 3. Lakukan spooring 4 roda bila aus asimetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus aus hanya sisi dalam kiri-kanan dengan tepi mulus, periksa apakah pegas amblas akibat muatan berat atau setelan camber negatif berlebih. Sebutkan alasan mengapa menukar ban depan ke belakang sebelum spooring hanya memperlambat deteksi masalah.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus perawatan harian.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 6A-B dan Buku 75 Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kualitas karet ban asli mobil baru sebelum memeriksa spooring.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Menentukan kelayakan tambal vs ganti pasca-tusuk paku</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan pengambilan keputusan keselamatan saat ban terkena paku dekat bahu atau setelah jalan kempes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan pengambilan keputusan keselamatan saat ban terkena paku dekat bahu atau setelah jalan kempes.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan internal ban wajib menentukan apakah struktur inner liner masih sehat atau sudah tergerus akibat dijalankan tanpa angin (run-flat damage). (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda serbuk karet halus di dalam ban = sidewall hancur (wajib ganti).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Buka ban dari pelek. 2. Periksa lokasi paku (crown vs bahu). 3. Cari serbuk karet hitam di rongga dalam. 4. Gunakan patch-plug hanya jika benar-benar aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun lubang paku hanya 3 mm tepat di tengah tapak, jika ban sempat dipaksa jalan 5 km saat kempes total, sisi dalam dinding samping telah tergerus dan tidak boleh dipakai lagi. Mengapa tanda serbuk karet di dalam ban wajib membatalkan niat menambal?</p>
  <h4>Batas Cakupan</h4><p>Keputusan keselamatan bengkel ban.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 7A-B.</p>
  <h4>Kesalahan umum</h4><p>Hanya menambal dari luar tanpa pernah melihat kerusakan tersembunyi di sisi dalam ban.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun catatan log umur dan performa ban</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pencatatan kode DOT, tanggal pasang, kilometer, rotasi, dan hasil ukur alur tiap 10.000 km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan pencatatan kode DOT, tanggal pasang, kilometer, rotasi, dan hasil ukur alur tiap 10.000 km.</p>
  <h4>Poin bahasan</h4><p>Data historis sederhana memungkinkan perhitungan biaya per kilometer nyata dan deteksi dini masalah sasis. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Log ban: DOT, tanggal, ODO pasang, posisi, tekanan, kedalaman alur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat saat pemasangan awal. 2. Perbarui angka alur dan posisi tiap rotasi. 3. Evaluasi CPK saat waktunya mengganti ban.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan log sederhana di ponsel atau buku servis, pemilik armada maupun pribadi dapat langsung membandingkan keawetan dua merek ban secara objektif. Sebutkan dua manfaat terbesar memelihara catatan rotasi ban.</p>
  <h4>Batas Cakupan</h4><p>Penutup rangkaian studi kasus.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 8C dan Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Mengganti ban tanpa mencatat odometer sehingga tak tahu berapa lama ban tersebut bertahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Standar Bengkel Ban dan Inspeksi Pra-Perjalanan</h2></summary>
<p><strong>Catatan:</strong> Menyusun prosedur inspeksi cepat harian bagi pengemudi mobil, truk, dan bus sebelum menempuh perjalanan jauh.</p>
  <details>
  <summary><h3>A. Inspeksi visual 2 menit sebelum berangkat (walk-around)</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengamatan cepat terhadap bentuk dinding ban, benda terselip, kondisi pentil, dan baut roda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengamatan cepat terhadap bentuk dinding ban, benda terselip, kondisi pentil, dan baut roda.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan sederhana sebelum memutar kunci kontak mampu mencegah pecah ban atau roda lepas di tengah jalan tol. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>4 cek cepat: tekanan/bentuk, retak/benjol, batu/paku, mur/tutup pentil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelilingi kendaraan melihat keempat ban dan serep. 2. Pastikan tidak ada oli atau bau karet terbakar. 3. Cek tekanan dingin bila terasa lebih kempes.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bus dan truk, penanda indikator mur roda (wheel nut indicator) berwarna kuning terang memudahkan pengemudi melihat langsung bila ada satu mur mulai mengendor. Mengapa tutup pentil (valve cap) kecil tetap penting bagi ketahanan inti pentil?</p>
  <h4>Batas Cakupan</h4><p>Kebiasaan keselamatan pengemudi harian.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1E dan Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Berangkat perjalanan antar-kota jauh tanpa pernah menengok kondisi ban belakang dan ban serep.</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi dan ketelitian alat ukur tekanan ban</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan isi angin sebesar 4 hingga 6 psi akibat alat ukur analog murah yang sudah melenceng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan isi angin sebesar 4 hingga 6 psi akibat alat ukur analog murah yang sudah melenceng.</p>
  <h4>Poin bahasan</h4><p>Alat ukur tekanan yang sering jatuh kehilangan akurasi sehingga perlu dicek silang berkala terhadap pengukur referensi yang akurat. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukur analog/digital; batas toleransi tipikal +/- 1 psi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jaga pengukur tekanan di kotak empuk. 2. Bandingkan secara berkala terhadap alat ukur terkalibrasi di bengkel terpercaya (rujuk prinsip Buku 48).</p>
  <h4>Contoh &amp; latihan</h4><p>Mengisi angin menggunakan pengukur SPBU yang sudah sering terbentur dapat meleset hingga 5 psi tanpa disadari. Sebutkan dampak jangka panjang jika keempat ban mobil terus diisi 5 psi di bawah standar.</p>
  <h4>Batas Cakupan</h4><p>Penerapan prinsip ketelitian pengukuran.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 48 ke bengkel ban.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai 100% angka selang isi udara umum tanpa memiliki pengukur pribadi andal.</p>
  </details>
  <details>
  <summary><h3>C. Aturan keselamatan dongkrak darurat di pinggir jalan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan langkah aman mengganti ban bocor di bahu jalan tol atau tanjakan agar terhindar dari tertabrak atau mobil jatuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan langkah aman mengganti ban bocor di bahu jalan tol atau tanjakan agar terhindar dari tertabrak atau mobil jatuh.</p>
  <h4>Poin bahasan</h4><p>Menjaga jarak aman dari lalu lintas, memasang segitiga pengaman, dan mengganjal roda berlawanan adalah langkah wajib sebelum mendongkrak. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Lampu hazard; segitiga pengaman (jarak 30-50 m); rem tangan; ganjal roda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Menepi ke permukaan datar keras jauh dari lajur cepat. 2. Kendurkan mur setengah putaran sebelum ban terangkat. 3. Jangan pernah meletakkan bagian tubuh di bawah kolong mobil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan yang sedang didongkrak memakai dongkrak gunting darurat sangat mudah terguling apabila permukaan tanah lembek atau rem parkir lupa ditarik. Mengapa mur roda dilonggarkan sedikit saat roda masih menapak aspal?</p>
  <h4>Batas Cakupan</h4><p>Keterampilan K3 darurat pengendara.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip K3 Buku 75 Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Mengganti ban di tikungan gelap tanpa segitiga pengaman dan tanpa mengganjal roda.</p>
  </details>
  <details>
  <summary><h3>D. Persiapan musim hujan dan perjalanan beban penuh</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan tekanan beban penuh dan pemeriksaan ketebalan alur sebelum liburan atau arus mudik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan tekanan beban penuh dan pemeriksaan ketebalan alur sebelum liburan atau arus mudik.</p>
  <h4>Poin bahasan</h4><p>Kenaikan beban penumpang dan bagasi menuntut sedikit kenaikan tekanan sesuai tabel pintu belakang/pilar B serta alur yang prima untuk mencegah aquaplaning. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Full-load pressure spec; cek cadangan air/ban serep.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Baca label tekanan beban penuh di pilar pintu. 2. Pastikan kedalaman alur di atas 3 mm bila rute rawan hujan deras. 3. Cek torsi mur roda.</p>
  <h4>Contoh &amp; latihan</h4><p>Perjalanan mudik jarak jauh dengan 7 penumpang dan koper atap menaikkan beban gandar belakang secara signifikan sehingga tekanan standar kosong tidak lagi memadai. Mengapa pemeriksaan ulang tekanan penting setelah bagasi sudah dikosongkan kembali?</p>
  <h4>Batas Cakupan</h4><p>Panduan keselamatan musiman praktis.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 4B dan Bab 5C-D.</p>
  <h4>Kesalahan umum</h4><p>Memakai tekanan ban penuh untuk perjalanan kosong harian setelah liburan usai.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria memilih bengkel ban yang profesional</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri bengkel ban aman: menggunakan kunci torsi, mesin balancing terkalibrasi, pelumas bead khusus, dan menolak tambal bahu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri bengkel ban aman: menggunakan kunci torsi, mesin balancing terkalibrasi, pelumas bead khusus, dan menolak tambal bahu.</p>
  <h4>Poin bahasan</h4><p>Bengkel profesional memprioritaskan keselamatan di atas kecepatan semu dan menjelaskan hasil inspeksi secara jujur. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci torsi; tire cage (truk); patch-plug internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perhatikan apakah teknisi mengencangkan akhir memakai kunci torsi. 2. Pastikan ban bekas yang ditambal dibuka dari pelek untuk dicek sisi dalamnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Bengkel yang bersedia menambal benjol dinding samping dengan lem panas demi menuruti permintaan pelanggan justru membahayakan nyawa pengemudi. Sebutkan tiga ciri utama bengkel ban yang menerapkan praktik aman.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan membuka pembahasan kumpulan salah kaprah pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Edukasi konsumen otomotif.</p>
  <h4>Kesalahan umum</h4><p>Memilih bengkel semata berdasarkan biaya tambal paling murah di pinggir jalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kumpulan Salah Kaprah Umum tentang Ban dan Roda</h2></summary>
<p><strong>Catatan:</strong> Meluruskan mitos populer di masyarakat menggunakan prinsip fisika dan standar teknis ban yang terverifikasi.</p>
  <details>
  <summary><h3>A. Mitos 'ban baru lebih baik dipasang di depan saja'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hasil pengujian stabilitas bahwa dua ban lebih baru sebaiknya dipasang di sumbu belakang untuk mencegah spin basah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hasil pengujian stabilitas bahwa dua ban lebih baru sebaiknya dipasang di sumbu belakang untuk mencegah spin basah.</p>
  <h4>Poin bahasan</h4><p>Jika ban belakang lebih cepat kehilangan cengkeraman di tikungan basah akibat alur tipis, bagian ekor mudah tergelincir liar (oversteer) yang sangat sulit dikendalikan pengemudi awam. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas belakang; pencegahan fishtailing/oversteer basah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pasang sepasang ban baru di belakang, dan pindahkan ban lama yang masih layak ke depan. 2. Pastikan tekanan keempat ban sesuai standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari risiko understeer ringan yang mudah diatasi dengan melepas gas, oversteer basah akibat ban belakang botak terjadi tiba-tiba tanpa peringatan. Mengapa saran ini berlaku untuk mobil FWD, RWD, maupun AWD?</p>
  <h4>Batas Cakupan</h4><p>Pelurusan mitos keselamatan paling umum.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali Bab 7D dan Buku 75 Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua ban baru di depan karena mengira 'yang penting setir depan mencengkeram'.</p>
  </details>
  <details>
  <summary><h3>B. Mitos 'tekanan angin cukup ikut angka maksimum dinding ban'</h3></summary>
  <p><strong>Catatan:</strong> Membedakan batas struktural maksimum cetakan pabrik ban dari rekomendasi tekanan kerja spesifik kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan batas struktural maksimum cetakan pabrik ban dari rekomendasi tekanan kerja spesifik kendaraan.</p>
  <h4>Poin bahasan</h4><p>Angka Max Press di dinding ban hanya batas puncak aman uji ban, sedangkan tekanan ideal dihitung pabrikan mobil sesuai berat sumbu dan suspensi. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Placard pressure (pilar pintu) vs Max Load Pressure (dinding ban).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan selalu stiker tekanan pintu pengemudi sebagai acuan utama. 2. Catat bahwa setiap ukuran/merek mobil memiliki angka ideal berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah ban bertulis Max 51 psi yang dipasang pada city car ringan mungkin hanya memerlukan 30 psi di depan dan 28 psi di belakang agar bantingan dan kontak tapak optimal. Sebutkan dua akibat buruk jika mobil ringan terus diisi 51 psi.</p>
  <h4>Batas Cakupan</h4><p>Pelurusan mitos tekanan angin.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4B-C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tekanan semua jenis mobil penumpang sama rata di angka 35 atau 40 psi.</p>
  </details>
  <details>
  <summary><h3>C. Mitos 'nitrogen membuat ban tidak pernah berkurang anginnya'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sifat fisika permeabilitas karet dan kemungkinan kebocoran mekanis pentil/pelek yang tetap terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat fisika permeabilitas karet dan kemungkinan kebocoran mekanis pentil/pelek yang tetap terjadi.</p>
  <h4>Poin bahasan</h4><p>Pengisian nitrogen memperlambat rembesan kecil tetapi tidak dapat menghentikan bocor paku, pentil rusak, atau oksidasi bibir pelek. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Permeabilitas karet; kebocoran mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetap cek tekanan ban minimal sebulan sekali walau memakai nitrogen. 2. Perbaiki kebocoran fisik daripada sekadar sering isi ulang nitrogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran 3 psi per minggu akibat paku kecil akan tetap terjadi sama cepatnya pada ban berisi nitrogen maupun udara biasa. Mengapa pengecekan tekanan rutin jauh lebih penting dibanding warna tutup pentil hijau?</p>
  <h4>Batas Cakupan</h4><p>Pelurusan mitos komersial bengkel.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa tekanan selama setahun hanya karena percaya stiker nitrogen.</p>
  </details>
  <details>
  <summary><h3>D. Mitos 'ban yang jarang dipakai tidak pernah rusak'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penuaan kimia karet akibat oksigen, ozon, panas, dan kurangnya pergerakan bahan aditif pelindung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penuaan kimia karet akibat oksigen, ozon, panas, dan kurangnya pergerakan bahan aditif pelindung.</p>
  <h4>Poin bahasan</h4><p>Justru ban yang diam terlalu lama tidak mengalirkan zat lilin antioksidan (antidegradant) ke permukaan karet sehingga lebih cepat getas retak. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas evaluasi usia ban 5-6 tahun; batas kritis umumnya ~10 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa kode DOT 4 digit tahun pembuatan secara rutin. 2. Waspadai mobil kolektor atau ban serep lama yang tampak tebal namun keras dan retak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah ban berusia 9 tahun dengan kembang 90% tetap berisiko pecah mendadak atau kehilangan daya rem drastis di aspal basah. Sebutkan satu indikator visual utama selain usia tahun yang menandakan ban sudah tua.</p>
  <h4>Batas Cakupan</h4><p>Pelurusan mitos umur pakai karet.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1E dan Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Membeli ban bekas tua bertahun produksi lampau hanya karena kembangnya masih tebal.</p>
  </details>
  <details>
  <summary><h3>E. Mitos 'semua ban lebar pasti lebih cepat dan aman di hujan'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan efek lebar tapak pada kecepatan munculnya aquaplaning saat melewati genangan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan efek lebar tapak pada kecepatan munculnya aquaplaning saat melewati genangan air.</p>
  <h4>Poin bahasan</h4><p>Ban ekstra lebar menuntut penyaluran volume air lebih banyak di bagian depan area kontak sehingga justru lebih mudah mengambang pada genangan dalam dibanding ban berlebar wajar. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off lebar tapak: grip kering naik vs risiko aquaplaning hujan naik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih lebar ban seimbang sesuai bobot mobil dan kondisi iklim hujan. 2. Pastikan kualitas alur pembuangan air selalu baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil ringan yang dipasangi ban super lebar ala mobil balap sering terasa berenang liar di jalan tol basah bergenangan. Sebutkan alasan mengapa mobil reli lintasan hujan atau salju justru memakai ban relatif ramping.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 dan membuka ringkasan konsep kunci pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menerapkan fisika aquaplaning Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap makin lebar ban makin kebal terhadap segala kondisi jalan licin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Konsep Kunci Ban dan Roda</h2></summary>
<p><strong>Catatan:</strong> Menyintesis seluruh rumus, ukuran, kode beban, dan panduan diagnosis ke dalam satu bab referensi padat.</p>
  <details>
  <summary><h3>A. Kamus cepat kode samping ban</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan cara baca ukuran metrik, aspect ratio, konstruksi R, diameter pelek, Load Index, Speed Rating, DOT, TWI, dan UTQG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan cara baca ukuran metrik, aspect ratio, konstruksi R, diameter pelek, Load Index, Speed Rating, DOT, TWI, dan UTQG.</p>
  <h4>Poin bahasan</h4><p>Penguasaan pembacaan dinding ban mencegah salah beli ukuran, salah kapasitas beban, maupun salah pasang arah tapak. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh: 205/55R16 91V DOT 1424.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urai satu kode ban nyata secara berurutan dari kiri ke kanan tanpa melihat catatan. 2. Cocokkan terhadap pelat pintu mobil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kode 225/60R18 100H, lebar adalah 225 mm, dinding 135 mm, pelek 18 inci, beban maks 800 kg/ban, dan kecepatan maks 210 km/jam. Uraikan informasi lengkap untuk kode 195/65R15 91H.</p>
  <h4>Batas Cakupan</h4><p>Referensi kilat pembacaan ban.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1E dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tertukar membaca angka aspek rasio sebagai milimeter atau kode tahun DOT sebagai bulan.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan rumus kunci ban dan roda</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun kembali rumus lingkaran gesekan, hambatan gulir, diameter luar OD, %ΔOD, slip ratio, kecepatan aquaplaning, dan CPK/TKPH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghimpun kembali rumus lingkaran gesekan, hambatan gulir, diameter luar OD, %ΔOD, slip ratio, kecepatan aquaplaning, dan CPK/TKPH.</p>
  <h4>Poin bahasan</h4><p>Kumpulan persamaan sederhana ini cukup untuk menganalisis hampir seluruh keputusan teknis ban penumpang, truk, dan alat berat. (Pacejka, 2012; Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran gesek; F_r = C_rr×F_z; OD; %ΔOD; s; v_hydro; CPK; TKPH.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan konsistensi satuan sebelum memasukkan angka. 2. Evaluasi dampak keselamatan sebelum memilih opsi termurah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: untuk ban 215/60R16, dinding = 215 × 0,60 = 129 mm, pelek = 16 × 25,4 = 406,4 mm, sehingga OD = 664,4 mm. Hitung %ΔOD jika dibandingkan dengan ukuran 205/55R16 (631,9 mm).</p>
  <h4>Batas Cakupan</h4><p>Lembar rumus terpadu.</p>
  <h4>Keterkaitan</h4><p>Merangkum perhitungan Bab 1, Bab 3, Bab 4, Bab 5, Bab 9, dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan campur inci dan milimeter tanpa faktor konversi 25,4.</p>
  </details>
  <details>
  <summary><h3>C. Peta diagnosis cepat keluhan ban dan roda</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel ringkas penghubung gejala (aus tengah/tepi/satu sisi/cupping/getar/bocor) ke tindakan pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan tabel ringkas penghubung gejala (aus tengah/tepi/satu sisi/cupping/getar/bocor) ke tindakan pertama.</p>
  <h4>Poin bahasan</h4><p>Urutan diagnosis hemat biaya selalu dimulai dari pemeriksaan tekanan angin dan visual sebelum pembongkaran mahal. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kelompok penyebab: Tekanan, Sasis/Alignment (Buku 75), Kerusakan Fisik Ban.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi simetri pola aus atau frekuensi getaran. 2. Terapkan tindakan pertama paling sederhana dan verifikasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila ban aus kedua bahu, koreksi tekanan; bila aus satu sisi tajam, periksa toe/camber; bila ada benjol samping, wajib ganti segera. Sebutkan tindakan pertama untuk keluhan kehilangan angin 4 psi per minggu tanpa paku.</p>
  <h4>Batas Cakupan</h4><p>Panduan diagnostik cepat bengkel.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 6, Bab 7, Bab 8, dan Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan mengganti suku cadang kaki-kaki sebelum mengecek simetri aus dan tekanan ban.</p>
  </details>
  <details>
  <summary><h3>D. Lima aturan keselamatan tak tergoyahkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip emas keselamatan ban bagi pengemudi mobil, truk, dan pekerja bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum prinsip emas keselamatan ban bagi pengemudi mobil, truk, dan pekerja bengkel.</p>
  <h4>Poin bahasan</h4><p>Lima aturan: cek tekanan dingin rutin, hormati batas LI/SR, jangan tambal bahu/dinding, pakai kunci torsi pola bintang, dan gunakan tire cage untuk ban truk. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>5 golden tire safety rules.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Jadikan kelima aturan ini sebagai daftar periksa wajib di bengkel maupun armada.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu pelanggaran aturan seperti mengisi ban truk tanpa sangkar pengaman atau menambal benjol dinding dapat berujung kecelakaan fatal seketika. Sebutkan satu alasan keselamatan mengapa ban baru sepasang dipasang di belakang.</p>
  <h4>Batas Cakupan</h4><p>Sintesis keselamatan utama.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 4, Bab 7, Bab 8, Bab 9, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melonggarkan standar keselamatan saat bengkel sedang ramai antrean.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi mandiri penguasaan Buku 76</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan analisis terpadu mulai dari memilih ukuran ban pengganti hingga mengevaluasi risiko aquaplaning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan analisis terpadu mulai dari memilih ukuran ban pengganti hingga mengevaluasi risiko aquaplaning.</p>
  <h4>Poin bahasan</h4><p>Pembaca diharapkan mampu membaca spesifikasi ban, menghindari mitos berbahaya, menghitung CPK armada, dan merencanakan perawatan rutin. (Pacejka, 2012; Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi terpadu akhir buku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung OD dan kecocokan ganti ukuran ban. 2. Evaluasi ambang aquaplaning saat tekanan turun. 3. Pilih langkah perbaikan tepat untuk paku di bahu ban.</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario: pengemudi sedan mengeluh ban belakang botak di tengah dan setir bergetar di 100 km/jam. Tentukan dua kemungkinan akar masalah paling utama dan urutan pemeriksaannya.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 menuju bab transisi drivetrain pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kelanjutan ke Buku 77.</p>
  <h4>Kesalahan umum</h4><p>Hanya berfokus pada harga ban tanpa memperhatikan keamanan hujan dan indeks beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi ke Buku 77: Transmisi dan Drivetrain</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana torsi mesin yang disalurkan kopling, transmisi, dan gardan akhirnya bermuara di ban penggerak.</p>
  <details>
  <summary><h3>A. Dari poros roda kembali ke kopling dan mesin</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alur gaya traksi F_x yang dihasilkan ban sebagai hasil perkalian torsi mesin dengan seluruh rasio gigi drivetrain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan alur gaya traksi F_x yang dihasilkan ban sebagai hasil perkalian torsi mesin dengan seluruh rasio gigi drivetrain.</p>
  <h4>Poin bahasan</h4><p>Ban tidak menciptakan torsi sendiri; torsi lahir di mesin, dilipatgandakan transmisi dan gardan, lalu diterjemahkan ban menjadi gaya dorong di aspal. (Gillespie, 2021)</p>
  <h4>Definisi &amp; notasi</h4><p>F_x = (T_mesin × i_trans × i_gardan × eta) / R_efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pahami bahwa radius efektif ban R_efektif ikut menentukan besarnya gaya dorong dan akselerasi kendaraan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: jika torsi roda adalah 1.500 N·m dan radius efektif ban R = 0,30 m, gaya dorong maju di aspal adalah 1.500 / 0,30 = 5.000 N. Hitung gaya dorong apabila ban diganti lebih besar sehingga R = 0,33 m (turun sekitar 9%!).</p>
  <h4>Batas Cakupan</h4><p>Jembatan fisika langsung ke Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 76 ke Buku 77.</p>
  <h4>Kesalahan umum</h4><p>Memasang ban berukuran terlalu besar lalu heran akselerasi mobil terasa berat.</p>
  </details>
  <details>
  <summary><h3>B. Batas traksi ban versus lonjakan torsi instan drivetrain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rasio gigi rendah ekstrem atau torsi besar motor listrik tetap dibatasi oleh mu × F_z ban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa rasio gigi rendah ekstrem atau torsi besar motor listrik tetap dibatasi oleh mu × F_z ban.</p>
  <h4>Poin bahasan</h4><p>Saat gaya dorong F_x dari gardan melampaui batas gesekan ban, roda akan berputar selip (wheel spin) dan membuang energi serta mengikis tapak. (Pacejka, 2012)</p>
  <h4>Definisi &amp; notasi</h4><p>F_x,max = mu × F_z; traction control system (TCS).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi kecocokan cengkeraman ban dengan keluaran torsi kendaraan bertenaga besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah tenaga mesin tanpa meningkatkan mutu ban dan ukuran lebar tapak yang wajar hanya akan memperpanjang selip roda di gigi satu. Mengapa diferensial pengunci (LSD) membantu membagi torsi ke dua roda saat menikung?</p>
  <h4>Batas Cakupan</h4><p>Penghubung traksi ban ke diferensial Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan topik diferensial pada Buku 77.</p>
  <h4>Kesalahan umum</h4><p>Mengira selip ban di aspal basah hanya disebabkan mesin terlalu bertenaga.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh beda ukuran ban terhadap diferensial dan AWD</h3></summary>
  <p><strong>Catatan:</strong> Mengulang keterkaitan krusial antara toleransi keliling ban kiri-kanan dengan keawetan gigi diferensial dan kopling tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulang keterkaitan krusial antara toleransi keliling ban kiri-kanan dengan keawetan gigi diferensial dan kopling tengah.</p>
  <h4>Poin bahasan</h4><p>Beda diameter ban memaksa gigi spider diferensial berputar terus-menerus di jalan lurus dan memanaskan oli gardan/transfer case. (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Delta omega = v × (1/R_1 - 1/R_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan keseragaman ukuran ban pada seluruh sumbu penggerak AWD/4WD sebelum perjalanan panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem penggerak empat roda penuh (AWD), satu ban baru berpasangan dengan tiga ban gundul dapat mempercepat aus kopling viskos atau kopling elektronik tengah. Sebutkan satu gejala awal kerusakan diferensial akibat beda ukuran roda.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Bab 7D ke transmisi dan gardan Buku 77.</p>
  <h4>Keterkaitan</h4><p>Penguat keterkaitan antar-buku.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ukuran ban serep berbeda untuk ratusan kilometer pada mobil AWD.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi getaran roda vs getaran poros kopel (driveshaft)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta pembeda cepat antara getaran akibat ban/pelek tidak seimbang dan getaran poros gardan atau CV joint.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan peta pembeda cepat antara getaran akibat ban/pelek tidak seimbang dan getaran poros gardan atau CV joint.</p>
  <h4>Poin bahasan</h4><p>Getaran dari roda muncul pada frekuensi putaran roda (1×), sedangkan getaran poros kopel berputar 3 hingga 4 kali lebih cepat (rasio final drive!). (Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi kopel = rasio gardan × frekuensi roda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Perhatikan apakah getaran muncul saat melaju bebas (netral) atau hanya saat menginjak gas penuh (beban torsi). 2. Cek balancing roda dulu sebelum membongkar kopel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mobil bergetar halus saat menginjak gas tetapi langsung hilang saat pedal dilepas, curigai inner CV joint atau universal joint kopel, bukan balancing ban. Mengapa pengukuran frekuensi getaran membantu mempercepat diagnosis?</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan topik NVH drivetrain Buku 77.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis getaran Buku 75 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengganti ban berulang kali untuk keluhan getaran akibat inner CV joint aus.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan transisi penuh menuju Buku 77</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis kesiapan pembaca melangkah dari titik kontak aspal (ban/roda) menuju rangkaian pemindah tenaga (kopling hingga gardan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyintesis kesiapan pembaca melangkah dari titik kontak aspal (ban/roda) menuju rangkaian pemindah tenaga (kopling hingga gardan).</p>
  <h4>Poin bahasan</h4><p>Dengan tuntasnya Buku 75 (kemudi &amp; suspensi) dan Buku 76 (ban &amp; roda), pembaca kini siap memahami perjalanan torsi dari kopling, transmisi, driveshaft, hingga diferensial pada Buku 77. (Gillespie, 2021; Halderman, 2020)</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkaian: Buku 75 → Buku 76 → Buku 77.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gunakan pemahaman radius efektif dan traksi ban Buku 76 saat menghitung kecepatan dan rasio gigi di Buku 77.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesatuan sistem penggerak, roda, dan suspensi menentukan karakter akhir setiap kendaraan di jalan raya maupun medan berat. Sebutkan tiga komponen utama penyalur torsi yang akan dikupas pada Buku 77.</p>
  <h4>Batas Cakupan</h4><p>Penutup keseluruhan Buku 76.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari rasio transmisi secara terpisah tanpa memperhitungkan diameter ban.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Pacejka, H. B. (2012). Tire and Vehicle Dynamics (3rd ed.). Butterworth-Heinemann/Elsevier. ISBN 978-0-08-097016-5.</li>
<li>Gillespie, T. D. (2021). Fundamentals of Vehicle Dynamics (Revised Edition). SAE International. ISBN 978-1-4686-0176-3.</li>
<li>Halderman, J. D. (2020). Automotive Technology: Principles, Diagnosis, and Service (6th ed.). Pearson. ISBN 978-0-13-525727-2.</li>
<li>Reimpell, J., Stoll, H., &amp; Betzler, J. W. (2001). The Automotive Chassis: Engineering Principles (2nd ed.). Butterworth-Heinemann. ISBN 0-7506-5054-0.</li>
<li>UNECE (2025). UN Regulation No. 117: Uniform provisions concerning the approval of tyres with regard to rolling sound emissions and/or to adhesion on wet surfaces and/or to rolling resistance (Revision 5). https://unece.org/sites/default/files/2025-09/R117r5e.pdf</li>
<li>Goodyear Tire &amp; Rubber Company. Off-The-Road (OTR) Engineering Data Book: TKPH/TMPH Rating Guidelines (SAE J1098). https://otrtires.com/wp-content/uploads/19-Goodyear-OTR-Databook-Orientation.pdf</li>
<li>Wong, J. Y. (2024). Terramechanics and Off-Road Vehicle Engineering: Terrain Behaviour and Off-Road Mobility (3rd ed.). Butterworth-Heinemann. ISBN 978-0-443-15614-4.</li>
</ul>