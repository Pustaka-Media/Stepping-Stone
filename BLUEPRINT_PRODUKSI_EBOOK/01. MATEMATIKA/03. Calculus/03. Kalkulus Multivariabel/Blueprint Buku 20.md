<h1>Koordinat Polar, Silinder, dan Bola dalam Integrasi</h1>

<p><strong>Catatan:</strong> Batas: penerapan koordinat kutub, silinder, dan bola pada integral lipat; teknik integral lipat umum menjadi milik Buku 19 dan kegeometrian statis murni menjadi milik cabang Geometri.</p>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menyusun koordinat khusus untuk integrasi: konversi kutub beserta grafik dan luas daerahnya, integral lipat kutub dengan Jacobian r, konik dalam bentuk fokus-garis arah, pengantar dan integral silinder serta bola, volume bangun simetris, penentuan batas efisien, peta pemilihan koordinat, faktor Jacobian tiap sistem, aplikasi luas dan volume radial, kesalahan umum konversi, latihan terpadu kutub serta silinder dan bola, estimasi dan verifikasi hasil, latihan lintas topik, dan studi kasus pemilihan sistem koordinat.</p>

<details>
<summary><h2>Bab 1: Koordinat Kutub: Konversi dan Persamaan Dasar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa grafik kurva kutub dan tanpa luas daerah; keduanya dibahas pada Bab 2.</p>

<p><strong>Catatan:</strong> Bab ini membangun hubungan x, y, r, dan θ serta konversi persamaan dasar antara kedua sistem.</p>

  <details>
  <summary><h3>A. Hubungan x, y, r, dan θ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hubungan kedua sistem koordinat, lalu menggunakannya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus x = r cos θ dan y = r sin θ</li>
    <li>Rumus balik r² = x² + y² dan tan θ = y/x</li>
    <li>Contoh titik (1, 1) menjadi (√2, π/4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat kutub menyatakan titik dengan jarak r dari kutub dan sudut θ dari sumbu kutub. Hubungannya dengan koordinat kartesius ditulis lewat sinus dan kosinus sudut itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jaraknya dari titik asal, lalu tentukan sudutnya, kemudian tuliskan pasangannya, misalnya titik (1, 1) menjadi (√2, π/4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (1, 1) memiliki r = √2 dan θ = π/4 sehingga pasangan kutubnya (√2, π/4). Latihan: ubah titik (0, 2) ke koordinat kutub. Kunci: r = √(0² + 2²) = 2 dan θ = π/2, sehingga pasangan kutubnya (2, π/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan wakil sudut yang tak berhingga banyaknya; satu wakil utama dipakai pada setiap contoh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai trigonometri Buku 02 Bab 6 dan jarak titik Buku 01 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar sinus dan kosinus pada kedua rumus, sehingga sudutnya bercermin terhadap garis y = x.</p>

  </details>

  <details>
  <summary><h3>B. Jari-jari negatif dan sudut setara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan jari-jari negatif dan sudut setara, lalu menyebutkan titik yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik (r, θ) sama dengan (−r, θ + π)</li>
    <li>Sudut setara karena selisih 2π</li>
    <li>Contoh (2, π/3) sama dengan (−2, 4π/3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari negatif tidak menyatakan jarak negatif, melainkan arah yang berlawanan. Karena itu pasangan (r, θ) dan (−r, θ + π) menunjuk titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda jari-jarinya, lalu tambahkan atau kurangkan π pada sudutnya, kemudian tuliskan pasangan setaranya, misalnya (2, π/3) dan (−2, 4π/3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan (2, π/3) dan (−2, 4π/3) menunjuk titik yang sama, yaitu (1, √3). Latihan: tuliskan pasangan setara untuk (−3, π/6). Kunci: tambah π untuk membalik tanda r memberi (3, 7π/6), atau kurangi 2π untuk sudut negatif memberi (−3, −11π/6).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembatasan daerah asal r; jari-jari negatif tetap diizinkan pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sudut setara Buku 02 Bab 6 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang tanda negatif pada jari-jari tanpa menggeser sudutnya, sehingga titiknya berpindah.</p>

  </details>

  <details>
  <summary><h3>C. Konversi persamaan: lingkaran dan garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan lingkaran dan garis ke bentuk kutub, lalu mengenali bentuknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lingkaran berpusat di kutub: r = a</li>
    <li>Garis melalui kutub: θ = α</li>
    <li>Contoh x² + y² = 4 dan y = x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan lingkaran berpusat di kutub berubah menjadi jari-jari tetap, sedangkan garis melalui kutub berubah menjadi sudut tetap. Kedua bentuk itu paling sederhana dalam koordinat kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti x dan y dengan bentuk kutubnya, lalu sederhanakan memakai r² = x² + y², kemudian kenali bentuknya, misalnya x² + y² = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + y² = 4 menjadi r = 2, sedangkan y = x menjadi θ = π/4 (untuk r ∈ ℝ, atau gabungan sinar θ = π/4 dan θ = 5π/4 bila r ≥ 0). Latihan: ubah x² + y² = 9 dan y = −x ke bentuk kutub. Kunci: x² + y² = 9 menjadi r = 3, sedangkan y = −x menjadi θ = 3π/4 (untuk r ∈ ℝ, atau gabungan sinar θ = 3π/4 dan θ = 7π/4 bila r ≥ 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lingkaran yang pusatnya bukan di kutub; bentuk itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai persamaan lingkaran Buku 01 Bab 10 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti r² dengan 4 lalu menulis r = 4, padahal akarnya 2.</p>

  </details>

  <details>
  <summary><h3>D. Lingkaran yang berpusat di luar kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan lingkaran berpusat di luar kutub, lalu memeriksa bentuknya di kedua titik sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk r = 2a cos θ dan r = 2a sin θ</li>
    <li>Pemeriksaan di θ = 0 dan θ = π/2</li>
    <li>Contoh (x − 1)² + y² = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran yang berpusat pada sumbu x berjarak a dari kutub memiliki persamaan r = 2a cos θ. Lingkaran yang berpusat pada sumbu y memiliki bentuk sinus yang serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jabarkan persamaan lingkarannya, lalu ganti dengan bentuk kutub, kemudian sederhanakan menjadi bentuk r = 2a cos θ, misalnya (x − 1)² + y² = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (x − 1)² + y² = 1 menjadi r = 2 cos θ dan bernilai 2 di θ = 0 serta 0 di θ = π/2. Latihan: ubah x² + (y − 2)² = 4 ke bentuk kutub. Kunci: r² − 4r sin θ = 0 memberi r = 4 sin θ (dengan θ ∈ [0, π]).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lingkaran yang pusatnya tidak berada pada sumbu koordinat; bentuknya memuat suku sinus dan kosinus sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan bentuk kuadrat lengkap Buku 01 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan r = a cos θ tanpa faktor 2, sehingga lingkarannya mengecil separuh.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan konversi dua arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa konversi dua arah, lalu memastikan titiknya kembali ke pasangan semula.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi kutub ke kartesius lalu kembali</li>
    <li>Pemeriksaan pada titik dengan sudut istimewa</li>
    <li>Contoh (3, π/2) menjadi (0, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi diperiksa dengan mengubah titik ke sistem lain lalu mengembalikannya. Bila hasilnya tidak kembali ke pasangan semula, salah satu rumusnya tertukar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah ke sistem lain, lalu ubah kembali, kemudian bandingkan hasilnya, misalnya (3, π/2) menjadi (0, 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan (3, π/2) berubah menjadi (0, 3) dan kembali menjadi (3, π/2) setelah dikonversi ulang. Latihan: periksa bolak-balik titik (2√3, 2). Kunci: r = √(12 + 4) = 4, tan θ = 2/(2√3) = 1/√3 di kuadran I memberi θ = π/6; balik: x = 4 cos(π/6) = 2√3, y = 4 sin(π/6) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketelitian pembulatan sudut; pemeriksaan memakai sudut istimewa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan sudut istimewa Buku 02 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa konversi hanya satu arah, sehingga rumus balik yang salah tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: titik di kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani titik di kutub, lalu menjelaskan mengapa sudutnya tidak tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dengan r = 0</li>
    <li>Sudut yang bebas pada titik itu</li>
    <li>Contoh (0, 0) dan sudut π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik di kutub memiliki jari-jari nol sehingga sudutnya tidak menentukan letak. Semua pasangan (0, θ) menunjuk titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa jari-jarinya, lalu simpulkan sudutnya bebas, kemudian tuliskan wakil yang dipakai, misalnya (0, 0) dengan sudut π/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan (0, 0) dan (0, π/3) menunjuk titik yang sama karena jari-jarinya nol. Latihan: periksa apakah r = 2 cos θ melewati kutub. Kunci: ya, saat θ = π/2 diperoleh r = 2 cos(π/2) = 0, sehingga kurva melewati titik asal (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik yang berimpit dengan kutub setelah pergeseran; bentuk itu jarang muncul pada kurva kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta menutup rangkaian konversi dasar. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titiknya berbeda karena sudutnya berbeda, padahal jari-jarinya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Grafik Kurva Kutub, Luas Daerah, dan Integrasi Dasar</h2></summary>

<p><strong>Batas bab:</strong> Tanpa integral lipat kutub; bentuk itu dibahas pada Bab 3.</p>

<p><strong>Catatan:</strong> Bab ini melukis kurva kutub termasuk pada r negatif, menghitung luas daerah sektor, dan menjalankan integrasi dasar.</p>

  <details>
  <summary><h3>A. Melukis kurva kutub dari tabel sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melukis kurva kutub dari tabel sudut, lalu menjelaskan pengaruh r negatif pada gambarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel sudut dan jari-jari</li>
    <li>Titik dengan r negatif digambar berlawanan arah</li>
    <li>Contoh r = 1 + cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva kutub dilukis dengan menghitung jari-jarinya pada beberapa sudut, lalu menempatkan titiknya pada arah sudut itu. Titik dengan jari-jari negatif ditempatkan pada arah yang berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun tabel sudut dan jari-jarinya, lalu tempatkan titiknya, kemudian hubungkan dengan halus, misalnya r = 1 + cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva r = 1 + cos θ bernilai 2 di θ = 0, 1 di θ = π/2, dan 0 di θ = π sehingga membentuk kardioid. Latihan: tentukan nilai r pada θ = 0, π/2, 2π/3, dan π untuk r = 1 + 2 cos θ, lalu jelaskan letak titik saat θ = π. Kunci: berturut-turut bernilai 3, 1, 0, dan −1; titik (−1, π) digambar sejauh 1 satuan berlawanan arah sinar θ = π sehingga jatuh di titik Kartesius (1, 0) pada sumbu x positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggambaran dengan perangkat lunak; lukisan dibuat dari tabel sudut istimewa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan grafik trigonometri Buku 02 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang titik berjari-jari negatif, sehingga sebagian lengkungnya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Luas sektor dan asal rumus setengah r²</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus luas sektor, lalu menjelaskannya lewat potongan juring kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Juring kecil berluas ½ r² Δθ</li>
    <li>Penjumlahan juring menjadi integral</li>
    <li>Contoh luas sektor r = 2 pada 0 ≤ θ ≤ π/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas juring kecil sama dengan setengah jari-jari kuadrat dikali lebar sudutnya. Penjumlahan seluruh juring menghasilkan integral setengah r² terhadap sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama potong daerahnya menjadi juring kecil, lalu jumlahkan luasnya, kemudian ambil limitnya menjadi integral, misalnya r = 2 pada 0 ≤ θ ≤ π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas sektor r = 2 pada 0 ≤ θ ≤ π/2 sama dengan ½·4·(π/2) = π, yaitu seperempat lingkaran berjari-jari 2. Latihan: hitung luas sektor r = 3 pada 0 ≤ θ ≤ π. Kunci: L = ½·3²·π = 9π/2 ≈ 14,137.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas luas daerah yang dibatasi dua kurva kutub; bentuk itu dibahas pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai luas juring Buku 01 Bab 10 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus r² Δθ tanpa faktor setengah, sehingga luasnya dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>C. Luas daerah yang dibatasi satu kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas daerah satu kurva kutub, lalu menentukan batas sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas sudut dari satu putaran kurva</li>
    <li>Pemeriksaan dengan luas bangun pembanding</li>
    <li>Contoh kardioid r = 1 + cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas daerah satu kurva kutub dihitung dengan mengintegralkan setengah r² sepanjang selang sudut yang menyapu seluruh daerahnya. Batas sudutnya ditentukan dari satu putaran penuh atau dari simetri kurvanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan selang sudutnya, lalu integralkan setengah r², kemudian periksa hasilnya dengan taksiran, misalnya kardioid r = 1 + cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kardioid r = 1 + cos θ memiliki luas 3π/2 ≈ 4,71 satuan luas. Latihan: hitung luas r = 1 + sin θ pada 0 ≤ θ ≤ 2π. Kunci: L = ½∫₀²π (1 + 2 sin θ + sin² θ) dθ = ½(2π + 0 + π) = 3π/2 ≈ 4,71.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang menyapu daerahnya dua kali; batas sudutnya disesuaikan lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan identitas sudut Buku 02 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan sepanjang 2π pada kurva yang sudah menutup pada π, sehingga luasnya dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>D. Luas daerah antara dua kurva kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas antara dua kurva kutub, lalu menentukan titik potong sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih kuadrat kedua jari-jari</li>
    <li>Titik potong dalam bentuk sudut</li>
    <li>Contoh r = 1 dan r = 2 cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas antara dua kurva kutub sama dengan integral setengah selisih kuadrat kedua jari-jarinya. Batas sudutnya ditentukan oleh titik potong kedua kurva.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik potongnya untuk menentukan batas sudut α dan β, lalu susun rumus L = ½ ∫_α^β ([r_luar(θ)]² − [r_dalam(θ)]²) dθ, kemudian integralkan pada selang itu, misalnya r = 1 dan r = 2 cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di dalam r = 2 cos θ dan di luar r = 1 pada −π/3 ≤ θ ≤ π/3 memiliki luas ∫₀^{π/3} (4 cos² θ − 1) dθ = π/3 + √3/2 ≈ 1,913. Latihan: tentukan titik potong r = 2 dan r = 4 cos θ. Kunci: 4 cos θ = 2 memberi cos θ = 1/2, sehingga θ = ±π/3 dan titik potongnya (2, π/3) serta (2, −π/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang batasnya berganti kurva di tengah selang; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan titik potong Buku 01 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan jari-jarinya lebih dahulu lalu menguadratkan, sehingga luasnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>E. Integrasi dasar fungsi sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegralkan fungsi sudut yang muncul pada kurva kutub, lalu memakai identitas sudut ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral cos² θ dan sin² θ</li>
    <li>Identitas sudut ganda sebagai penolong</li>
    <li>Contoh luas r = cos 2θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran kutub umumnya memuat kuadrat sinus atau kosinus. Identitas sudut ganda mengubahnya menjadi bentuk yang mudah diintegralkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jabarkan kuadratnya, lalu pakai identitas setengah sudut, kemudian integralkan, misalnya luas kurva r = cos 2θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva r = cos 2θ berdaun empat memiliki luas total ½∫₀²π cos²(2θ) dθ = π/2. Latihan: hitung luas satu daun kurva r = cos 2θ. Kunci: satu daun pada −π/4 ≤ θ ≤ π/4 berluas ½∫_{−π/4}^{π/4} cos²(2θ) dθ = π/8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral yang memerlukan substitusi sudut; bentuknya jarang muncul pada kurva kutub dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai identitas sudut ganda Buku 02 Bab 6 dan Subbab C. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan cos² θ sebagai cos³ θ/3, sehingga hasilnya menyimpang jauh.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kurva yang menyapu daerah dua kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kurva yang menyapu daerahnya dua kali, lalu menyesuaikan batas sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva dengan periode lebih pendek dari 2π</li>
    <li>Batas sudut yang diperkecil</li>
    <li>Contoh r = cos θ pada 0 ≤ θ ≤ π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian kurva kutub sudah menutup daerahnya sebelum sudut mencapai 2π. Mengintegralkan sampai 2π menghitung daerah yang sama dua kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kapan kurvanya menutup, lalu perkecil batas sudutnya, kemudian hitung luasnya, misalnya r = cos θ pada 0 ≤ θ ≤ π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran r = cos θ berluas π/4 dan hanya perlu diintegralkan pada 0 ≤ θ ≤ π. Latihan: tentukan selang sudut penuh tanpa pengulangan untuk kurva r = sin 2θ (berdaun empat). Kunci: selang 0 ≤ θ ≤ 2π menyapu keempat daunnya tepat sekali, sedangkan satu daun pertama disapu pada 0 ≤ θ ≤ π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang menyapu tiga kali; bentuknya tidak muncul pada contoh buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian luas daerah kutub. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan sampai 2π pada lingkaran r = cos θ, sehingga luasnya menjadi dua kali lipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Integral Lipat Kutub dan Faktor Jacobian pada Domain Kutub</h2></summary>

<p><strong>Batas bab:</strong> Integrasi di sini wilayah kutub dua peubah, bukan permukaan melengkung; permukaan melengkung dengan luas ‖r_u × r_v‖ menjadi milik Buku 21.</p>

<p><strong>Catatan:</strong> Bab ini menjalankan integral lipat dalam koordinat kutub: faktor r pada unsur luas, konversi integrand ke pasangan (r, θ), penetapan batas r dan sudut, serta evaluasi pada domain yang jelas. Batas: integrasi di sini wilayah kutub dua peubah, bukan permukaan melengkung.</p>

  <details>
  <summary><h3>A. Unsur luas r dr dθ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan asal unsur luas r dr dθ, lalu memakainya pada integral sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi juring kecil Δr dan r Δθ</li>
    <li>Faktor r sebagai pengubah luas</li>
    <li>Contoh luas cakram berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat kutub, sel kecil memiliki sisi sepanjang Δr dan r Δθ, sehingga luasnya r Δr Δθ. Faktor r muncul karena panjang busur sebanding dengan jari-jarinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti unsur luasnya dengan r dr dθ, lalu susun batasnya, kemudian integralkan, misalnya luas cakram berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas cakram berjari-jari 2 dihitung dengan ∫₀²π∫₀² r dr dθ = 4π. Latihan: hitung luas cakram berjari-jari 3 dengan cara yang sama. Kunci: ∫₀²π∫₀³ r dr dθ = 2π·(9/2) = 9π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan faktor r lewat determinan Jacobian; penurunannya ada pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 2 dan unsur luas Buku 19 Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor r, sehingga luas cakramnya terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Mengubah integran ke pasangan r dan θ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah integran ke pasangan r dan θ, lalu menyederhanakannya dengan identitas Pythagoras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian x dan y dengan bentuk kutub</li>
    <li>Penyederhanaan x² + y² menjadi r²</li>
    <li>Contoh x² + y² pada cakram satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran diubah dengan mengganti x dan y menurut bentuk kutubnya. Suku x² + y² langsung menjadi r² sehingga bentuknya jauh lebih sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti x dan y, lalu sederhanakan memakai x² + y² = r², kemudian kalikan dengan unsur luasnya, misalnya x² + y² pada cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x² + y² pada cakram satuan menjadi r² dengan unsur luas r dr dθ dan bernilai ∫₀²π∫₀¹ r³ dr dθ = π/2. Latihan: hitung integran x² + y² pada cakram berjari-jari 2. Kunci: ∫₀²π∫₀² r³ dr dθ = 2π·[r⁴/4]₀² = 8π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang memuat suku campuran rumit; bentuknya tetap dihitung apa adanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab A Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti x² + y² dengan r, padahal nilainya r².</p>

  </details>

  <details>
  <summary><h3>C. Menetapkan batas r dan sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas r dan sudut, lalu membacanya dari gambar domain kutub.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas r dari kutub ke tepi domain</li>
    <li>Batas sudut dari arah sapuan</li>
    <li>Contoh daerah di dalam r = 2 cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas r dibaca sepanjang satu sinar dari kutub ke tepi domain, sedangkan batas sudut dibaca dari arah sapuan sinarnya. Pada domain yang memuat kutub, batas bawah r adalah nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar domainnya, lalu baca batas r pada satu sinar, kemudian tentukan selang sudutnya, misalnya daerah di dalam r = 2 cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di dalam r = 2 cos θ memakai batas r dari 0 sampai 2 cos θ dengan θ dari −π/2 sampai π/2. Latihan: tentukan batas untuk daerah di dalam r = 1 + sin θ. Kunci: karena 1 + sin θ ≥ 0 untuk semua θ, batasnya 0 ≤ r ≤ 1 + sin θ dan 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas domain yang terbelah dua sinar; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan luas daerah Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.5; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan batas r yang memuat sudut sebagai batas luar, sehingga urutannya tertukar.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi integral pada domain lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral pada domain lingkaran, lalu memakai substitusi u = r².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain cakram dan cincin</li>
    <li>Substitusi u = r² pada integran radial</li>
    <li>Contoh e^(−r²) pada cakram satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain lingkaran, batas r berupa konstanta sehingga integral terpisah rapi. Integran radial yang memuat r² sering diselesaikan dengan substitusi u = r².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batasnya, lalu pilih substitusi radialnya, kemudian integralkan terhadap sudutnya, misalnya e^(−r²) pada cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral e^(−r²) pada cakram satuan bernilai ∫₀²π∫₀¹ e^(−r²) r dr dθ = π(1 − e⁻¹) ≈ 1,986. Latihan: hitung integral ∫∫_D r dA pada cincin 1 ≤ r ≤ 2. Kunci: ∫₀²π∫₁² r·r dr dθ = 2π·[(2³ − 1³)/3] = 14π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integral radial yang tidak memiliki antiturunan dasar; kasus itu memakai hampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan substitusi Buku 11 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas r yang bergantung sudut pada domain yang sebenarnya berupa cakram penuh.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan luas domain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral kutub dengan luas domainnya, lalu menaksir kelayakan nilainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan hasil dengan luas domain</li>
    <li>Perbandingan dengan nilai integran terbesar</li>
    <li>Contoh r² pada cakram satuan bernilai π/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral kutub diperiksa dengan mengalikan luas domainnya dengan nilai integran terkecil dan terbesarnya. Hasil di luar selang itu pasti salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas domain L(D), lalu tentukan nilai integran terkecil m dan terbesar M pada D, kemudian apit hasilnya dengan m · L(D) ≤ ∬_D f(r, θ) r dr dθ ≤ M · L(D), misalnya r² pada cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil π/2 untuk r² pada cakram satuan terletak antara 0 dan π, sehingga masuk akal. Latihan: periksa apakah hasil 60 masuk akal untuk integran r² pada cakram berjari-jari 2 (luas 4π). Kunci: karena 0 ≤ r² ≤ 4, nilainya wajib berada di selang apit [0·4π, 4·4π] = [0, 16π] ≈ [0, 50,27], sehingga 60 pasti salah karena melampaui batas atas 16π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; pemeriksaan bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan taksiran Buku 19 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil yang melebihi luas domain dikali integran terbesarnya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: domain yang memuat kutub di tepi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani domain yang memuat kutub di tepinya, lalu menjelaskan batas sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kutub sebagai titik pada tepi domain</li>
    <li>Batas sudut yang tidak penuh</li>
    <li>Contoh setengah cakram y ≥ 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain yang memuat kutub di tepinya tetap memakai batas r dari nol, tetapi selang sudutnya tidak penuh. Selang itu mengikuti bagian bidang yang ditempati domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak kutub terhadap domain, lalu tentukan selang sudutnya, kemudian susun batasnya, misalnya setengah cakram y ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah cakram y ≥ 0 berjari-jari 1 memakai batas θ dari 0 sampai π dan r dari 0 sampai 1. Latihan: tentukan batas untuk seperempat cakram berjari-jari 2 pada kuadran pertama. Kunci: 0 ≤ r ≤ 2 dan 0 ≤ θ ≤ π/2 (luasnya π).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas domain yang menyentuh kutub hanya di satu titik terpencil; bentuknya ditangani sebagai selang sudut sempit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian integral lipat kutub. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selang sudut penuh pada setengah cakram, sehingga luasnya dua kali lipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Konik dan Kurva Kuadrat dalam Koordinat Kutub</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan irisan bidang pada kerucut; konik dibatasi pada persamaan fokus-garis arah dan bentuk standarnya.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan konik berbasis jari-jari fokus pada koordinat kutub, lalu menerapkan bentuk standar kurva kuadrat ke dalam koordinat kutub dan mengenali pola persamaannya.</p>

  <details>
  <summary><h3>A. Definisi fokus-garis arah dan eksentrisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai definisi fokus-garis arah, lalu menjelaskan peran eksentrisitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan jarak ke fokus dan ke garis arah</li>
    <li>Eksentrisitas sebagai nilai perbandingan</li>
    <li>Contoh parabola dengan e = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konik adalah himpunan titik yang perbandingan jaraknya ke fokus dan ke garis arah bernilai tetap. Perbandingan itu disebut eksentrisitas dan menentukan jenis koniknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan fokus dan garis arahnya, lalu hitung perbandingan jaraknya, kemudian kenali jenis koniknya, misalnya parabola dengan e = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik dengan perbandingan jarak e = 1 terhadap fokus dan garis arahnya membentuk parabola. Latihan: tentukan jenis konik bila eksentrisitasnya e = 0,5. Kunci: karena 0 < e < 1, koniknya berupa elips.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan irisan kerucut; definisi fokus-garis arah dipakai sebagai titik tolak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai jarak titik ke garis Buku 01 Bab 9 dan parabola Buku 02 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.6; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik perbandingan jarak ke garis arah dan ke fokus, sehingga jenis koniknya tertukar.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk r = ed / (1 ± e cos θ)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk baku konik kutub, lalu memilih tanda sesuai letak garis arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk dengan penyebut 1 ± e cos θ</li>
    <li>Tanda ditentukan letak garis arah</li>
    <li>Contoh r = 6/(1 + 2 cos θ)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan konik dengan fokus di kutub berbentuk r = ed/(1 ± e cos θ). Tanda pada penyebut ditentukan oleh sisi tempat garis arahnya berada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi penyebutnya agar konstanta bernilai 1, lalu baca e dan ed, kemudian tentukan letak garis arahnya, misalnya r = 6/(1 + 2 cos θ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persamaan r = 6/(1 + 2 cos θ) memiliki e = 2 sehingga berupa hiperbola dengan ed = 6 dan d = 3. Latihan: tentukan e dan d untuk r = 4/(1 − cos θ). Kunci: e = 1 (parabola) dan ed = 4, sehingga d = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konik yang sumbunya miring; bentuknya memuat cos(θ − θ₀).</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bentuk baku Buku 02 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca eksentrisitas dari koefisien cos θ sebelum penyebutnya dijadikan 1.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali jenis konik dari eksentrisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali jenis konik, lalu menghubungkannya dengan nilai eksentrisitasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elips untuk 0 < e < 1</li>
    <li>Parabola untuk e = 1 dan hiperbola untuk e > 1</li>
    <li>Contoh r = 3/(1 + 0,5 cos θ)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eksentrisitas menentukan jenis koniknya: kurang dari satu untuk elips, sama dengan satu untuk parabola, dan lebih besar dari satu untuk hiperbola. Nilai nol memberi lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jadikan penyebutnya berkonstanta 1, lalu baca eksentrisitasnya, kemudian tentukan jenisnya, misalnya r = 3/(1 + 0,5 cos θ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r = 3/(1 + 0,5 cos θ) memiliki e = 0,5 sehingga berupa elips dengan ed = 3 dan d = 6. Latihan: tentukan jenis konik r = 2/(1 + 3 sin θ). Kunci: e = 3 > 1, sehingga koniknya berupa hiperbola dengan garis arah horizontal y = 2/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus e = 0 secara terpisah; bentuk itu dikenali sebagai lingkaran berpusat di kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan lingkaran kutub Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.6; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua persamaan berpenyebut positif sebagai elips tanpa memeriksa nilai e.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan fokus, garis arah, dan titik puncak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan fokus, garis arah, dan titik puncak, lalu memeriksanya pada sudut utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis arah dari nilai d</li>
    <li>Titik puncak pada θ = 0 dan θ = π</li>
    <li>Contoh elips r = 4/(2 + cos θ)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis arah berjarak d dari kutub pada sisi yang ditentukan tandanya. Titik puncak konik diperoleh dengan menghitung r pada sudut nol dan sudut π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jadikan penyebutnya berkonstanta 1, lalu hitung r pada kedua sudut utama, kemudian tentukan titik puncaknya, misalnya r = 4/(2 + cos θ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r = 4/(2 + cos θ) menjadi r = 2/(1 + 0,5 cos θ) dengan titik puncak di r = 4/3 (θ = 0) dan r = 4 (θ = π). Latihan: tentukan titik puncak r = 6/(3 + sin θ). Kunci: r = 2/(1 + (1/3) sin θ) memiliki puncak di θ = π/2 dengan r = 3/2 dan di θ = 3π/2 dengan r = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik pusat elips secara rinci; pembahasan dibatasi pada titik puncaknya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.6; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung titik puncak sebelum penyebutnya dijadikan berkonstanta 1, sehingga nilainya salah.</p>

  </details>

  <details>
  <summary><h3>E. Mengubah bentuk kartesius ke bentuk kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan kuadrat kartesius ke bentuk kutub, lalu mengenali jenisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Melengkapi kuadrat menjadi bentuk baku</li>
    <li>Penggantian x dan y dengan bentuk kutub</li>
    <li>Contoh x²/9 + y²/4 = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kuadrat kartesius diubah ke bentuk fokus-garis arah dengan melengkapi kuadrat lebih dahulu. Setelah itu penggantian kutub menghasilkan persamaan berbentuk r = ed/(1 ± e cos θ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama lengkapi kuadratnya, lalu tentukan fokus dan garis arahnya, kemudian tuliskan bentuk kutubnya, misalnya x²/9 + y²/4 = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: elips x²/9 + y²/4 = 1 memiliki a = 3, b = 2, e = √5/3, dan ed = b²/a = 4/3; dengan fokus digeser ke kutub, persamaan kutubnya r = 4/(3 + √5 cos θ). Latihan: ubah elips x²/25 + y²/16 = 1 ke bentuk kutub dengan fokus di kutub. Kunci: a = 5, b = 4, c = 3, e = 3/5, ed = 16/5, sehingga r = 16/(5 + 3 cos θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pergeseran fokus ke kutub secara rinci; langkahnya hanya disebutkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai elips Buku 02 Bab 5 dan Subbab B. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah bentuk kuadrat tanpa melengkapi kuadrat, sehingga eksentrisitasnya salah dibaca.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: eksentrisitas satu pada penyebut nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani penyebut yang menuju nol pada eksentrisitas satu, lalu menjelaskan artinya bagi cabang parabola terbuka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut nol pada tepat satu sudut (e = 1, parabola)</li>
    <li>Perbandingan dengan dua sudut penyebut nol pada hiperbola (e > 1)</li>
    <li>Contoh r = 2/(1 − cos θ) pada θ = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada parabola (e = 1), penyebut 1 ± cos θ bernilai nol pada tepat satu arah sudut sehingga cabangnya terbuka menjauh tak hingga ke arah tersebut; berbeda dengan hiperbola (e > 1) yang memiliki dua sudut asimtot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari sudut yang membuat penyebutnya nol, lalu periksa tanda jari-jarinya di sekitarnya, kemudian gambarkan cabangnya, misalnya r = 2/(1 − cos θ) pada θ = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r = 2/(1 − cos θ) memiliki penyebut nol di θ = 0 sehingga cabangnya menjauh tak hingga ke arah sumbu x positif. Latihan: tentukan sudut penyebut nol untuk r = 3/(1 + cos θ). Kunci: 1 + cos θ = 0 memberi cos θ = −1, sehingga penyebut nol terjadi di θ = π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas asimtot miring secara rinci; arah cabangnya saja yang ditunjukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian konik kutub. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.6; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap titik dengan penyebut nol sebagai titik biasa pada kurva, padahal jari-jarinya tak hingga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pengantar Koordinat Silinder dan Sistem Tabung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa integral lipat silinder; evaluasinya dibahas pada Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan koordinat silinder sebagai perpanjangan kutub ke ruang dengan sumbu tegak.</p>

  <details>
  <summary><h3>A. Tiga koordinat r, θ, dan z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga koordinat silinder, lalu menghubungkannya dengan koordinat kartesius.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>r dan θ dari koordinat kutub</li>
    <li>z sebagai ketinggian tegak</li>
    <li>Contoh titik (1, 1, 3) menjadi (√2, π/4, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat silinder memakai jari-jari dan sudut kutub pada bidang xy serta ketinggian z yang sama dengan koordinat kartesius. Ketiganya ditulis sebagai (r, θ, z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah bagian xy-nya ke kutub, lalu biarkan z tetap, kemudian tuliskan pasangannya, misalnya (1, 1, 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (1, 1, 3) memiliki r = √2 dan θ = π/4 sehingga koordinat silindernya (√2, π/4, 3). Latihan: ubah titik (0, 2, −1) ke koordinat silinder. Kunci: r = √(0² + 2²) = 2, θ = π/2, z = −1, sehingga koordinatnya (2, π/2, −1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jari-jari negatif pada koordinat silinder; jari-jari dianggap tak negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan koordinat ruang Buku 15 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar kedudukan z dengan θ, sehingga titiknya berpindah ketinggian.</p>

  </details>

  <details>
  <summary><h3>B. Permukaan khas: tabung, setengah bidang, dan bidang datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali permukaan khas koordinat silinder, lalu menuliskan persamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>r tetap membentuk tabung</li>
    <li>θ tetap membentuk setengah bidang</li>
    <li>z tetap membentuk bidang datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan dengan r tetap membentuk tabung tegak, θ tetap membentuk setengah bidang yang memuat sumbu z, dan z tetap membentuk bidang datar mendatar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah mana yang tetap, lalu tentukan bentuk permukaannya, kemudian tuliskan persamaannya, misalnya r = 2 membentuk tabung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r = 2 membentuk tabung berjari-jari 2, θ = π/3 membentuk setengah bidang, dan z = 1 membentuk bidang datar. Latihan: sebutkan bentuk permukaan z = 4 dan r = 5. Kunci: z = 4 adalah bidang datar sejajar bidang xy pada ketinggian 4; r = 5 adalah tabung tegak berjari-jari 5 bersumbu z.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang memuat dua peubah sekaligus; bentuknya dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tabung Buku 15 Bab 12 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut r tetap sebagai lingkaran, padahal di ruang bentuknya tabung.</p>

  </details>

  <details>
  <summary><h3>C. Konversi persamaan ruang ke silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan ruang ke silinder, lalu mengenali bentuk permukaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian x² + y² dengan r²</li>
    <li>Persamaan tabung dan kerucut</li>
    <li>Contoh x² + y² = 9 dan z = x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan ruang diubah dengan mengganti x² + y² menjadi r². Hasilnya sering jauh lebih sederhana dan langsung menunjukkan bentuk permukaannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti x² + y² dengan r², lalu sederhanakan, kemudian kenali bentuk permukaannya, misalnya x² + y² = 9.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + y² = 9 menjadi r = 3, sedangkan z = x² + y² menjadi z = r². Latihan: ubah z² = x² + y² ke bentuk silinder. Kunci: substitusi x² + y² = r² menghasilkan z² = r², atau z = ±r (kerucut ganda).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang sumbunya tidak berimpit dengan sumbu z; bentuknya memerlukan pergeseran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta Subbab C Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti x² + y² dengan r, sehingga persamaan tabungnya menjadi r = 9.</p>

  </details>

  <details>
  <summary><h3>D. Membaca letak titik dari koordinat silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca letak titik, lalu menjelaskan arti tanda pada setiap koordinatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah sudut menentukan kuadran</li>
    <li>Ketinggian z menentukan lapisan</li>
    <li>Contoh (2, π, 1) dan (2, 0, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik silinder dibaca berurutan: jari-jari menentukan jarak dari sumbu z, sudut menentukan arahnya, dan z menentukan ketinggiannya. Dua titik dengan sudut berbeda menempati arah yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca jari-jarinya, lalu arah sudutnya, kemudian ketinggiannya, misalnya (2, π, 1) dan (2, 0, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (2, π, 1) berada di arah sumbu x negatif (−2, 0, 1), sedangkan (2, 0, 1) di arah sumbu x positif (2, 0, 1). Latihan: tentukan letak kartesius titik silinder (3, π/2, 2). Kunci: x = 3 cos(π/2) = 0, y = 3 sin(π/2) = 3, z = 2, sehingga terletak di (0, 3, 2) pada bidang yz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut di luar selang 0 sampai 2π; sudut selalu dinyatakan dalam selang itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sudut kutub Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sudut π sebagai arah sumbu y positif, sehingga letak titiknya bergeser seperempat putaran.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan konversi bolak-balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa konversi bolak-balik, lalu memastikan titiknya kembali ke koordinat semula.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi silinder ke kartesius dan kembali</li>
    <li>Pemeriksaan pada sudut istimewa</li>
    <li>Contoh (2, π/3, 1) menjadi (1, √3, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi silinder diperiksa dengan mengubahnya ke kartesius lalu mengembalikannya. Kesalahan tanda pada sudut langsung terlihat dari titik yang berpindah kuadran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah ke kartesius, lalu ubah kembali, kemudian bandingkan hasilnya, misalnya (2, π/3, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (2, π/3, 1) berubah menjadi (1, √3, 1) dan kembali menjadi (2, π/3, 1). Latihan: periksa bolak-balik titik silinder (3, π/4, 2). Kunci: x = 3√2/2, y = 3√2/2, z = 2; balik: r = √(9/2 + 9/2) = 3, tan θ = 1 di kuadran I memberi θ = π/4, z = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembulatan sudut; pemeriksaan memakai sudut istimewa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan Subbab E Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa konversi hanya satu arah, sehingga kekeliruan tanda sudut tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: titik pada sumbu z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani titik pada sumbu z, lalu menjelaskan mengapa sudutnya tidak tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dengan r = 0</li>
    <li>Sudut yang bebas pada titik itu</li>
    <li>Contoh (0, θ, 2) untuk semua θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pada sumbu z memiliki jari-jari nol sehingga sudutnya tidak menentukan letak. Semua pasangan (0, θ, z) menunjuk titik yang sama pada sumbu itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa jari-jarinya, lalu simpulkan sudutnya bebas, kemudian tuliskan wakil yang dipakai, misalnya (0, θ, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0, 0, 2) dan (0, π/2, 2) menunjuk titik yang sama (0, 0, 2) pada sumbu z. Latihan: periksa apakah titik silinder (1, π, 3) berada pada sumbu z. Kunci: tidak, karena r = 1 ≠ 0; letak kartesiusnya (−1, 0, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik yang mendekati sumbu z; bentuknya hanya disebut sebagai kasus limit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup pengantar silinder. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua titik berbeda karena sudutnya berbeda, padahal jari-jarinya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Konversi Koordinat dan Integral Lipat dalam Koordinat Silinder</h2></summary>

<p><strong>Batas bab:</strong> Tanpa koordinat bola; perbandingan keempat sistem koordinat ada pada Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini mengubah integrand dan batas ke silinder lalu menilainya dengan urutan integrasi yang tepat.</p>

  <details>
  <summary><h3>A. Unsur volume r dz dr dθ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan unsur volume silinder, lalu memakainya pada integral sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas alas juring r dr dθ</li>
    <li>Ketinggian dz sebagai pelengkap</li>
    <li>Contoh volume tabung berjari-jari 2 dan tinggi 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unsur volume silinder adalah r dz dr dθ, yaitu unsur luas kutub dikali ketinggian. Faktor r tetap muncul seperti pada integral lipat kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti unsur volumenya dengan r dz dr dθ, lalu susun batasnya, kemudian integralkan, misalnya tabung berjari-jari 2 dan tinggi 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung berjari-jari 2 dan tinggi 3 memiliki volume ∫₀²π∫₀²∫₀³ r dz dr dθ = 12π. Latihan: hitung volume tabung berjari-jari 1 dan tinggi 5. Kunci: ∫₀²π∫₀¹∫₀⁵ r dz dr dθ = 2π·(1/2)·5 = 5π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan unsur volume lewat Jacobian; penurunannya ada pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 5 dan unsur luas Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor r, sehingga volumenya terlalu kecil terhadap nilai sebenarnya.</p>

  </details>

  <details>
  <summary><h3>B. Mengubah integran dan batas ke silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah integran dan batas ke silinder, lalu memeriksa peubah yang hilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian x² + y² dengan r²</li>
    <li>Batas z dari permukaan bawah ke atas</li>
    <li>Contoh z dari 0 sampai 4 − r²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran diubah dengan mengganti x² + y² menjadi r², sedangkan batas z dibaca dari permukaan bawah ke permukaan atas. Hasilnya harus bebas dari peubah x dan y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah integrannya, lalu ubah batas z-nya, kemudian periksa tidak ada x dan y yang tersisa, misalnya z dari 0 sampai 4 − r².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda di bawah z = 4 − r² dan di atas bidang z = 0 memakai batas z dari 0 sampai 4 − r² dengan r dari 0 sampai 2. Latihan: tuliskan batas silinder untuk benda di atas z = 0 dan di bawah z = 9 − r². Kunci: 0 ≤ z ≤ 9 − r², 0 ≤ r ≤ 3, dan 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas z yang bergantung sudut; bentuk itu jarang muncul dan dibahas pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab C Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peubah x pada batas z, sehingga integralnya tidak dapat dievaluasi.</p>

  </details>

  <details>
  <summary><h3>C. Urutan integrasi pada koordinat silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan integrasi, lalu menjelaskan pengaruh urutan pada bentuk batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan dz dr dθ sebagai urutan baku</li>
    <li>Urutan dr dz dθ untuk benda berlubang</li>
    <li>Contoh kerucut z = r dengan z sampai 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan baku pada koordinat silinder adalah dz dr dθ karena batas z biasanya paling mudah dibaca. Urutan lain dipakai bila batas r-nya justru lebih sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk batas z-nya, lalu pilih urutannya, kemudian susun batas kedua peubah lainnya, misalnya kerucut z = r dengan z sampai 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut terbalik di antara z = r dan z = 3 memakai batas r ≤ z ≤ 3, 0 ≤ r ≤ 3, 0 ≤ θ ≤ 2π dengan volume ∫₀²π∫₀³ r(3 − r) dr dθ = 9π. Latihan: hitung volume antara z = 2r dan z = 4. Kunci: perpotongan 2r = 4 memberi r = 2, sehingga V = ∫₀²π∫₀²∫_{2r}⁴ r dz dr dθ = 2π∫₀² (4r − 2r²) dr = 2π(8 − 16/3) = 16π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keenam urutan secara rinci; hanya dua urutan yang dibandingkan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta pertukaran urutan Buku 19 Bab 13. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai urutan dr dz dθ pada benda yang batas z-nya justru paling sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi pada benda putar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral pada benda putar, lalu memakai hasilnya sebagai pemeriksa rumus volume.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Benda hasil putar kurva terhadap sumbu z</li>
    <li>Pemeriksaan dengan rumus kerucut dan tabung</li>
    <li>Contoh paraboloid z = r² sampai z = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda putar terhadap sumbu z paling mudah dihitung dalam koordinat silinder. Hasilnya diperiksa dengan rumus volume bangun yang sesuai bila bentuknya sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan batas z-nya, lalu susun batas r dan sudutnya, kemudian periksa hasilnya dengan rumus bangun, misalnya paraboloid z = r² sampai z = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda antara z = r² dan z = 4 memiliki volume ∫₀²π∫₀² (4 − r²) r dr dθ = 8π. Latihan: hitung volume benda antara z = r² dan z = 9. Kunci: perpotongan r² = 9 memberi r = 3, sehingga V = 2π∫₀³ (9r − r³) dr = 2π(81/2 − 81/4) = 81π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda putar yang sumbunya bukan sumbu z; bentuk itu memerlukan pergeseran koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan volume Buku 19 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas z dari 0 sampai 4 padahal bagian bawah bendanya dibatasi paraboloid.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral silinder dengan taksiran, lalu menolak hasil yang menyimpang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran dari luas alas dikali tinggi</li>
    <li>Perbandingan dengan bangun pembanding</li>
    <li>Contoh volume paraboloid 8π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral silinder diperiksa dengan mengalikan luas alasnya dengan tinggi rata-ratanya. Hasil yang jauh dari taksiran itu perlu dihitung ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung luas alasnya, lalu tentukan tinggi rata-ratanya, kemudian bandingkan hasilnya, misalnya paraboloid bervolume 8π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paraboloid bervolume 8π terletak di antara kerucut bervolume 16π/3 dan tabung bervolume 16π. Latihan: periksa apakah hasil 30π masuk akal untuk benda antara z = r² dan z = 4. Kunci: tidak masuk akal karena melebihi batas atas volume tabung pemuatnya (16π ≈ 50,27 < 30π ≈ 94,25).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai taksiran Buku 19 Bab 6 dan Subbab D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil dengan tabung yang tingginya diambil dari titik tertinggi saja.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: benda yang memuat sumbu z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani benda yang memuat sumbu z, lalu menjelaskan batas sudut dan jari-jarinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas r dari nol</li>
    <li>Batas sudut penuh atau sebagian</li>
    <li>Contoh kerucut penuh dan setengah kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda yang memuat sumbu z selalu memakai batas bawah r sama dengan nol. Batas sudutnya penuh bila bendanya berputar penuh, dan sebagian bila hanya sepotong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa letak sumbu z terhadap bendanya, lalu tentukan batas r, kemudian tentukan selang sudutnya, misalnya kerucut penuh dan setengah kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut penuh memakai θ dari 0 sampai 2π, sedangkan setengah kerucutnya memakai θ dari 0 sampai π. Latihan: tentukan batas sudut θ untuk seperempat kerucut di oktan pertama. Kunci: 0 ≤ θ ≤ π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang sumbu z-nya hanya menyinggung tepi; bentuknya memakai batas r yang bergantung sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian integral silinder. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas sudut penuh pada setengah benda, sehingga volumenya dua kali lipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pengantar Koordinat Bola</h2></summary>

<p><strong>Batas bab:</strong> Tanpa integral lipat bola; evaluasinya dibahas pada Bab 8.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan jari-jari, azimut, dan kolatitud (sudut kutub) beserta wilayah ruang yang diwakilinya.</p>

  <details>
  <summary><h3>A. Tiga koordinat ρ, θ, dan φ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga koordinat bola, lalu membedakan kedua sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ρ sebagai jarak dari titik asal</li>
    <li>θ sebagai azimut dan φ sebagai kolatitud</li>
    <li>Contoh titik (0, 0, 2) menjadi (2, 0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat bola memakai jarak ρ dari titik asal, azimut θ pada bidang xy, dan kolatitud φ yang diukur dari sumbu z positif. Ketiganya ditulis sebagai (ρ, θ, φ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jaraknya dari titik asal, lalu tentukan azimutnya, kemudian tentukan kolatitudnya, misalnya titik (0, 0, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0, 0, 2) memiliki ρ = 2, θ = 0, dan φ = 0 karena terletak pada sumbu z positif. Latihan: tentukan koordinat bola titik (0, 0, −2). Kunci: ρ = 2, φ = π (arah sumbu z negatif), dan θ = 0 (sembarang θ sah).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penamaan sudut yang berbeda pada sebagian buku; penamaan di sini memakai θ untuk azimut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai sudut ruang Buku 15 Bab 2 dan Subbab A Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar azimut dengan kolatitud, sehingga titiknya berpindah ke kutub yang lain.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan dengan koordinat kartesius</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan hubungan koordinat bola dengan kartesius, lalu memakainya pada satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus x = ρ sin φ cos θ, y = ρ sin φ sin θ, dan z = ρ cos φ</li>
    <li>Rumus balik ρ² = x² + y² + z² dan cos φ = z/ρ</li>
    <li>Contoh titik dengan ρ = 2, θ = π/2, φ = π/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan koordinat bola dengan kartesius memuat hasil kali ρ dengan sinus kolatitud. Suku sinus itu membuat jari-jari lingkaran lintang mengecil mendekati kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung x = ρ sin φ cos θ dan y = ρ sin φ sin θ, lalu tentukan z = ρ cos φ (dengan rumus balik ρ² = x² + y² + z² dan cos φ = z/ρ), misalnya titik dengan ρ = 2, θ = π/2, dan φ = π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik dengan ρ = 2, θ = π/2, dan φ = π/2 berada di (0, 2, 0) karena ρ sin φ = 2. Latihan: ubah titik bola dengan ρ = 3, θ = 0, dan φ = π menjadi kartesius. Kunci: x = 3 sin π cos 0 = 0, y = 3 sin π sin 0 = 0, z = 3 cos π = −3, yaitu (0, 0, −3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jari-jari negatif; ρ selalu dianggap tak negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan rumus kutub Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor sin φ, sehingga titik di dekat kutub bergeser jauh.</p>

  </details>

  <details>
  <summary><h3>C. Permukaan khas: bola, kerucut, dan setengah bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali permukaan khas koordinat bola, lalu menuliskan persamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ρ tetap membentuk bola</li>
    <li>φ tetap membentuk kerucut</li>
    <li>θ tetap membentuk setengah bidang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan dengan ρ tetap membentuk bola berpusat di titik asal, φ tetap membentuk kerucut dengan puncak di titik asal, dan θ tetap membentuk setengah bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah yang tetap, lalu tentukan bentuk permukaannya, kemudian tuliskan persamaannya, misalnya ρ = 3 membentuk bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ρ = 3 membentuk bola berjari-jari 3 dan φ = π/4 membentuk kerucut setengah sudut π/4. Latihan: sebutkan bentuk permukaan φ = π/2. Kunci: bidang xy (z = ρ cos(π/2) = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerucut yang puncaknya bukan di titik asal; bentuknya memerlukan pergeseran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai bola Buku 15 Bab 12 dan Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut φ tetap sebagai bidang datar, padahal bentuknya kerucut.</p>

  </details>

  <details>
  <summary><h3>D. Membaca letak titik dari koordinat bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca letak titik, lalu menghubungkannya dengan lingkaran lintang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolatitud menentukan lingkaran lintang</li>
    <li>Azimut menentukan arah pada lingkaran itu</li>
    <li>Contoh (2, π/4, π/2) dan (2, π/4, π/4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik bola dibaca dengan mencari lingkaran lintangnya lebih dahulu, lalu arah azimutnya pada lingkaran itu. Kolatitud kecil menempatkan titik dekat kutub utara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan kolatitudnya, lalu arah azimutnya, kemudian ketinggiannya, misalnya (2, π/4, π/2) dan (2, π/4, π/4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (2, π/4, π/2) berada pada bidang xy berjarak 2 dari titik asal, sedangkan (2, π/4, π/4) berada lebih tinggi. Latihan: tentukan letak kartesius titik bola (3, 0, π/3). Kunci: x = 3 sin(π/3) cos 0 = 3√3/2, y = 0, z = 3 cos(π/3) = 3/2, berada di bidang xz oktan I.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik dengan φ di luar selang 0 sampai π; kolatitud selalu dinyatakan dalam selang itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan Subbab D Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kolatitud sebagai sudut dari bidang xy, sehingga ketinggian titiknya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Uji titik sumbu sebagai pemeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji titik sumbu sebagai pemeriksa, lalu memakai hasilnya untuk menolak konversi yang salah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik pada sumbu x, y, dan z</li>
    <li>Nilai sudut yang sudah pasti pada titik itu</li>
    <li>Contoh (0, 0, 3) dan (3, 0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pada sumbu koordinat memiliki sudut yang sudah pasti sehingga cocok dipakai sebagai pemeriksa. Titik pada sumbu z memberi φ = 0, sedangkan titik pada sumbu x memberi θ = 0 dan φ = π/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih titik pada sumbu, lalu konversi titik itu, kemudian bandingkan sudutnya dengan nilai yang seharusnya, misalnya (0, 0, 3) dan (3, 0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0, 0, 3) memberi (3, 0, 0) dan titik (3, 0, 0) memberi (3, 0, π/2). Latihan: uji titik (0, −2, 0) pada konversi yang sama. Kunci: ρ = 2, di bidang xy sehingga φ = π/2, dan di sumbu y negatif sehingga θ = 3π/2 (atau −π/2), menghasilkan (2, 3π/2, π/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik dengan dua koordinat nol sekaligus di luar sumbu; kasus itu memakai batas limit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan titik sumbu pada Subbab E Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik uji yang sudutnya tidak pasti, sehingga pemeriksaannya tidak menyimpulkan apa pun.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: titik di kutub bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani titik di kutub bola, lalu menjelaskan mengapa azimutnya tidak tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik dengan φ = 0 atau φ = π</li>
    <li>Azimut yang bebas pada titik itu</li>
    <li>Contoh (2, 0, 0) dan (2, π/2, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik dengan kolatitud nol atau π terletak pada sumbu z sehingga azimutnya tidak menentukan letak. Semua azimut menunjuk titik yang sama di kutub itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kolatitudnya, lalu simpulkan azimutnya bebas, kemudian tuliskan wakil yang dipakai, misalnya (2, 0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (2, 0, 0) dan (2, π/2, 0) menunjuk titik yang sama, yaitu (0, 0, 2). Latihan: periksa apakah titik (2, π/3, π) berada pada sumbu z. Kunci: ya, karena φ = π membuat ρ sin φ = 0 sehingga x = y = 0 dan z = −2, yaitu titik (0, 0, −2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik yang mendekati kutub; bentuknya hanya disebut sebagai kasus limit.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup pengantar koordinat bola. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua titik berbeda karena azimutnya berbeda, padahal keduanya berada di kutub.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Konversi dan Integral Lipat dalam Koordinat Bola</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penurunan Jacobian lewat determinan; penurunannya ada pada Bab 12.</p>

<p><strong>Catatan:</strong> Bab ini mengubah integrand dan batas ke koordinat bola termasuk faktor pengali volumenya.</p>

  <details>
  <summary><h3>A. Unsur volume ρ² sin φ dρ dφ dθ</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan unsur volume bola, lalu memakainya pada integral sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi baji dρ, ρ dφ, dan ρ sin φ dθ</li>
    <li>Faktor ρ² dan sin φ</li>
    <li>Contoh volume bola berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Unsur volume bola adalah ρ² sin φ dρ dφ dθ. Faktor sin φ muncul karena lingkaran lintang mengecil mendekati kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti unsur volumenya, lalu susun batasnya, kemudian integralkan, misalnya bola berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola berjari-jari 2 memiliki volume ∫₀²π∫₀^π∫₀² ρ² sin φ dρ dφ dθ = 32π/3. Latihan: hitung volume bola berjari-jari 3. Kunci: 2π·2·(3³/3) = 36π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan faktor sin φ; asalnya ditunjukkan lewat panjang sisi baji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 7 dan unsur volume Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan faktor sin φ, sehingga integral volume bola satuan menjadi 2π²/3 ≈ 6,58 (terlalu besar dibanding 4π/3).</p>

  </details>

  <details>
  <summary><h3>B. Mengubah integran dan batas ke bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah integran dan batas ke bola, lalu memastikan tidak ada peubah kartesius tersisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian x² + y² + z² dengan ρ²</li>
    <li>Batas φ dari permukaan kerucut</li>
    <li>Contoh z² menjadi ρ² cos² φ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran diubah dengan mengganti x² + y² + z² menjadi ρ² serta memakai bentuk bola untuk peubah lainnya. Batas φ dibaca dari permukaan kerucut yang membatasi bendanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah integrannya, lalu tentukan batas φ dari kerucutnya, kemudian susun batas ρ dan θ, misalnya z² menjadi ρ² cos² φ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran z² pada bola berjari-jari 1 menjadi ρ² cos² φ dengan unsur volume ρ² sin φ. Latihan: ubah integran x² + y² menjadi bentuk bola. Kunci: x² + y² = ρ² sin² φ cos² θ + ρ² sin² φ sin² θ = ρ² sin² φ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak berbentuk bola atau kerucut; bentuknya memerlukan sistem lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 7 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan z pada integran, sehingga hasilnya masih memuat peubah kartesius.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi pada bola dan bagiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral pada bola dan bagiannya, lalu memeriksa hasilnya dengan rumus volume.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ρ tetap untuk bola</li>
    <li>Batas φ untuk belahan dan seperempat bola</li>
    <li>Contoh setengah bola berjari-jari 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bola berpusat di titik asal, batas ρ berupa konstanta sehingga integralnya terpisah rapi. Belahan bola dibedakan oleh batas φ-nya, bukan oleh batas ρ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batas ρ, lalu tentukan batas φ-nya, kemudian integralkan, misalnya setengah bola berjari-jari 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah bola z ≥ 0 berjari-jari 3 memiliki volume 18π dengan φ dari 0 sampai π/2. Latihan: hitung volume belahan bola berjari-jari 2. Kunci: ∫₀²π∫₀^{π/2}∫₀² ρ² sin φ dρ dφ dθ = 2π·1·(8/3) = 16π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bola yang pusatnya bukan di titik asal; bentuk itu memerlukan pergeseran koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta volume Buku 19 Bab 11. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas φ penuh pada belahan bola, sehingga volumenya dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi pada kerucut dan irisan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral pada kerucut, lalu menentukan batas φ dari kemiringannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan φ tetap dengan kemiringan kerucut</li>
    <li>Batas ρ dari titik asal ke bola</li>
    <li>Contoh kerucut φ = π/4 dengan ρ sampai 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerucut dengan puncak di titik asal memiliki persamaan φ tetap, sedangkan kemiringannya menentukan nilai φ itu. Irisan bola di dalam kerucut memakai batas ρ dari nol ke jari-jari bolanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan φ dari kemiringan kerucutnya, lalu susun batas ρ-nya, kemudian integralkan, misalnya kerucut φ = π/4 dengan ρ sampai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: irisan bola berjari-jari 2 di dalam kerucut φ = π/4 memiliki volume 2π(8/3 − 4√2/3) ≈ 4,91. Latihan: hitung volume irisan yang sama untuk kerucut φ = π/6. Kunci: 2π·(8/3)·(1 − cos(π/6)) = (16π/3)(1 − √3/2) ≈ 2,245.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerucut yang puncaknya bukan di titik asal; bentuknya memerlukan pergeseran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan Subbab C Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan φ = π/4 sebagai batas ρ, sehingga bentuk irisannya salah.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan rumus bangun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil integral bola dengan rumus bangun, lalu menjelaskan selisih yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan dengan volume bola dan kerucut</li>
    <li>Pemeriksaan pada kasus setengah bola</li>
    <li>Contoh volume 18π untuk bola berjari-jari 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil integral bola diperiksa dengan rumus volume bangun yang sesuai. Bila bendanya irisan, pembandingnya adalah bagian dari volume bangun itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pembandingnya, lalu hitung dengan rumusnya, kemudian bandingkan hasilnya, misalnya setengah bola berjari-jari 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume 18π untuk setengah bola berjari-jari 3 sama dengan separuh dari 36π. Latihan: periksa apakah volume 12π cocok untuk setengah bola berjari-jari 2. Kunci: tidak cocok, karena volume setengah bola berjari-jari 2 adalah (2/3)π(2³) = 16π/3 ≈ 16,76, jauh di bawah 12π ≈ 37,70.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bangun tanpa rumus dasar; pemeriksaan memakai taksiran selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D serta volume Buku 19 Bab 11. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan volume irisan dengan volume bola penuh, sehingga hasilnya tampak salah.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: penyebut nol di kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani titik kutub pada integral bola, lalu menjelaskan mengapa faktor sin φ menghilangkan masalahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor sin φ bernilai nol di kutub</li>
    <li>Unsur volume yang mengecil di kutub</li>
    <li>Contoh baji di sekitar φ = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di kutub, faktor sin φ bernilai nol sehingga unsur volumenya mengecil menjadi nol. Karena itu titik kutub tidak menyumbang volume berlebih meski banyak sinar bertemu di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa nilai sin φ di kutub, lalu periksa unsur volumenya, kemudian simpulkan sumbangannya, misalnya baji di sekitar φ = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baji di sekitar φ = 0 memiliki unsur volume ρ² sin φ dρ dφ dθ yang menuju nol sehingga sumbangannya dapat diabaikan. Latihan: periksa faktor sin φ pada unsur volume saat φ = π/2. Kunci: sin(π/2) = 1 (maksimum), sehingga unsur volumenya ρ² dρ dφ dθ terbesar di khatulistiwa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti kekonvergenan integral di kutub; sifatnya hanya ditunjukkan lewat unsur volume.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan menutup rangkaian integral bola. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kutub menyumbang volume besar karena banyak sinar bertemu di sana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Volume Bola, Kerucut, dan Tabung melalui Koordinat Khusus</h2></summary>

<p><strong>Batas bab:</strong> Tanpa benda yang sumbunya tidak berimpit dengan sumbu koordinat; bentuk seperti itu memerlukan pergeseran koordinat.</p>

<p><strong>Catatan:</strong> Bab ini menghitung volume benda simetris radial jauh lebih ringkas dengan koordinat yang sesuai.</p>

  <details>
  <summary><h3>A. Volume bola dengan batas konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume bola dengan batas konstan, lalu menjelaskan mengapa hasilnya ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ρ, φ, dan θ yang konstan</li>
    <li>Pemisahan integral menjadi tiga bagian</li>
    <li>Contoh bola berjari-jari R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola berpusat di titik asal memiliki ketiga batas konstan pada koordinat bola. Karena itu integralnya terpisah menjadi hasil kali tiga integral tentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan ketiga batasnya, lalu pisahkan integralnya, kemudian kalikan hasilnya, misalnya bola berjari-jari R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola berjari-jari R memiliki volume (2π)(2)(R³/3) = 4πR³/3. Latihan: hitung volume bola berjari-jari 4 dengan cara pemisahan. Kunci: ∫₀²π dθ · ∫₀^π sin φ dφ · ∫₀⁴ ρ² dρ = 2π · 2 · (64/3) = 256π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bola yang pusatnya bergeser; bentuknya memerlukan penggantian peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 8 dan pemisahan Buku 19 Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas φ dari 0 sampai 2π, sehingga volumenya menjadi nol.</p>

  </details>

  <details>
  <summary><h3>B. Volume kerucut dan irisan kerucut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume kerucut, lalu menentukan batas φ dari sudut puncaknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas φ dari kemiringan kerucut</li>
    <li>Batas ρ dari titik asal ke bidang atas</li>
    <li>Contoh kerucut dengan tinggi h dan jari-jari alas R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerucut dengan puncak di titik asal memiliki batas φ tetap dan batas ρ yang bergantung sudut atasnya. Sudut puncak kerucut menentukan nilai φ itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan φ dari kemiringan kerucut, lalu susun batas ρ-nya, kemudian integralkan, misalnya kerucut dengan tinggi h dan jari-jari alas R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut berjari-jari alas R dan tinggi h memiliki φ_0 = arctan(R/h) dan batas ρ = h sec φ, menghasilkan V = ∫₀²π∫₀^{φ_0}∫₀^{h sec φ} ρ² sin φ dρ dφ dθ = πR²h/3. Latihan: hitung volume kerucut dengan R = 2 dan h = 6. Kunci: V = π(2²)(6)/3 = 8π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kerucut terpancung; bentuk itu dipecah atau memakai koordinat silinder.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 8 dan volume kerucut Buku 13 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas ρ berupa konstanta, sehingga bentuk kerucutnya berubah menjadi bola.</p>

  </details>

  <details>
  <summary><h3>C. Volume tabung dengan koordinat silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume tabung dengan koordinat silinder, lalu membandingkannya dengan koordinat bola.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas r, θ, dan z yang konstan</li>
    <li>Perbandingan panjang perhitungan</li>
    <li>Contoh tabung berjari-jari 2 dan tinggi 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabung lebih ringkas dihitung dalam koordinat silinder karena batasnya konstan pada ketiga arah. Koordinat bola memberi hasil sama dengan perhitungan yang lebih panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih sistem yang sesuai, lalu susun batasnya, kemudian integralkan, misalnya tabung berjari-jari 2 dan tinggi 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung berjari-jari 2 dan tinggi 5 memiliki volume ∫₀²π∫₀²∫₀⁵ r dz dr dθ = 20π lewat koordinat silinder. Latihan: hitung volume tabung berjari-jari 1 dan tinggi 7. Kunci: ∫₀²π∫₀¹∫₀⁷ r dz dr dθ = 2π·(1/2)·7 = 7π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tabung yang sumbunya bergeser; bentuknya memerlukan pergeseran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 6 dan volume tabung Buku 15 Bab 12. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koordinat bola untuk tabung, sehingga batas ρ dan φ saling bergantung dan perhitungannya berbelit.</p>

  </details>

  <details>
  <summary><h3>D. Volume irisan bola dan kerucut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume irisan bola dan kerucut, lalu memilih batas yang paling ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas φ dari kerucut</li>
    <li>Batas ρ dari bola</li>
    <li>Contoh irisan dengan φ = π/3 dan ρ sampai 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Irisan bola dan kerucut paling ringkas dihitung dalam koordinat bola karena kedua permukaannya berupa batas tetap. Batas φ berasal dari kerucutnya dan batas ρ dari bolanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas φ kerucutnya, lalu tentukan batas ρ bolanya, kemudian integralkan, misalnya irisan dengan φ = π/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: irisan bola berjari-jari 3 di dalam kerucut φ = π/3 memiliki volume 9π. Latihan: hitung irisan yang sama untuk φ = π/6. Kunci: 2π·(27/3)·(1 − cos(π/6)) = 18π(1 − √3/2) ≈ 7,576.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas irisan yang dibatasi bidang datar; bentuk itu memakai batas ρ yang bergantung φ.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta Subbab D Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar batas φ dan ρ, sehingga bentuk irisannya terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan dengan perbandingan volume</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil dengan perbandingan volume, lalu menolak hasil yang menyimpang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dengan bola dan kerucut</li>
    <li>Pemeriksaan pada kasus sudut istimewa</li>
    <li>Contoh irisan setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil volume diperiksa dengan membandingkannya terhadap volume bola dan kerucut yang memuatnya. Volume irisan harus terletak di antara keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pembandingnya, lalu hitung keduanya, kemudian apit hasilnya, misalnya irisan setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: irisan setengah bola berjari-jari 3 bervolume 18π terletak di antara volume kerucut dalam dan volume bola penuh 36π. Latihan: apit volume irisan pada φ = π/3 dan ρ ≤ 3 antara nol dan setengah bola. Kunci: 0 < 9π < 18π (setengah bola) < 36π (bola penuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; pemeriksaan bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan taksiran Buku 19 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima volume irisan yang melebihi volume bola pemuatnya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: benda dengan dua simetri sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani benda yang simetris terhadap sumbu z dan bidang xy, lalu memilih batas yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri terhadap sumbu z dan bidang xy</li>
    <li>Batas φ yang terbagi dua</li>
    <li>Contoh tabung dengan tutup setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda yang simetris terhadap sumbu z sekaligus bidang xy memerlukan batas φ yang terbagi dua. Bagian atas dan bawah bendanya memiliki batas permukaan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kedua simetrinya, lalu pecah batas φ-nya, kemudian jumlahkan volumenya, misalnya tabung dengan tutup setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung berjari-jari 1 dan tinggi 1 dengan tutup setengah bola memiliki volume π + 2π/3 = 5π/3. Latihan: hitung volume tabung berjari-jari 2 dan tinggi 1 dengan tutup setengah bola berjari-jari 2. Kunci: V = π(2²)(1) + (2/3)π(2³) = 4π + 16π/3 = 28π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tutup yang berupa paraboloid; bentuk itu memakai batas ρ yang bergantung φ.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian volume koordinat khusus. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu batas permukaan untuk seluruh benda, sehingga tutupnya terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Batas Integrasi dan Pemilihan Batas yang Efisien</h2></summary>

<p><strong>Batas bab:</strong> Tanpa integral garis dan permukaan; batas di sini tetap batas wilayah lipat.</p>

<p><strong>Catatan:</strong> Bab ini melatih menentukan batas integrasi dari gambar wilayah pada tiap sistem koordinat.</p>

  <details>
  <summary><h3>A. Membaca batas dari gambar wilayah bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca batas dari gambar wilayah bidang, lalu memilih batas dalam yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panah dari kutub ke tepi wilayah</li>
    <li>Selang sudut dari arah sapuan</li>
    <li>Contoh daerah di kuadran pertama di dalam r = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kutub dibaca dengan menarik sinar dari kutub ke tepi wilayah. Ujung dalam sinar memberi batas bawah r dan ujung luarnya memberi batas atas r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar wilayahnya, lalu tarik sinar dari kutub, kemudian baca kedua ujungnya, misalnya daerah kuadran pertama di dalam r = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah kuadran pertama di dalam r = 1 memakai batas r dari 0 sampai 1 dan θ dari 0 sampai π/2. Latihan: tentukan batas daerah kuadran kedua di dalam r = 2. Kunci: 0 ≤ r ≤ 2 dan π/2 ≤ θ ≤ π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang tidak memuat kutub; bentuk itu memakai batas r bawah positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 3 dan Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas r dari nol pada wilayah yang tidak menyentuh kutub, sehingga sebagian wilayah tambahan ikut terhitung.</p>

  </details>

  <details>
  <summary><h3>B. Batas pada koordinat silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas silinder, lalu memilih peubah luar yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas z dari permukaan bawah ke atas</li>
    <li>Batas r dari sumbu z ke tepi alas</li>
    <li>Contoh tabung dengan alas cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat silinder, batas z dibaca dari permukaan bawah ke atas, sedangkan batas r dan θ dibaca dari alasnya. Peubah luar yang dipilih hendaknya membuat batasnya konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan alas bendanya, lalu baca batas z-nya, kemudian susun batas r dan θ, misalnya tabung dengan alas cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung berjari-jari 1 dan tinggi 2 memakai batas z dari 0 sampai 2, r dari 0 sampai 1, dan θ penuh. Latihan: susun batas silinder untuk benda di atas z = 0 dan di bawah z = 4 − r². Kunci: 0 ≤ z ≤ 4 − r², 0 ≤ r ≤ 2, dan 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas alas yang tidak berbentuk cakram; bentuk itu memakai batas r yang bergantung sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 6 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca batas r dari gambar tampak atas tanpa memperhatikan ketinggian z.</p>

  </details>

  <details>
  <summary><h3>C. Batas pada koordinat bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas bola, lalu membaca kolatitud dari gambar potongan melintang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ρ dari titik asal ke permukaan</li>
    <li>Batas φ dari sumbu z ke tepi benda</li>
    <li>Contoh irisan bola di dalam kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat bola, batas ρ dibaca dari titik asal ke permukaan luar, sedangkan batas φ dibaca pada potongan melintang dari sumbu z ke tepi bendanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar potongan melintangnya, lalu baca batas φ, kemudian susun batas ρ dan θ, misalnya irisan bola di dalam kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: irisan bola berjari-jari 4 di dalam kerucut φ = π/6 memakai ρ dari 0 sampai 4 dan φ dari 0 sampai π/6. Latihan: susun batas bola untuk irisan bola berjari-jari 5 di dalam kerucut φ = π/3. Kunci: 0 ≤ ρ ≤ 5, 0 ≤ φ ≤ π/3, dan 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang tidak memuat titik asal; bentuk itu memakai batas ρ bawah positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 8 dan Subbab A. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca batas φ dari gambar tampak atas, sehingga nilainya tertukar dengan θ.</p>

  </details>

  <details>
  <summary><h3>D. Batas yang bergantung sudut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani batas yang bergantung sudut, lalu memeriksa tanda nilainya di seluruh selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas r berupa fungsi sudut</li>
    <li>Pemeriksaan nilai positif pada selang</li>
    <li>Contoh r dari 0 sampai 2 cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian wilayah memiliki batas r yang bergantung sudut. Batas seperti itu harus bernilai tak negatif pada seluruh selang sudutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan selang sudut yang membuat batasnya tak negatif, lalu susun batas r-nya, kemudian periksa pada beberapa sudut, misalnya r dari 0 sampai 2 cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas r dari 0 sampai 2 cos θ hanya sah pada −π/2 ≤ θ ≤ π/2 karena di luar selang itu batasnya negatif. Latihan: tentukan selang sudut penuh agar r = 1 + sin θ tak negatif. Kunci: karena sin θ ≥ −1 selalu berlaku, 1 + sin θ ≥ 0 pada seluruh 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang berubah tanda di tengah selang; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta Subbab C Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selang sudut penuh pada batas yang bernilai negatif di sebagian selang.</p>

  </details>

  <details>
  <summary><h3>E. Memilih batas yang paling efisien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua susunan batas, lalu memilih yang paling sedikit batas bergantungnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan jumlah batas bergantung</li>
    <li>Pengaruh pilihan peubah luar</li>
    <li>Contoh benda di bawah z = r dan di atas z = r²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Susunan batas yang efisien memiliki batas konstan sebanyak mungkin. Perbandingan dilakukan dengan menghitung berapa banyak batas yang masih memuat peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batas pada dua urutan, lalu hitung batas bergantungnya, kemudian pilih yang paling sedikit, misalnya benda antara z = r² dan z = r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda antara z = r² dan z = r memakai batas z dari r² sampai r dengan r dari 0 sampai 1. Latihan: bandingkan jumlah suku dengan susunan batas dz dr dθ versus dr dz dθ. Kunci: urutan dz dr dθ memberi satu integral tunggal r² ≤ z ≤ r dengan 0 ≤ r ≤ 1, sedangkan dr dz dθ memberi z ≤ r ≤ √z dengan 0 ≤ z ≤ 1; keduanya sama mudah (V = 2π(1/3 − 1/4) = π/6).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan sistem koordinat; keputusan itu ada pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan peta keputusan Buku 19 Bab 20. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih susunan batas dengan batas bergantung terbanyak karena terbiasa pada urutan baku.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: wilayah yang terbelah pada satu sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali wilayah yang terbelah, lalu memilih sistem lain yang membuatnya utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah terbelah pada batas r</li>
    <li>Sistem lain yang menyatukannya</li>
    <li>Contoh daerah di luar r = 1 dan di dalam r = 2 cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian wilayah terbelah dua pada satu sistem koordinat, tetapi utuh pada sistem lain. Pemilihan sistem yang tepat menghindari pemecahan integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah wilayahnya terbelah, lalu coba sistem lain, kemudian bandingkan hasilnya, misalnya daerah di luar r = 1 dan di dalam r = 2 cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di luar r = 1 dan di dalam r = 2 cos θ berpotongan di θ = ±π/3 sehingga dapat ditulis 1 ≤ r ≤ 2 cos θ pada −π/3 ≤ θ ≤ π/3. Latihan: tentukan titik potong r = 1 dan r = 2 cos θ. Kunci: 2 cos θ = 1 memberi cos θ = 1/2, sehingga titik potongnya (1, π/3) dan (1, −π/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan panjang aljabar secara rinci; pilihan didasarkan pada bentuk batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian batas integrasi. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa satu integral pada wilayah yang terbelah, sehingga sebagian wilayahnya terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Peta Pemilihan Koordinat: Kartesius, Kutub, Silinder, dan Bola</h2></summary>

<p><strong>Batas bab:</strong> Tanpa penurunan Jacobian; asal faktor pengali dibahas pada Bab 12.</p>

<p><strong>Catatan:</strong> Bab ini membandingkan kelebihan tiap sistem terhadap bentuk integrand dan simetri wilayahnya. Bab ini menyusun kriteria pemilihan sistem koordinat berdasarkan simetri soal sebelum perhitungan dimulai. Bab ini merangkum empat sistem koordinat dalam satu tabel konversi dan penggunaan.</p>

  <details>
  <summary><h3>A. Kartesius: kapan tetap dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan keadaan yang membuat kartesius tetap dipakai, lalu menjelaskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah berbentuk persegi dan balok</li>
    <li>Integran tanpa simetri radial</li>
    <li>Contoh balok dengan batas bidang datar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kartesius tetap dipakai bila wilayahnya berbentuk persegi atau balok dan integrannya tidak bersimetri radial. Pada keadaan itu koordinat lain justru menambah kerumitan batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk wilayahnya, lalu periksa integrannya, kemudian pilih kartesius bila keduanya tanpa simetri radial, misalnya balok dengan batas bidang datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok [0, 1] × [0, 2] × [0, 3] dengan integran x y z paling ringkas dihitung dalam kartesius: (1/2)(2)(9/2) = 9/2. Latihan: tentukan sistem untuk wilayah persegi [0, 1]² dengan integran x² + y². Kunci: tetap kartesius karena batasnya konstan 0 ≤ x, y ≤ 1; nilainya ∫₀¹∫₀¹ (x² + y²) dx dy = 2/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah persegi yang integrannya bersimetri radial; bentuk itu justru diuntungkan oleh koordinat lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 19 Buku 19 dan Subbab A Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai koordinat kutub pada wilayah persegi, sehingga batasnya menjadi rumit tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>B. Kutub: lingkaran dan simetri radial bidang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih koordinat kutub, lalu menjelaskan tandanya pada bentuk integran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah cakram dan cincin</li>
    <li>Integran yang memuat x² + y²</li>
    <li>Contoh cakram dengan integran e^(−x²−y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat kutub dipilih bila wilayahnya berupa cakram atau cincin, atau bila integrannya memuat x² + y². Kedua tanda itu membuat batas dan integran menjadi sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk wilayahnya, lalu periksa integrannya, kemudian pilih kutub bila salah satunya bersimetri radial, misalnya cakram dengan integran e^(−x²−y²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran e^(−x²−y²) pada cakram satuan menjadi e^(−r²) dengan unsur luas r dr dθ. Latihan: pilih sistem dan tuliskan batas untuk cincin 1 ≤ x² + y² ≤ 4. Kunci: koordinat kutub dengan batas 1 ≤ r ≤ 2 dan 0 ≤ θ ≤ 2π (luasnya 3π).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang hanya sebagian bersimetri radial; bentuk itu tetap dapat memakai kutub dengan selang sudut terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan Subbab B Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kutub padahal wilayahnya persegi panjang, sehingga batas sudutnya menjadi fungsi yang rumit.</p>

  </details>

  <details>
  <summary><h3>C. Silinder: simetri terhadap sumbu z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih koordinat silinder, lalu menjelaskan tanda simetrinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah tabung dan paraboloid</li>
    <li>Simetri putar terhadap sumbu z</li>
    <li>Contoh paraboloid z = r²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat silinder dipilih bila wilayahnya bersimetri putar terhadap sumbu z tetapi tidak berbentuk bola. Bentuk tabung, kerucut, dan paraboloid termasuk keadaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetri putarnya, lalu periksa bentuk permukaan atasnya, kemudian pilih silinder, misalnya paraboloid z = r².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: paraboloid z = r² dengan sumbu z paling ringkas dihitung dalam koordinat silinder. Latihan: pilih sistem untuk kerucut z = 2r pada 0 ≤ z ≤ 4. Kunci: koordinat silinder dengan 2r ≤ z ≤ 4, 0 ≤ r ≤ 2, 0 ≤ θ ≤ 2π karena batas atas z = 4 berupa bidang datar mendatar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda yang sumbunya bukan sumbu z; bentuk itu memerlukan pergeseran koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 6 dan Subbab C Bab 5. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bola untuk tabung, sehingga batas ρ dan φ saling bergantung tanpa manfaat.</p>

  </details>

  <details>
  <summary><h3>D. Bola: simetri terhadap titik asal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih koordinat bola, lalu menjelaskan tandanya pada bentuk permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah bola dan irisan kerucut bola</li>
    <li>Integran yang memuat x² + y² + z²</li>
    <li>Contoh bola dengan integran ρ²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat bola dipilih bila wilayahnya berpusat di titik asal atau integrannya memuat x² + y² + z². Bola, belahan bola, dan irisan kerucut bola termasuk keadaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa pusat simetrinya, lalu periksa integrannya, kemudian pilih bola, misalnya bola dengan integran x² + y² + z².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola berjari-jari 2 dengan integran x² + y² + z² menjadi ρ² dengan unsur volume ρ² sin φ. Latihan: pilih sistem untuk belahan bola z ≥ 0 berjari-jari 1 dengan integran z. Kunci: koordinat bola karena batas ρ dan φ konstan (0 ≤ ρ ≤ 1, 0 ≤ φ ≤ π/2), dengan integran ρ cos φ memberi nilai 2π·(1/4)·(1/2) = π/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bola yang pusatnya bergeser dari titik asal; bentuknya memerlukan pergeseran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 8 dan Subbab C Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bola pada benda yang hanya bersimetri putar, sehingga muncul batas ρ yang bergantung sudut.</p>

  </details>

  <details>
  <summary><h3>E. Tabel perbandingan empat sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel perbandingan empat sistem, lalu memakainya untuk memilih dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wilayah khas, unsur, dan faktor pengali</li>
    <li>Pemeriksaan cepat melalui dua pertanyaan</li>
    <li>Contoh tiga soal dengan sistem berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel perbandingan memuat wilayah khas, unsur luas atau volume, dan faktor pengali setiap sistem. Dengan tabel itu pemilihan sistem dapat dilakukan lewat dua pertanyaan singkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tanyakan bentuk wilayahnya, lalu tanyakan bentuk integrannya, kemudian bacalah sistem yang sesuai pada tabel, misalnya tiga soal dengan sistem berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah persegi, cakram, dan bola berturut-turut memilih kartesius, kutub, dan bola. Latihan: letakkan kerucut z = r (0 ≤ z ≤ 3) pada tabel pemilihan itu. Kunci: masuk kolom koordinat silinder (batas z = r dan z = 3 mudah) atau bola (φ = π/4, ρ = 3 sec φ).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus yang sama kuat pada dua sistem; pilihan jatuh pada sistem dengan batas lebih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan peta keputusan Buku 19 Bab 20. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sistem dari kebiasaan tanpa memeriksa bentuk wilayah dan integrannya.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: soal yang sama kuat pada dua sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani soal yang sama kuat pada dua sistem, lalu memilih berdasarkan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan jumlah batas bergantung</li>
    <li>Pemeriksaan pada satu contoh</li>
    <li>Contoh kerucut z = √3 r dengan 0 ≤ z ≤ 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian soal dapat diselesaikan hampir sama mudah pada dua sistem. Pilihan akhir ditentukan oleh jumlah batas yang masih memuat peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batas pada kedua sistem, lalu hitung batas bergantungnya, kemudian pilih yang lebih sedikit, misalnya kerucut z = √3 r dengan 0 ≤ z ≤ 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut z = √3 r (0 ≤ z ≤ 3) memakai dua batas konstan dan satu batas bergantung baik di silinder (0 ≤ r ≤ √3, √3 r ≤ z ≤ 3) maupun di bola (0 ≤ φ ≤ π/6, 0 ≤ ρ ≤ 3 sec φ), tetapi silinder menghindari fungsi sekan. Latihan: bandingkan kedua sistem untuk kerucut z = r dengan 0 ≤ z ≤ 2. Kunci: di silinder 0 ≤ r ≤ 2, r ≤ z ≤ 2 (lebih ringkas); di bola 0 ≤ φ ≤ π/4, 0 ≤ ρ ≤ 2 sec φ; keduanya memberi volume 8π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan waktu hitung; pilihan didasarkan pada bentuk batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup peta pemilihan koordinat. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sistem yang batasnya lebih rumit hanya karena unsurnya tampak lebih sederhana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Faktor Jacobian pada Tiap Sistem Koordinat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti formal Jacobian untuk peta umum; penurunan dibatasi pada tiga sistem koordinat baku.</p>

<p><strong>Catatan:</strong> Bab ini merangkum faktor pengali luas dan volume khas tiap perubahan koordinat beserta asalnya.</p>

  <details>
  <summary><h3>A. Jacobian sebagai determinan turunan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Jacobian peta koordinat, lalu menafsirkan nilainya sebagai pengubah luas atau volume.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks turunan parsial peta</li>
    <li>Determinan bernilai mutlak sebagai faktor</li>
    <li>Contoh peta x = 2u, y = 3v</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jacobian adalah determinan matriks turunan parsial peta koordinat. Nilai mutlaknya menyatakan berapa kali luas atau volume berubah oleh peta itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun matriks turunan parsialnya, lalu hitung determinannya, kemudian ambil nilai mutlaknya, misalnya peta x = 2u dan y = 3v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta x = 2u dan y = 3v memiliki Jacobian 6 sehingga luasnya membesar 6 kali. Latihan: hitung nilai mutlak Jacobian peta x = u + v dan y = u − v. Kunci: det [[1, 1], [1, −1]] = −2, sehingga |J| = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas Jacobian yang nol di sebagian wilayah; titik seperti itu dikecualikan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai determinan Buku 01 Bab 8 dan turunan parsial Buku 16 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Jacobian bertanda lalu melaporkan luas negatif, padahal luas selalu positif.</p>

  </details>

  <details>
  <summary><h3>B. Faktor r pada koordinat kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan faktor r pada koordinat kutub, lalu memeriksanya lewat luas juring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks turunan peta kutub</li>
    <li>Determinan r cos² θ + r sin² θ</li>
    <li>Contoh luas cakram satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial peta kutub menghasilkan determinan r cos² θ + r sin² θ yang mengecil menjadi r. Faktor itu sama dengan hasil pembacaan luas juring kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun matriks turunannya dan hitung determinan ∂(x, y)/∂(r, θ) = det [[cos θ, −r sin θ], [sin θ, r cos θ]] = r(cos² θ + sin² θ) = r, lalu periksa dengan luas juring, misalnya cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta elips x = 2r cos θ, y = 3r sin θ memiliki determinan Jacobian det [[2 cos θ, −2r sin θ], [3 sin θ, 3r cos θ]] = 6r, sehingga luas x²/4 + y²/9 ≤ 1 adalah ∫₀²π∫₀¹ 6r dr dθ = 6π. Latihan: hitung determinan Jacobian peta kutub baku x = r cos θ, y = r sin θ. Kunci: det [[cos θ, −r sin θ], [sin θ, r cos θ]] = r(cos² θ + sin² θ) = r.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koordinat kutub yang pusatnya bergeser; bentuknya memakai penggantian peubah umum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan unsur luas Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan determinan menjadi r tanpa memakai identitas Pythagoras, sehingga tandanya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Faktor r pada koordinat silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan faktor silinder, lalu menjelaskan mengapa z tidak menambah faktor baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks turunan berukuran tiga</li>
    <li>Faktor r dari bagian kutub</li>
    <li>Contoh volume tabung satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jacobian koordinat silinder sama dengan Jacobian kutub karena peubah z tidak berubah. Karena itu unsur volumenya menjadi r dz dr dθ tanpa faktor tambahan dari z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun matriks turunannya berukuran 3×3 dan hitung determinan ∂(x, y, z)/∂(r, θ, z) = r(cos² θ + sin² θ)·1 = r, lalu periksa bahwa z tidak menambah faktor baru pada unsur volume r dz dr dθ, misalnya tabung berjari-jari 1 dan tinggi 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: determinan matriks turunan 3×3 untuk x = r cos θ, y = r sin θ, z = z bernilai r(cos² θ + sin² θ)·1 = r. Latihan: hitung Jacobian peta silinder berskala x = 2r cos θ, y = 2r sin θ, z = 3z. Kunci: det = 4r·3 = 12r.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koordinat silinder yang sumbunya bergeser; bentuknya memakai penggantian peubah umum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan unsur volume Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan faktor z pada unsur volume, sehingga volumenya bergantung pada ketinggian secara kuadratik.</p>

  </details>

  <details>
  <summary><h3>D. Faktor ρ² sin φ pada koordinat bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan faktor bola, lalu menjelaskan asal kedua bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks turunan berukuran tiga</li>
    <li>Faktor ρ² dari dua sisi baji</li>
    <li>Contoh bola satuan bervolume 4π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jacobian koordinat bola bernilai ρ² sin φ. Faktor ρ² muncul dari dua sisi baji yang keduanya sebanding jari-jari, sedangkan sin φ muncul dari lingkaran lintang yang mengecil mendekati kutub.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun matriks turunannya berukuran 3×3 dan hitung determinan ∂(x, y, z)/∂(ρ, φ, θ) = ρ² sin φ, lalu periksa hasilnya pada unsur volume ρ² sin φ dρ dφ dθ dengan volume bola, misalnya bola satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: determinan 3×3 peta bola x = ρ sin φ cos θ, y = ρ sin φ sin θ, z = ρ cos φ adalah ρ² sin φ, yang di titik (ρ, θ, φ) = (2, 0, π/6) bernilai 2² sin(π/6) = 2. Latihan: hitung nilai faktor Jacobian bola pada titik (ρ, θ, φ) = (3, π/4, π/3). Kunci: dengan konvensi (ρ, θ, φ) sehingga φ = π/3, ρ² sin φ = 3² sin(π/3) = 9√3/2 ≈ 7,794.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan determinan baris demi baris; hasilnya diperiksa lewat volume bola.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan unsur volume Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan sin φ, sehingga volume bola satuan menjadi 2π²/3 yang salah.</p>

  </details>

  <details>
  <summary><h3>E. Faktor balik dan pemeriksaan hasil kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai faktor balik, lalu memeriksa hasil kali kedua Jacobian sama dengan satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan Jacobian peta dan peta baliknya</li>
    <li>Pemeriksaan pada koordinat kutub</li>
    <li>Contoh Jacobian balik 1/r</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jacobian peta balik sama dengan kebalikan Jacobian peta asalnya. Hasil kali keduanya sama dengan satu, dan sifat itu dipakai sebagai pemeriksa cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung Jacobian peta asalnya, lalu hitung peta baliknya, kemudian kalikan keduanya, misalnya koordinat kutub memberi r dan 1/r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jacobian kutub r dan Jacobian baliknya 1/r berhasil kali 1 sehingga keduanya konsisten. Latihan: periksa hasil kali Jacobian peta x = 2u, y = 3v dengan baliknya u = x/2, v = y/3. Kunci: J_maju = 6 dan J_balik = 1/6, hasil kalinya 6·(1/6) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peta yang Jacobiannya nol; bentuk itu tidak memiliki peta balik di titik tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan peta balik Buku 02 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan Jacobian peta dengan dirinya sendiri, sehingga pemeriksaannya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: Jacobian yang bergantung peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani Jacobian bergantung peubah, lalu menjelaskan mengapa faktor itu tidak boleh dikeluarkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor r dan ρ² sin φ yang bergantung peubah</li>
    <li>Akibat mengeluarkannya dari integral</li>
    <li>Contoh cakram berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Jacobian pada kutub dan bola bergantung pada peubah integrasi. Karena itu faktor itu tidak boleh dikeluarkan dari integral seperti konstanta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ketergantungan faktornya, lalu letakkan di dalam integral, kemudian evaluasi bersamanya, misalnya cakram berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas cakram berjari-jari 2 bernilai ∫₀²π∫₀² r dr dθ = 4π, bukan 8π (kekeliruan mengeluarkan r = 2 sebagai konstanta pada ∫₀²π∫₀² 2 dr dθ). Latihan: hitung ∫₀²π∫₀³ r dr dθ dengan benar versus kekeliruan mengeluarkan r sebagai konstanta 3. Kunci: benar: 2π·(9/2) = 9π; keliru jika r dikeluarkan sebagai 3: 3·2π·3 = 18π (dua kali lipat).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas faktor yang hanya bergantung sudut; bentuknya tetap di dalam integral.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sampai E dan menutup rangkaian faktor Jacobian. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.9; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor r sebagai konstanta batas R, sehingga luas cakramnya menjadi dua kali lipat nilai sebenarnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Luas dan Volume pada Simetri Radial</h2></summary>

<p><strong>Batas bab:</strong> Tanpa momen inersia dan tanpa pusat massa; kedua besaran itu tetap di Buku 19.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan luas dan volume benda bermassa simetris yang sulit dievaluasi secara kartesius.</p>

  <details>
  <summary><h3>A. Luas daerah kutub yang rumit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas daerah kutub yang rumit, lalu memilih batas sudut yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva dengan beberapa daun</li>
    <li>Batas sudut satu daun</li>
    <li>Contoh mawar r = 3 cos 3θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas daerah kutub yang rumit dihitung per daun dengan batas sudut yang sesuai. Batas satu daun ditentukan oleh titik tempat jari-jarinya kembali nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas satu daunnya, lalu integralkan setengah r², kemudian kalikan banyaknya daun, misalnya mawar r = 3 cos 3θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mawar r = 3 cos 3θ berdaun tiga memiliki luas total ½∫₀^π 9 cos²(3θ) dθ = 9π/4. Latihan: hitung luas satu daun mawar r = 2 sin 2θ. Kunci: satu daun pada 0 ≤ θ ≤ π/2 berluas ½∫₀^{π/2} 4 sin²(2θ) dθ = π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva yang daunnya saling menutup; bentuknya dihitung per daun yang terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai luas daerah Bab 2 dan identitas sudut ganda Buku 02 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan sepanjang 2π untuk seluruh daun, sehingga sebagian daun terhitung dua kali.</p>

  </details>

  <details>
  <summary><h3>B. Volume benda putar radial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume benda putar radial, lalu memeriksanya dengan rumus cakram.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas r dan z pada koordinat silinder</li>
    <li>Pembandingan dengan metode cakram Buku 13</li>
    <li>Contoh benda antara z = 2r² dan z = 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume benda putar terhadap sumbu z dihitung dalam koordinat silinder dengan batas z dari permukaan bawah ke atas. Hasilnya diperiksa dengan metode cakram dari Buku 13.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batas z dan r, lalu integralkan, kemudian periksa dengan metode cakram, misalnya benda antara z = 2r² dan z = 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda antara z = 2r² dan z = 8 (0 ≤ r ≤ 2) bervolume 2π∫₀² r(8 − 2r²) dr = 16π, sama dengan metode cakram π∫₀⁸ (z/2) dz = 16π. Latihan: hitung volume benda antara z = 1 + r² dan z = 5 dengan kedua cara. Kunci: cara silinder 2π∫₀² r(4 − r²) dr = 8π; cara cakram π∫₁⁵ (z − 1) dz = 8π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas benda putar terhadap sumbu mendatar; bentuknya memerlukan pergeseran sumbu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 6 dan volume cakram Buku 13 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas z dari 0 pada benda yang bagian bawahnya dibatasi paraboloid.</p>

  </details>

  <details>
  <summary><h3>C. Volume irisan bola dengan bidang dan kerucut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume irisan bola, lalu memilih batas φ yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Irisan oleh bidang z = a</li>
    <li>Irisan oleh kerucut φ = α</li>
    <li>Contoh tutup bola di atas z = 1 pada bola berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Irisan bola oleh bidang datar menghasilkan tutup bola dengan batas ρ yang bergantung φ. Irisan oleh kerucut justru memakai batas φ tetap sehingga lebih sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bentuk irisannya, lalu pilih batas yang sesuai, kemudian integralkan, misalnya tutup bola di atas z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tutup bola berjari-jari 2 di atas bidang z = 1 memiliki volume 5π/3. Latihan: hitung volume tutup bola berjari-jari 3 di atas z = 1. Kunci: V = ∫₀²π∫₀^{arccos(1/3)}∫_{sec φ}³ ρ² sin φ dρ dφ dθ = 28π/3 (sama dengan πh²(3R − h)/3 untuk h = 2, R = 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas irisan oleh bidang miring; bentuknya memerlukan penggantian peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 8 dan Subbab A sampai C. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas ρ konstan pada tutup bola, sehingga irisannya dihitung sebagai belahan penuh.</p>

  </details>

  <details>
  <summary><h3>D. Luas dan volume cincin serta tabung berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas dan volume benda berlubang, lalu menyatakan batas r bawahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cincin dengan batas r bawah positif</li>
    <li>Tabung berlubang dengan dua jari-jari</li>
    <li>Contoh cincin 1 ≤ r ≤ 3 berketebalan 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Benda berlubang bersimetri radial memakai batas r bawah positif. Batas itu menyatakan jari-jari lubangnya, bukan nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jari-jari lubangnya, lalu susun batas r-nya, kemudian integralkan, misalnya cincin 1 ≤ r ≤ 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin 1 ≤ r ≤ 3 dengan ketebalan 2 memiliki volume 16π. Latihan: hitung volume tabung berlubang dengan jari-jari dalam 2, jari-jari luar 4, dan tinggi 3. Kunci: ∫₀²π∫₂⁴∫₀³ r dz dr dθ = 2π·[(16 − 4)/2]·3 = 36π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lubang yang tidak berpusat di sumbu z; bentuknya memerlukan pergeseran koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas r dari nol pada benda berlubang, sehingga lubangnya ikut terhitung.</p>

  </details>

  <details>
  <summary><h3>E. Pemeriksaan hasil dengan rumus bangun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil dengan rumus bangun, lalu menjelaskan selisih yang muncul pada irisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dengan bola, kerucut, dan tabung</li>
    <li>Pemeriksaan pada kasus batas</li>
    <li>Contoh tutup bola 5π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil luas dan volume diperiksa dengan rumus bangun yang sesuai. Pada irisan, pembandingnya adalah bagian bangun yang terpotong, bukan bangun penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pembandingnya, lalu hitung dengan rumusnya, kemudian bandingkan hasilnya, misalnya tutup bola bervolume 5π/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tutup bola 5π/3 lebih kecil daripada volume setengah bola berjari-jari 2 sebesar 16π/3. Latihan: periksa apakah volume irisan φ = π/3 pada bola berjari-jari 4 lebih kecil dari setengah bolanya. Kunci: ya, (128π/3)(1 − 1/2) = 64π/3 ≈ 67,02 &lt; 128π/3 ≈ 134,04 (tepat separuh volume setengah bola).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bangun tanpa rumus dasar; pemeriksaan memakai taksiran selang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan taksiran Buku 19 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan irisan dengan bangun penuh, sehingga hasil yang benar tampak salah.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: simetri yang hanya berlaku sebagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani wilayah yang hanya sebagian bersimetri radial, lalu menyesuaikan batas sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seperempat dan setengah cakram</li>
    <li>Selang sudut yang terbatas</li>
    <li>Contoh seperempat cincin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah yang hanya sebagian bersimetri radial tetap dapat dihitung dalam koordinat kutub dengan selang sudut terbatas. Batas jari-jarinya tidak berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bagian bidang yang ditempati, lalu susun selang sudutnya, kemudian integralkan, misalnya seperempat cincin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seperempat cincin 1 ≤ r ≤ 3 pada kuadran pertama memiliki volume 4π untuk ketebalan 2. Latihan: hitung luas seperempat cakram berjari-jari 2. Kunci: ∫₀^{π/2}∫₀² r dr dθ = (π/2)·2 = π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang terbelah dua kuadran; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian aplikasi radial. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selang sudut penuh pada seperempat wilayah, sehingga hasilnya empat kali lipat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan Umum Konversi, Batas, dan Tanda Koordinat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan galat pembulatan; bab ini dibatasi pada kekeliruan struktur konversi dan batas.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti lupa faktor Jacobian dan tertukarnya selang sudut.</p>

  <details>
  <summary><h3>A. Lupa faktor Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kelalaian faktor Jacobian, lalu memperbaikinya lewat pemeriksaan nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala hasil menyimpang dari rumus bangun baku</li>
    <li>Pemeriksaan dengan rumus bangun yang sudah dikenal</li>
    <li>Contoh cakram berjari-jari 1/2 bernilai π bukan π/4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelalaian faktor Jacobian membuat hasil integral menyimpang dari rumus bangun yang dikenal dan menyalahi dimensi luas atau volume. Gejalanya langsung terlihat bila wilayahnya berupa cakram atau bola.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa unsur luas atau volumenya, lalu bandingkan hasilnya dengan rumus bangun, kemudian tambahkan faktornya, misalnya cakram berjari-jari 1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cakram berjari-jari 1/2 (luas π/4), integral ∫₀²π∫₀^{1/2} dr dθ tanpa faktor r memberi π (empat kali nilai sebenarnya). Latihan: perbaiki hasil keliru 2π²/3 jika lupa sin φ pada integral volume bola satuan. Kunci: dengan faktor ρ² sin φ yang lengkap, ∫₀²π∫₀^π∫₀¹ ρ² sin φ dρ dφ dθ = 4π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas faktor yang hanya berlaku pada sebagian wilayah; faktor selalu dikalikan pada seluruh integral.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 12 dan pemeriksaan Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan faktor Jacobian sebagai suku tambahan, bukan sebagai pengali unsur luas.</p>

  </details>

  <details>
  <summary><h3>B. Selang sudut yang tertukar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali selang sudut tertukar, lalu memperbaikinya dengan melihat kuadran wilayahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala hasil negatif atau terlalu besar</li>
    <li>Pemeriksaan kuadran wilayah</li>
    <li>Contoh daerah kuadran kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang sudut yang tertukar menghasilkan luas negatif atau wilayah yang salah. Kuadran wilayahnya menjadi patokan untuk memperbaiki selang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kuadran wilayahnya, lalu bandingkan dengan selang yang dipakai, kemudian perbaiki, misalnya daerah kuadran kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah kuadran kedua memakai selang π/2 ≤ θ ≤ π, bukan 0 ≤ θ ≤ π/2. Latihan: perbaiki selang θ untuk daerah kuadran keempat. Kunci: 3π/2 ≤ θ ≤ 2π (atau −π/2 ≤ θ ≤ 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sudut di luar selang 0 sampai 2π; sudut selalu dinyatakan dalam selang itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 1 dan Subbab A Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selang 0 sampai 2π untuk semua wilayah, sehingga daerah di luar wilayahnya ikut terhitung.</p>

  </details>

  <details>
  <summary><h3>C. Menukar kolatitud dengan azimut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kolatitud dari azimut, lalu memperbaiki batas yang tertukar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolatitud diukur dari sumbu z</li>
    <li>Azimut diukur pada bidang xy</li>
    <li>Contoh titik (2, 0, π/2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolatitud diukur dari sumbu z positif, sedangkan azimut diukur pada bidang xy. Menukar keduanya memindahkan titik ke kedudukan yang sama sekali berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sumbu acuan tiap sudut, lalu cocokkan dengan nilainya, kemudian perbaiki penulisannya, misalnya titik (2, 0, π/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik bola (2, 0, π/2) berada pada bidang xy, sedangkan (2, π/2, 0) berada pada sumbu z. Latihan: tentukan letak titik bola (3, π/2, π/2). Kunci: x = 0, y = 3 sin(π/2) sin(π/2) = 3, z = 0, yaitu di (0, 3, 0) pada sumbu y positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penamaan sudut pada buku lain; penamaan di sini tetap θ untuk azimut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A Bab 7 dan Subbab E Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sudut dari bidang xy sebagai kolatitud, sehingga ketinggian titiknya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Batas r yang bernilai negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi batas r negatif, lalu mempersempit selang sudutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala batas r negatif di sebagian selang</li>
    <li>Penyempitan selang sudut</li>
    <li>Contoh batas r = 2 cos θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas r yang bernilai negatif pada sebagian selang menandakan selang sudutnya terlalu lebar. Jari-jari kutub tidak boleh negatif pada batas integral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda batas r-nya, lalu cari selang yang membuatnya tak negatif, kemudian persempit selangnya, misalnya 2 cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas r = 2 cos θ hanya tak negatif pada −π/2 ≤ θ ≤ π/2 sehingga selang lain harus dibuang. Latihan: tentukan selang sudut tempat r = 1 + 2 cos θ tak negatif. Kunci: cos θ ≥ −1/2 berlaku pada −2π/3 ≤ θ ≤ 2π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang berubah tanda tanpa mengubah bentuk kurvanya; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D Bab 10 dan Subbab B Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan batas r negatif lalu melaporkan luas negatif sebagai hasil akhir.</p>

  </details>

  <details>
  <summary><h3>E. Integran yang masih memuat peubah kartesius</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali integran yang belum dikonversi, lalu melengkapinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala hasil yang bergantung x atau y</li>
    <li>Pemeriksaan peubah pada integran dan batas</li>
    <li>Contoh integran x y pada koordinat kutub</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran yang masih memuat x atau y menandakan konversinya belum selesai. Hal yang sama berlaku pada batas yang seharusnya sudah berbentuk r, θ, atau φ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa peubah pada integrannya, lalu periksa batasnya, kemudian lengkapi konversinya, misalnya integran x y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x y pada koordinat kutub menjadi r² cos θ sin θ. Latihan: ubah integran x + y pada koordinat kutub beserta unsur luasnya. Kunci: (r cos θ + r sin θ) r dr dθ = r²(cos θ + sin θ) dr dθ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang sengaja ditulis campuran; bentuk seperti itu tidak dipakai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 3 dan Subbab B Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peubah kartesius pada batas, sehingga integralnya tidak dapat dievaluasi.</p>

  </details>

  <details>
  <summary><h3>F. Menyimpulkan hasil tanpa taksiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil dengan taksiran, lalu menolak hasil di luar selangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Taksiran dari luas atau volume bangun pembanding</li>
    <li>Pemeriksaan satuan hasil</li>
    <li>Contoh volume tabung 12π</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil konversi sebaiknya diperiksa dengan taksiran dari bangun pembanding dan satuannya. Hasil di luar selang taksiran pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pembandingnya, lalu hitung taksirannya, kemudian bandingkan hasilnya, misalnya tabung bervolume 12π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume tabung 12π masuk akal karena sama dengan π(2²)(3). Latihan: periksa apakah hasil 60 masuk akal untuk volume tabung berjari-jari 2 dan tinggi 3. Kunci: tidak masuk akal karena volume eksaknya 12π ≈ 37,70, sehingga 60 melampaui nilai sebenarnya lebih dari 50%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; taksiran dipakai sebagai penyaring kekeliruan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian kesalahan konversi. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban akhir tanpa pemeriksaan taksiran maupun satuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Terpadu Koordinat Kutub</h2></summary>

<p><strong>Batas bab:</strong> Tanpa koordinat silinder dan bola; latihan ruang ada pada Bab 16.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan konversi kurva, luas, dan integral lipat kutub dalam satu rangkaian latihan.</p>

  <details>
  <summary><h3>A. Latihan konversi titik dan persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan konversi, lalu memeriksanya dengan titik pada sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi titik dua arah</li>
    <li>Konversi persamaan garis dan lingkaran</li>
    <li>Contoh titik (−1, √3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan konversi mencakup titik dan persamaan sekaligus. Hasilnya diperiksa dengan titik pada sumbu yang nilainya sudah jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah titiknya, lalu ubah persamaannya, kemudian periksa pada titik sumbu, misalnya titik (−1, √3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (−1, √3) memiliki r = 2 dan θ = 2π/3 sehingga pasangan kutubnya (2, 2π/3). Latihan: ubah titik (2, −2) ke koordinat kutub dengan r > 0 dan 0 ≤ θ < 2π. Kunci: r = √(4 + 4) = 2√2 dan titik di kuadran IV memberi θ = 7π/4, yaitu (2√2, 7π/4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan wakil sudut di luar selang utama; satu wakil dipakai pada setiap jawaban.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai konversi Bab 1 dan sudut istimewa Buku 02 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kuadran dari tanda x dan y secara terbalik, sehingga sudutnya bercermin.</p>

  </details>

  <details>
  <summary><h3>B. Latihan luas daerah kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan luas daerah kutub, lalu memeriksanya dengan taksiran bangun pembanding.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas satu kurva dan luas antara dua kurva</li>
    <li>Pemeriksaan dengan luas lingkaran pembanding</li>
    <li>Contoh daerah di dalam r = 2 sin θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan luas ditutup dengan pemeriksaan terhadap luas bangun pembanding. Hasil yang melebihi lingkaran pemuatnya pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas sudutnya, lalu integralkan setengah r², kemudian bandingkan dengan bangun pembanding, misalnya r = 2 sin θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daerah di dalam r = 2 sin θ memiliki luas π, sama dengan lingkaran berjari-jari 1. Latihan: hitung luas daerah di dalam r = 4 sin θ. Kunci: ½∫₀^π 16 sin² θ dθ = 4π (lingkaran berjari-jari 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah yang batasnya berganti kurva; bentuk itu dipecah lebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai luas daerah Bab 2 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan r² tanpa faktor setengah, sehingga luasnya dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>C. Latihan integral lipat kutub</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan integral lipat kutub, lalu memilih urutan batas yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas r yang bergantung sudut</li>
    <li>Integran radial dan sudut</li>
    <li>Contoh integran r² sin θ pada setengah cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan integral lipat menuntut penulisan batas dan konversi integran sekaligus. Urutan baku dr dθ dipakai bila batas r bergantung sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah integrannya, lalu susun batasnya, kemudian evaluasi berurutan, misalnya r² sin θ pada setengah cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran r² sin θ pada setengah cakram y ≥ 0 berjari-jari 1 bernilai ∫₀^π∫₀¹ (r² sin θ) r dr dθ = (2)(1/4) = 1/2. Latihan: hitung integran r³ pada setengah cakram yang sama. Kunci: ∫₀^π∫₀¹ r³·r dr dθ = π·(1/5) = π/5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas integran yang memerlukan substitusi sudut; bentuknya jarang muncul pada latihan kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral lipat kutub Bab 3 dan Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan batas θ lebih dahulu padahal batas r bergantung sudut, sehingga integralnya tidak dapat dievaluasi.</p>

  </details>

  <details>
  <summary><h3>D. Latihan kurva kutub dan konik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan kurva kutub, lalu mengenali jenis koniknya dari eksentrisitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan jenis konik</li>
    <li>Penentuan titik puncak</li>
    <li>Contoh r = 8/(2 + 2 cos θ)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan kurva kutub mencakup pengenalan jenis konik dan penentuan titik puncaknya. Jenis konik dibaca setelah penyebut dijadikan berkonstanta 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama jadikan penyebutnya berkonstanta 1, lalu baca eksentrisitasnya, kemudian tentukan jenis dan titik puncaknya, misalnya r = 8/(2 + 2 cos θ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: r = 8/(2 + 2 cos θ) menjadi r = 4/(1 + cos θ) yang berupa parabola dengan e = 1. Latihan: tentukan jenis konik r = 6/(3 − cos θ). Kunci: r = 2/(1 − (1/3) cos θ) memiliki e = 1/3 < 1, sehingga berupa elips.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konik yang berpusat di luar sumbu utama; bentuknya tidak muncul pada latihan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai konik kutub Bab 4 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.6; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca eksentrisitas langsung dari penyebut yang belum berkonstanta 1.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil latihan kutub, lalu menolak jawaban yang gagal diperiksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan tanda dan satuan</li>
    <li>Perbandingan dengan taksiran bangun</li>
    <li>Contoh luas π untuk r = 2 sin θ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban latihan kutub diperiksa tandanya, satuannya, dan taksirannya. Jawaban yang gagal salah satu pemeriksaan diperbaiki, bukan dipertahankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tandanya, lalu periksa satuannya, kemudian bandingkan dengan taksiran, misalnya luas π untuk r = 2 sin θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas π masuk akal untuk r = 2 sin θ karena kurvanya berupa lingkaran berjari-jari 1. Latihan: periksa apakah hasil 2π masuk akal untuk r = 2 sin θ. Kunci: tidak, karena jari-jarinya 1 sehingga luas eksak hanya π; nilai 2π terjadi jika lupa membagi dua pada rumus ½∫ r² dθ atau mengintegralkan pada 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan kutub. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §1.4; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima luas negatif sebagai hasil akhir karena langkah integralnya dianggap benar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu Koordinat Silinder dan Bola</h2></summary>

<p><strong>Batas bab:</strong> Tanpa perubahan peubah umum; latihan dibatasi pada dua sistem baku ini.</p>

<p><strong>Catatan:</strong> Bab ini melatih konversi dan penilaian integral tiga peubah pada dua sistem koordinat ruang.</p>

  <details>
  <summary><h3>A. Latihan konversi titik ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan konversi titik ruang, lalu memeriksanya pada titik sumbu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi kartesius ke silinder dan bola</li>
    <li>Pemeriksaan pada titik sumbu koordinat</li>
    <li>Contoh titik (1, 1, √2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan konversi titik ruang mencakup dua sistem sekaligus. Hasilnya diperiksa pada titik sumbu yang sudutnya istimewa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung jari-jari atau jaraknya, lalu tentukan sudutnya, kemudian susun pasangannya, misalnya titik (1, 1, √2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (1, 1, √2) memiliki koordinat silinder (√2, π/4, √2) dan koordinat bola (2, π/4, π/4). Latihan: ubah titik (0, 2, 0) ke kedua sistem itu. Kunci: silinder (2, π/2, 0) dan bola (2, π/2, π/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik dengan sudut bukan istimewa; latihan memakai sudut istimewa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5 dan Bab 7 serta Subbab E Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar azimut dengan kolatitud pada koordinat bola, sehingga pasangannya salah urutan.</p>

  </details>

  <details>
  <summary><h3>B. Latihan konversi persamaan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan ruang, lalu mengenali bentuk permukaannya pada tiap sistem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan tabung, kerucut, dan bola</li>
    <li>Pengenalan bentuk permukaan</li>
    <li>Contoh z = √(x² + y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan konversi persamaan menuntut pengenalan bentuk permukaan setelah penggantian. Bentuk yang paling sederhana menunjukkan sistem koordinat yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti peubahnya, lalu sederhanakan, kemudian kenali bentuk permukaannya, misalnya z = √(x² + y²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = √(x² + y²) menjadi z = r pada silinder dan φ = π/4 pada bola. Latihan: ubah x² + y² + z² = 9 ke kedua sistem. Kunci: silinder r² + z² = 9 dan bola ρ = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang sumbunya bergeser; bentuknya memerlukan pergeseran koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 5 dan Subbab C Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah kerucut menjadi φ tetap tanpa memeriksa kemiringannya, sehingga sudutnya salah.</p>

  </details>

  <details>
  <summary><h3>C. Latihan volume dengan koordinat silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume dengan koordinat silinder, lalu memeriksanya dengan rumus bangun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas z dari permukaan lengkung</li>
    <li>Batas r dari alas benda</li>
    <li>Contoh benda antara z = 3r² dan z = 12</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan volume silinder memakai batas z dari permukaan lengkung ke batas atasnya. Hasilnya diperiksa dengan rumus bangun yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batas z-nya, lalu susun batas r, kemudian periksa hasilnya, misalnya benda antara z = 3r² dan z = 12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda antara z = 3r² dan z = 12 (0 ≤ r ≤ 2) memiliki volume 2π∫₀² r(12 − 3r²) dr = 24π. Latihan: hitung volume benda antara z = r² dan z = 16. Kunci: perpotongan r² = 16 memberi r = 4, sehingga ∫₀²π∫₀⁴∫_{r²}^{16} r dz dr dθ = 2π∫₀⁴ (16r − r³) dr = 2π(128 − 64) = 128π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas alas yang bukan cakram; bentuk itu memakai batas r yang bergantung sudut.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral silinder Bab 6 dan volume Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas r sampai 16, padahal batas itu berasal dari z = 16 dan harus diakar menjadi r = 4.</p>

  </details>

  <details>
  <summary><h3>D. Latihan volume dengan koordinat bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume dengan koordinat bola, lalu memeriksanya dengan rumus bola dan kerucut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ρ dan φ pada irisan</li>
    <li>Pemeriksaan dengan rumus bangun</li>
    <li>Contoh irisan bola di dalam kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan volume bola memakai batas ρ dan φ yang berasal dari permukaan pembatasnya. Hasilnya diperiksa terhadap volume bola dan kerucut yang memuatnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas φ-nya, lalu susun batas ρ, kemudian periksa hasilnya, misalnya irisan bola di dalam kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: irisan bola berjari-jari 1 di dalam kerucut φ = π/4 memiliki volume (2π/3)(1 − √2/2) ≈ 0,61. Latihan: hitung irisan yang sama untuk kerucut φ = π/3. Kunci: (2π/3)(1 − cos(π/3)) = (2π/3)(1/2) = π/3 ≈ 1,047.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas irisan oleh bidang datar; bentuknya memakai batas ρ yang bergantung φ.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai integral bola Bab 8 dan volume Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai batas φ penuh pada kerucut, sehingga volumenya berubah menjadi belahan bola.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemeriksaan hasil ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil latihan ruang, lalu menolak volume yang melebihi bangun pemuatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dengan bangun pemuat</li>
    <li>Pemeriksaan satuan volume</li>
    <li>Contoh volume 81π/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hasil volume diperiksa dengan bangun pemuatnya dan satuannya. Volume yang melebihi bangun pemuatnya pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan bangun pemuatnya, lalu bandingkan hasilnya, kemudian periksa satuannya, misalnya volume 81π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume 81π/2 ≈ 127,23 terletak di antara kerucut bervolume 27π ≈ 84,82 dan tabung bervolume 81π ≈ 254,47. Latihan: periksa apakah hasil 300 masuk akal untuk benda antara z = r² dan z = 9. Kunci: tidak masuk akal karena melampaui volume tabung pemuatnya (81π ≈ 254,47).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; pemeriksaan bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan D serta taksiran Buku 19 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima volume yang melebihi tabung pemuatnya karena langkah integralnya rapi.</p>

  </details>

  <details>
  <summary><h3>F. Latihan pemilihan sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sistem untuk latihan campuran, lalu menuliskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan bentuk wilayah lebih dahulu</li>
    <li>Alasan pemilihan sistem</li>
    <li>Contoh tiga soal dengan sistem berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pemilihan sistem menuntut alasan tertulis sebelum perhitungan. Alasan itu menyebut bentuk wilayah dan bentuk integrannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk wilayahnya, lalu pilih sistemnya, kemudian tuliskan alasannya, misalnya tiga soal dengan sistem berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabung memilih silinder, bola memilih bola, dan balok tetap kartesius. Latihan: pilih sistem koordinat untuk kerucut terpancung pejal dengan jari-jari alas 3 di z = 0 dan jari-jari atas 1 di z = 4 (permukaan samping r = 3 − z/2) dan tuliskan batasnya. Kunci: koordinat silinder dengan 0 ≤ θ ≤ 2π, 0 ≤ z ≤ 4, dan 0 ≤ r ≤ 3 − z/2 (atau batas z tergantung r).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang sama kuat pada dua sistem; pilihan jatuh pada batas yang lebih sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai peta pemilihan Bab 11 dan Subbab A sampai E. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sistem tanpa menuliskan alasannya, sehingga kekeliruan pilihan tidak terlihat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Estimasi dan Verifikasi Hasil pada Koordinat Khusus</h2></summary>

<p><strong>Batas bab:</strong> Tanpa taksiran galat yang ketat; verifikasi memakai nilai eksak kasus khusus dan taksiran selang.</p>

<p><strong>Catatan:</strong> Bab ini memeriksa hasil konversi terhadap kasus sederhana yang nilainya sudah diketahui.</p>

  <details>
  <summary><h3>A. Verifikasi melalui kasus khusus eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil melalui kasus khusus eksak, lalu menyebutkan kasus yang dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus cakram dan bola baku</li>
    <li>Pemeriksaan pada jari-jari satu</li>
    <li>Contoh volume bola satuan 4π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rumus konversi diuji pada kasus yang nilainya sudah diketahui, misalnya cakram satuan dan bola satuan. Hasil yang menyimpang dari nilai itu menandakan rumusnya salah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih kasus eksaknya, lalu hitung dengan rumus yang dipakai, kemudian bandingkan hasilnya, misalnya bola satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus ∫₀²π∫₀^π∫₀¹ ρ² sin φ dρ dφ dθ memberi 4π/3, sesuai volume bola satuan. Latihan: uji rumus silinder pada tabung berjari-jari 1 dan tinggi 1. Kunci: ∫₀²π∫₀¹∫₀¹ r dz dr dθ = 2π·(1/2)·1 = π, cocok dengan πR²h.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus khusus dengan jari-jari pecahan; kasus uji memakai jari-jari satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 dan Bab 12 serta volume bola Buku 15 Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji rumus pada bangun yang rumusnya juga belum diketahui, sehingga pemeriksaannya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi melalui simetri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai simetri sebagai pemeriksa, lalu menjelaskan hasil yang seharusnya bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integran ganjil pada wilayah simetris</li>
    <li>Suku yang langsung hilang</li>
    <li>Contoh integran x pada bola satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integran ganjil pada wilayah yang simetris memberi hasil nol, sehingga hasil bukan nol menandakan kekeliruan. Pemeriksaan ini cepat dan tidak memerlukan perhitungan ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa simetri wilayahnya, lalu periksa kegenapan integrannya, kemudian simpulkan hasilnya, misalnya integran x pada bola satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integran x pada bola satuan bernilai nol karena fungsi ganjil terhadap x pada domain simetris. Latihan: periksa nilai integral y z pada bola satuan. Kunci: bernilai 0 karena integran ganjil terhadap y (dan juga terhadap z) pada domain simetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri terhadap bidang miring; pemeriksaan memakai bidang koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai simetri Buku 19 Bab 6 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil bukan nol pada integran ganjil karena langkah integralnya panjang.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi melalui skala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai perubahan skala sebagai pemeriksa, lalu menjelaskan pertumbuhan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penskalaan jari-jari dan pengaruhnya</li>
    <li>Hasil yang tumbuh sesuai pangkat dimensi</li>
    <li>Contoh luas dan volume pada jari-jari dua kali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil luas tumbuh sebanding kuadrat skala, sedangkan volume tumbuh sebanding pangkat tiga. Pertumbuhan yang tidak sesuai menunjukkan faktor Jacobian atau batas yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gandakan jari-jarinya, lalu hitung hasil barunya, kemudian bandingkan dengan hasil semula, misalnya cakram berjari-jari 2 dan 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram berjari-jari 4 memiliki luas 4 kali luas cakram berjari-jari 2, yaitu 16π. Latihan: hitung faktor pertumbuhan volume bola bila jari-jarinya digandakan. Kunci: 2³ = 8 kali lipat (karena V sebanding dengan R³).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penskalaan pada arah tunggal; penskalaan di sini seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Subbab D Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pertumbuhan linear untuk luas, sehingga skalanya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi melalui taksiran selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai taksiran selang sebagai pemeriksa, lalu menolak hasil di luar selangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah dan atas dari nilai integran</li>
    <li>Perbandingan dengan bangun pemuat</li>
    <li>Contoh volume paraboloid 81π/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil diverifikasi dengan mengalikan ukuran wilayah dengan nilai integran terkecil dan terbesarnya. Hasil di luar selang itu pasti keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan batas taksirannya, lalu bandingkan hasilnya, kemudian periksa satuannya, misalnya paraboloid bervolume 81π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume 81π/2 untuk paraboloid r² ≤ z ≤ 9 terletak di antara volume kerucut (27π) dan tabung pemuatnya (81π). Latihan: periksa apakah volume 260 masuk akal untuk paraboloid r² ≤ z ≤ 9. Kunci: tidak masuk akal karena melampaui batas atas volume tabung pemuatnya (81π ≈ 254,47 &lt; 260), sedangkan nilai benarnya 81π/2 ≈ 127,23.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang ketat; taksiran bersifat kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai taksiran Buku 19 Bab 6 dan Subbab A. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil di luar selang taksiran karena langkah aljabarnya tampak rapi.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi melalui satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satuan hasil, lalu menjelaskan satuan yang seharusnya muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan unsur luas dan volume</li>
    <li>Satuan besaran turunan</li>
    <li>Contoh kepadatan kg/m³ pada volume m³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan hasil ditentukan oleh satuan integran dikali satuan unsur luas atau volume. Satuan yang tidak sesuai besaran menandakan pemakaian rumus yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan satuan integrannya, lalu kalikan dengan satuan unsur, kemudian cocokkan dengan besarannya, misalnya kepadatan kg/m³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepadatan 3 kg/m³ pada volume 4 m³ memberi massa 12 kg lewat integral bola. Latihan: tentukan satuan hasil integral fungsi kerapatan energi bersatuan J/m³ pada volume bersatuan m³. Kunci: (J/m³)·m³ = Joule (J).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan antarsistem; satuan dibiarkan dalam sistem yang dipakai soal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai satuan Buku 19 Bab 10 dan Subbab A sampai D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan hasil sebagai satuan integran saja, sehingga besarannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: verifikasi yang tidak menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali verifikasi yang tidak menyimpulkan, lalu memilih pemeriksaan tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus yang terlalu longgar</li>
    <li>Perlunya pemeriksaan kedua</li>
    <li>Contoh selang yang sangat lebar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian pemeriksaan terlalu longgar sehingga hampir semua jawaban lolos. Pada keadaan itu perlu pemeriksaan kedua yang lebih tajam, misalnya membandingkan dengan kasus eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kelebaran selangnya, lalu pilih pemeriksaan kedua, kemudian ulangi verifikasinya, misalnya selang yang sangat lebar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang antara 0 dan 100 untuk paraboloid tidak menyaring kekeliruan, sehingga perlu kasus eksak. Latihan: tentukan pemeriksaan tambahan selain taksiran selang untuk memverifikasi volume kerucut z = r (0 ≤ z ≤ 3). Kunci: bandingkan dengan rumus dasar V = (1/3)πR²h = (1/3)π(3²)(3) = 9π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyusunan baterai pemeriksaan yang lengkap; contoh dibatasi pada dua pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian verifikasi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hasilnya benar hanya karena lolos satu pemeriksaan yang longgar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Aplikasi Lintas Topik: Pemilihan Koordinat pada Wilayah Rumit</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal yang memerlukan sistem koordinat di luar empat sistem baku; pilihan dibatasi pada kartesius, kutub, silinder, dan bola.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan soal yang menuntut pemilihan sistem koordinat secara tepat dan bergantian. Paket tugas: satu domain bersimetri dengan pemilihan Jacobian yang harus dipertanggungjawabkan, disertai hasil berupa konversi batas, batas integral, dan hasil akhir.</p>

  <details>
  <summary><h3>A. Paket tugas: wilayah bersimetri dan pilihan Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan paket tugas wilayah bersimetri, lalu mempertanggungjawabkan pilihan Jacobiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan wilayah dengan ketaksamaan</li>
    <li>Alasan pemilihan sistem dan Jacobian</li>
    <li>Contoh irisan bola dan kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Paket tugas memuat wilayah, alasan pemilihan sistem, dan Jacobian yang dipakai. Pertanggungjawaban itu ditulis sebelum perhitungan dimulai, bukan sesudahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan wilayahnya, lalu pilih sistemnya dengan alasan, kemudian tentukan Jacobiannya, misalnya irisan bola dan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: irisan bola berjari-jari 3 di dalam kerucut φ = π/3 memilih koordinat bola dengan Jacobian ρ² sin φ. Latihan: pertanggungjawabkan pilihan sistem untuk tabung berjari-jari 1 (0 ≤ z ≤ 1) dengan tutup setengah bola (z ≥ 1). Kunci: bagi menjadi dua bagian: bagian tabung memakai silinder (r dz dr dθ) dan tutup setengah bola memakai bola (ρ² sin φ dρ dφ dθ) atau silinder.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang memerlukan dua sistem sekaligus dalam satu integral; bentuk itu dipecah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai peta pemilihan Bab 11 dan Jacobian Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan pilihan sistem tanpa alasan, sehingga kekeliruan pilihan tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>B. Konversi batas pada wilayah rumit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan konversi batas, lalu memastikan tidak ada peubah kartesius yang tersisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi batas bawah ke bentuk kutub atau bola</li>
    <li>Pemeriksaan peubah pada batas</li>
    <li>Contoh batas z dari r² sampai 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi batas menuntut penggantian setiap sisi wilayah ke peubah sistem baru. Batas yang masih memuat peubah lama menandakan konversinya belum lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ubah sisi bawah wilayahnya, lalu sisi atasnya, kemudian periksa peubah yang tersisa, misalnya batas z dari r² sampai 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah di atas z = x² + y² dan di bawah z = 4 berubah menjadi batas silinder r² ≤ z ≤ 4 dengan 0 ≤ r ≤ 2. Latihan: ubah batas wilayah di dalam bola x² + y² + z² = 6 dan di atas paraboloid z = x² + y² ke silinder. Kunci: perpotongan r² + z² = 6 dan z = r² memberi z = 2 (r = √2), sehingga r² ≤ z ≤ √(6 − r²), 0 ≤ r ≤ √2, dan 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang memerlukan penggantian peubah umum; bentuk itu ada pada Buku 19 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B Bab 6 dan Subbab C Bab 10. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan x dan y pada batas, sehingga integralnya tidak dapat dievaluasi.</p>

  </details>

  <details>
  <summary><h3>C. Penyusunan batas integral hasil konversi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas integral hasil konversi, lalu memeriksa banyaknya batas yang memuat peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan batas dari dalam ke luar</li>
    <li>Pemeriksaan batas luar konstan</li>
    <li>Contoh irisan bola dan kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas integral disusun dari lapis terdalam ke terluar, dengan batas terluar konstan. Jumlah batas yang masih memuat peubah dipakai menilai efisiensi susunannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun lapis terdalam, lalu lapis tengah, kemudian lapis terluar, misalnya irisan bola dan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: irisan bola ρ ≤ 3 dan kerucut φ = π/3 memakai ρ dari 0 sampai 3, φ dari 0 sampai π/3, dan θ penuh. Latihan: susun batas untuk tabung berjari-jari 1 (0 ≤ z ≤ 1) dengan tutup setengah bola di atas z = 1 (berpusat di (0, 0, 1)). Kunci: bagian tabung 0 ≤ z ≤ 1, 0 ≤ r ≤ 1, 0 ≤ θ ≤ 2π; tutup bola 1 ≤ z ≤ 1 + √(1 − r²), 0 ≤ r ≤ 1, 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan urutan yang tidak baku; urutan yang dipakai selalu ρ, φ, θ atau z, r, θ.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab E Bab 10. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan batas yang memuat peubah pada lapis terluar, sehingga hasilnya bukan bilangan.</p>

  </details>

  <details>
  <summary><h3>D. Penilaian integral dan pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai integral hasil konversi, lalu memeriksa hasilnya dengan rumus bangun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi berurutan pada batas baru</li>
    <li>Pemeriksaan dengan rumus bangun pembanding</li>
    <li>Contoh volume irisan bola dan kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral hasil konversi dinilai berurutan lalu diperiksa dengan rumus bangun pembandingnya. Hasil yang menyimpang jauh dari pembandingnya perlu dihitung ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama evaluasi lapis terdalam, lalu lapis berikutnya, kemudian periksa hasilnya, misalnya irisan bola dan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: integral ∫∫∫ ρ dV pada irisan bola ρ ≤ 3 di dalam kerucut φ = π/3 bernilai ∫₀²π∫₀^{π/3}∫₀³ ρ³ sin φ dρ dφ dθ = 2π·(1/2)·(81/4) = 81π/4 ≈ 63,62. Latihan: periksa apakah 81π/4 masuk akal dibanding batas atas 3·V_bola = 108π. Kunci: 81π/4 ≈ 63,62 jauh di bawah 108π ≈ 339,29 (sekitar 18,75% dari batas atas karena kerucut φ ≤ π/3 hanya mencakup 1/4 volume bola penuh dan integran ρ bernilai lebih kecil di dekat pusat).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas evaluasi dengan perangkat lunak; seluruh langkah dikerjakan manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C serta penyusunan batas pada Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan irisan dengan bangun penuh tanpa memeriksa bagian yang terpotong.</p>

  </details>

  <details>
  <summary><h3>E. Laporan paket tugas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan paket tugas, lalu melengkapi keempat bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah, sistem, batas, dan hasil</li>
    <li>Pemeriksaan pada setiap bagian</li>
    <li>Contoh laporan irisan bola dan kerucut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan paket tugas memuat empat bagian: wilayah, alasan pemilihan sistem, batas integral, dan hasil akhir. Keempat bagian itu diperiksa satu per satu sebelum laporan ditutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan wilayahnya, lalu alasannya, kemudian batasnya, dan terakhir hasilnya, misalnya irisan bola dan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan integral ∫∫∫ ρ dV pada irisan bola dan kerucut memuat wilayah x² + y² + z² ≤ 9, φ ≤ π/3, batas ρ dan φ, serta hasil 81π/4 ≈ 63,62. Latihan: susun ringkasan hasil volume belahan bola berongga 1 ≤ ρ ≤ 2 pada z ≥ 0. Kunci: batas bola 1 ≤ ρ ≤ 2, 0 ≤ φ ≤ π/2, dan 0 ≤ θ ≤ 2π memberi V = 2π·(1)·(8/3 − 1/3) = 14π/3 ≈ 14,66.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunan laporan dibatasi pada empat bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil akhir tanpa menyertakan alasan pemilihan sistem dan batasnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus: Memilih Sistem Koordinat untuk Wilayah Rumit</h2></summary>

<p><strong>Batas bab:</strong> Kasus dibatasi pada satu wilayah bersimetri putar terhadap sumbu z, dengan perbandingan dua sistem koordinat yang dipertanggungjawabkan.</p>

<p><strong>Catatan:</strong> Bab ini menuntun pemilihan dan evaluasi sistem koordinat terbaik pada satu masalah kompleks. Spesifikasi kasus: satu wilayah rumit dengan pemilihan sistem koordinat atau Jacobian yang dipertanggungjawabkan.</p>

  <details>
  <summary><h3>A. Membaca wilayah kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca wilayah kasus, lalu menyebutkan permukaan yang membatasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wilayah di dalam bola dan di luar kerucut</li>
    <li>Permukaan pembatas pada sumbu z</li>
    <li>Contoh bola berjari-jari 2 dengan kerucut φ = π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Wilayah kasus dibatasi bola berjari-jari 2 di bagian luar dan kerucut φ = π/3 di bagian dalam. Irisan keduanya membentuk sabuk yang simetris terhadap sumbu z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar potongan melintangnya, lalu sebutkan permukaan pembatasnya, kemudian tentukan wilayahnya, misalnya bola dengan kerucut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: wilayah di dalam bola berjari-jari 2 dan di luar kerucut φ = π/3 pada belahan atas z ≥ 0 berbentuk sabuk dengan ketinggian z dari 0 hingga 2 cos(π/3) = 1. Latihan: tentukan ketinggian z maksimum untuk sabuk serupa dengan kerucut φ = π/4 pada z ≥ 0. Kunci: z_maks = 2 cos(π/4) = √2 ≈ 1,414.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas wilayah yang tidak bersimetri putar; bentuk seperti itu di luar cakupan studi kasus ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C Bab 7 dan Subbab A Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca kerucut sebagai bidang datar, sehingga wilayahnya dianggap tabung.</p>

  </details>

  <details>
  <summary><h3>B. Membandingkan dua sistem koordinat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua sistem koordinat, lalu mempertanggungjawabkan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan batas pada silinder dan bola</li>
    <li>Jumlah batas bergantung pada tiap sistem</li>
    <li>Contoh batas z dari 0 hingga min(r / √3, √(4 − r²))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat silinder, wilayah kasus memakai batas z yang bergantung r sehingga batasnya berbentuk akar. Pada koordinat bola, batasnya menjadi tetap sehingga perhitungannya lebih ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun batas pada kedua sistem, lalu hitung batas bergantungnya, kemudian pilih yang lebih sederhana, misalnya batas z pada irisan bola ρ = 2 di luar kerucut φ = π/3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada silinder kerucut φ = π/3 memenuhi z = r / √3 sehingga batas z berjalan dari 0 hingga min(r / √3, √(4 − r²)) dengan dua bagian r, sedangkan pada bola cukup π/3 ≤ φ ≤ π/2 dan 0 ≤ ρ ≤ 2. Latihan: susun batas bola untuk kerucut φ = π/4 pada belahan atas z ≥ 0 di dalam bola ρ = 2. Kunci: 0 ≤ ρ ≤ 2, π/4 ≤ φ ≤ π/2, dan 0 ≤ θ ≤ 2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan waktu hitung; pilihan didasarkan pada bentuk batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab E Bab 11 dan Subbab B Bab 10. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih silinder karena terbiasa, sehingga muncul dua akar pada batas z.</p>

  </details>

  <details>
  <summary><h3>C. Konversi batas dan Jacobian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi batas dan Jacobian, lalu menuliskan integral kasusnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ρ, φ, dan θ pada wilayah kasus</li>
    <li>Jacobian ρ² sin φ</li>
    <li>Contoh integral volume sabuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat bola, wilayah kasus memakai ρ dari 0 sampai 2, φ dari π/3 sampai π/2, dan θ penuh. Jacobian yang dipakai adalah ρ² sin φ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan ketiga batasnya, lalu kalikan dengan Jacobiannya, kemudian susun integralnya, misalnya volume sabuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume sabuk ditulis ∫₀²π∫_{π/3}^{π/2}∫₀² ρ² sin φ dρ dφ dθ. Latihan: tuliskan integral untuk sabuk kerucut φ = π/4 pada belahan atas bola berjari-jari 2. Kunci: ∫₀²π∫_{π/4}^{π/2}∫₀² ρ² sin φ dρ dφ dθ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian peubah umum; kasus ini cukup dengan koordinat bola.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab D Bab 12. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan Jacobian karena batasnya sudah konstan, sehingga volumenya salah.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi dan hasil akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi integral kasus, lalu menuliskan hasil akhirnya dengan satuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi tiga lapis berurutan</li>
    <li>Pemeriksaan dengan volume bola</li>
    <li>Contoh volume sabuk 8π/3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral kasus dievaluasi dari lapis terdalam ke terluar. Hasilnya diperiksa terhadap volume bola penuh dan volume kerucut di dalamnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama evaluasi lapis ρ, lalu lapis φ, kemudian lapis θ, misalnya sabuk pada bola berjari-jari 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sabuk di dalam bola berjari-jari 2 dan di luar kerucut φ = π/3 pada z ≥ 0 bervolume 8π/3 ≈ 8,38. Latihan: hitung volume sabuk itu bila kerucutnya φ = π/4. Kunci: 2π·(8/3)·(cos(π/4) − cos(π/2)) = (16π/3)(√2/2) = 8√2π/3 ≈ 11,848.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil dalam bentuk desimal panjang; hasil dinyatakan dalam bentuk π.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan volume bangun Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8; Pembanding: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan φ dari 0 sampai π/2, sehingga bagian dalam kerucut ikut terhitung.</p>

  </details>

  <details>
  <summary><h3>E. Pertanggungjawaban pilihan sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pertanggungjawaban pilihan sistem, lalu menyebutkan dua alasan utamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan bentuk batas dan simetri</li>
    <li>Perbandingan panjang langkah</li>
    <li>Contoh sabuk pada bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pertanggungjawaban pilihan sistem menyebut dua alasan: bentuk batas yang menjadi konstan dan simetri wilayah yang sesuai dengan sistem itu. Alasan itu ditulis singkat dan dapat diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebutkan bentuk batasnya, lalu sebutkan simetrinya, kemudian simpulkan pilihannya, misalnya sabuk pada bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koordinat bola dipilih karena batas ρ dan φ konstan serta wilayahnya bersimetri terhadap titik asal. Latihan: tuliskan alasan pemilihan dua sistem berbeda untuk kasus tabung dengan tutup bola. Kunci: bagian bawah bersimetri sumbu z (silinder memberi batas konstan 0 ≤ z ≤ h, 0 ≤ r ≤ R), sedangkan tutup atas berpusat di bidang atas lebih ringkas jika dihitung lewat rumus/koordinat bola.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan dengan sistem di luar empat sistem baku; pilihan dibatasi pada empat sistem.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan Subbab A Bab 18. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5; Pembanding: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertanggungjawabkan pilihan dengan alasan kebiasaan, bukan dengan bentuk batas.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: wilayah yang memerlukan dua sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali wilayah yang memerlukan dua sistem, lalu memecahnya menjadi dua bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian berbentuk tabung dan bagian berbentuk bola</li>
    <li>Pemecahan pada bidang pertemuan</li>
    <li>Contoh kerucut bertutup setengah bola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian wilayah tidak efisien dihitung dengan satu sistem karena terdiri atas bagian berbentuk tabung dan bagian berbentuk bola. Wilayah seperti itu dipecah pada bidang pertemuannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bagian-bagiannya, lalu pilih sistem tiap bagian, kemudian jumlahkan hasilnya, misalnya kerucut bertutup setengah bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut berjari-jari alas 2 dan tinggi 3 (V = 4π lewat silinder) bertutup setengah bola berjari-jari 2 (V = 16π/3 lewat bola) bervolume total 28π/3 ≈ 29,32. Latihan: hitung volume tabung berjari-jari 3 dan tinggi 2 dengan tutup setengah bola berjari-jari 3. Kunci: V_tabung = π(3²)(2) = 18π dan V_tutup = (2/3)π(3³) = 18π, sehingga V_total = 36π ≈ 113,10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lebih dari dua bagian; bentuk yang lebih rumit dipecah berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup studi kasus. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus Multivariable*, GVSU (2018), §11.8; Pembanding: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa satu sistem untuk seluruh wilayah, sehingga muncul batas yang sangat rumit.</p>

  </details>

</details>
