<h1>Geometri Sferis dan Segitiga Sferis</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> lingkaran besar, lingkaran kecil, jarak sferis (definisi serta rumus dasar sudut pusat), sudut sferis, lune, segitiga sferis beserta segitiga kutub, pertidaksamaan sisi dan sudut, serta lebihan sferis dan Teorema Girard; hukum Napier menjadi milik Buku 21, hukum sinus/kosinus dan penyelesaian segitiga oblik menjadi milik Buku 22, penerapan jarak serta jalur pelayaran (haversine) menjadi milik Buku 23, koordinat langit menjadi milik Buku 24, dan geometri Euclidean tetap menjadi milik cabang Geometri.</p>

<p><strong>Daftar Pustaka Terverifikasi:</strong> (1) Van Brummelen, G. (2013). Heavenly Mathematics: The Forgotten Art of Spherical Trigonometry. Princeton University Press. ISBN 978-0-691-14892-2. (2) Todhunter, I. (2025 [asli 1886]). Spherical Trigonometry: For the Use of Colleges and Schools. Macmillan (cetak ulang BoD 2025, ISBN 978-3-386-79111-3). (3) Green, R. M. (1985). Spherical Astronomy. Cambridge University Press. ISBN 978-0-521-31779-5. (4) Smart, W. M. &amp; Green, R. M. (1977). Textbook on Spherical Astronomy (ed. ke-6). Cambridge University Press. ISBN 978-0-521-29180-4.</p>

<details>
<summary><h2>Bab 1: Bola di R³ dan Persamaan Permukaan Sferis</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan fondasi geometris bola berpusat di titik asal dan jari-jari R sebagai panggung seluruh trigonometri sferis.</p>

  <details>
  <summary><h3>A. Definisi bola S²(R) dan bola satuan S²</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan himpunan titik berjarak konstan R dari pusat O di R³ serta skala bola satuan R = 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan definisi bola s²(r) dan bola satuan s² menggunakan data S²(R) = {(x, y, z) ∈ R³ : x² + y² + z² = R²}.</p>

  <h4>Poin bahasan</h4>
  <p>Mengenalkan himpunan titik berjarak konstan R dari pusat O di R³ serta skala bola satuan R = 1; Inti teknis A1: Panjang busur di S²(R) adalah R kali sudut pusat dalam radian; Verifikasi numerik: Pada bola satuan R = 1, titik (3/5, 4/5, 0) berada di permukaan karena (3/5)² + (4/5).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S²(R) = {(x, y, z) ∈ R³ : x² + y² + z² = R²}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang busur di S²(R) adalah R kali sudut pusat dalam radian; untuk bola satuan, panjang busur sama dengan sudut pusat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bola satuan R = 1, titik (3/5, 4/5, 0) berada di permukaan karena (3/5)² + (4/5)² = 1; pada bola berjari-jari R = 6.371 km, jari-jari diskalakan 6.371.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bola di R³ dan koordinat; belum masuk ke jarak atau hukum segitiga. Khusus 1A (Definisi bola S²(R) dan bola satuan S²): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Titik tolak seluruh alur Geometri Sferis dan Segitiga Sferis, menuju Subbab 1B (Penampang bidang dengan bola: lingkaran sebagai irisan) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai definisi bola s²(r) dan bola satuan s² di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>B. Penampang bidang dengan bola: lingkaran sebagai irisan</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap irisan bidang datar yang memotong bola dengan jarak d dari pusat (0 ≤ d &lt; R) berupa lingkaran berjari-jari r = √(R² − d²).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung penampang bidang dengan bola: lingkaran sebagai irisan menggunakan data Jika bidang P berjarak d dari O (d &lt; R), jari-jari lingkaran irisan ad.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa setiap irisan bidang datar yang memotong bola dengan jarak d dari pusat (0 ≤ d &lt; R) berupa lingkaran berjari-jari r = √(R² − d²); Inti teknis B1: Hitung d = |ax_0 + by_0 + cz_0 + D| / √(a² + b² + c²); Verifikasi numerik: Bidang z = 3 memotong bola x² + y² + z² = 25 (R = 5) dengan d = 3, menghasilkan lingk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika bidang P berjarak d dari O (d &lt; R), jari-jari lingkaran irisan adalah r = √(R² − d²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d = |ax_0 + by_0 + cz_0 + D| / √(a² + b² + c²); jika d &lt; R hitung r = √(R² − d²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bidang z = 3 memotong bola x² + y² + z² = 25 (R = 5) dengan d = 3, menghasilkan lingkaran berjari-jari r = √(25 − 9) = 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bola di R³ dan koordinat; belum masuk ke jarak atau hukum segitiga. Khusus 1B (Penampang bidang dengan bola): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 1A (Definisi bola S²(R) dan bola satuan S²) serta menopang 1C (Koordinat sferis dan titik pada permukaan bola) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh penampang bidang dengan bola tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>C. Koordinat sferis dan titik pada permukaan bola</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan konversi posisi titik di bola memakai lintang φ (atau kolatitude θ) dan bujur λ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan koordinat sferis dan titik pada permukaan bola menggunakan data x = R cos φ cos λ, y = R cos φ sin λ, z = R sin φ dengan −π/2 ≤ φ ≤ π/.</p>

  <h4>Poin bahasan</h4>
  <p>Menuliskan konversi posisi titik di bola memakai lintang φ (atau kolatitude θ) dan bujur λ; Inti teknis C1: Gunakan tanda positif untuk lintang utara dan bujur timur; Verifikasi numerik: Titik di khatulistiwa (φ = 0°, λ = 90°T) memiliki koordinat (0, R, 0); kutub utara (φ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x = R cos φ cos λ, y = R cos φ sin λ, z = R sin φ dengan −π/2 ≤ φ ≤ π/2 dan −π &lt; λ ≤ π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda positif untuk lintang utara dan bujur timur; verifikasi x² + y² + z² = R².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik di khatulistiwa (φ = 0°, λ = 90°T) memiliki koordinat (0, R, 0); kutub utara (φ = 90°U) memiliki koordinat (0, 0, R).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bola di R³ dan koordinat; belum masuk ke jarak atau hukum segitiga. Khusus 1C (Koordinat sferis dan titik pada permukaan bola): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 1B (Penampang bidang dengan bola: lingkaran sebagai irisan) serta menopang 1D (Titik antipodal dan diameter bola) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan koordinat sferis dan titik pada permukaan bola, atau mengabaikan syarat x = R cos φ cos λ, y = R cos φ sin λ, z = R s.</p>

  </details>

  <details>
  <summary><h3>D. Titik antipodal dan diameter bola</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan pasangan titik antipodal P dan −P yang dihubungkan oleh ruas garis melalui pusat O.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi titik antipodal dan diameter bola menggunakan data Jika P = (x, y, z) ∈ S²(R), titik antipodalnya adalah P' = −P = (−x, −.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan pasangan titik antipodal P dan −P yang dihubungkan oleh ruas garis melalui pusat O; Inti teknis D1: Ubah lintang φ menjadi −φ dan geser bujur λ sebesar 180° (mod 360°); Verifikasi numerik: Antipodal dari (30°U, 60°T) adalah (30°S, 120°B).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika P = (x, y, z) ∈ S²(R), titik antipodalnya adalah P' = −P = (−x, −y, −z) ∈ S²(R).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah lintang φ menjadi −φ dan geser bujur λ sebesar 180° (mod 360°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Antipodal dari (30°U, 60°T) adalah (30°S, 120°B).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bola di R³ dan koordinat; belum masuk ke jarak atau hukum segitiga. Khusus 1D (Titik antipodal dan diameter bola): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 1C (Koordinat sferis dan titik pada permukaan bola) serta menopang 1E (Perbedaan geometri sferis dari geometri bidang Euclidean) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Ubah lintang φ menjadi −φ dan geser bujur λ sebesa'.</p>

  </details>

  <details>
  <summary><h3>E. Perbedaan geometri sferis dari geometri bidang Euclidean</h3></summary>

  <p><strong>Catatan:</strong> Mengontraskan sifat dasar: tidak ada garis sejajar di bola, jumlah sudut segitiga &gt; 180°, dan semua garis kembali ke titik asal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan perbedaan geometri sferis dari geometri bidang euclidean menggunakan data Pada bola, peran 'garis lurus' dimainkan oleh lingkaran besar sehingga.</p>

  <h4>Poin bahasan</h4>
  <p>Mengontraskan sifat dasar: tidak ada garis sejajar di bola, jumlah sudut segitiga &gt; 180°, dan semua garis kembali ke titik asal; Inti teknis E1: Bandingkan postulat kelima Euclid (sejajar tunggal) dengan fakta dua lingkaran besar selalu berpotongan; Verifikasi numerik: Khatulistiwa dan meridian 0° berpotongan tegak lurus di (0°, 0°) sekaligus di titik a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bola, peran 'garis lurus' dimainkan oleh lingkaran besar sehingga setiap dua garis pasti berpotongan di dua titik antipodal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan postulat kelima Euclid (sejajar tunggal) dengan fakta dua lingkaran besar selalu berpotongan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Khatulistiwa dan meridian 0° berpotongan tegak lurus di (0°, 0°) sekaligus di titik antipodalnya (0°, 180°).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bola di R³ dan koordinat; belum masuk ke jarak atau hukum segitiga. Khusus 1E (Perbedaan geometri sferis dari geometri bidang Euclidean): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 setelah 1D dan menjembatani Bab 2 (Lingkaran Besar dan Lingkaran Kecil) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada perbedaan geometri sferis dari geometri bidang euclidean seperti yang terlihat dalam contoh Khatulistiwa dan meridian 0° berpotongan tega.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Lingkaran Besar dan Lingkaran Kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan lingkaran besar (geodesik bola) dari lingkaran kecil serta mengkaji kutub masing-masing lingkaran.</p>

  <details>
  <summary><h3>A. Definisi lingkaran besar (great circle) dan bidang pusat</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan lingkaran besar sebagai irisan bola dengan bidang yang tepat melalui pusat O (d = 0, r = R).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung definisi lingkaran besar (great circle) dan bidang pusat menggunakan data Lingkaran besar memiliki pusat O dan jari-jari maksimum R.</p>

  <h4>Poin bahasan</h4>
  <p>Menetapkan lingkaran besar sebagai irisan bola dengan bidang yang tepat melalui pusat O (d = 0, r = R); Inti teknis A2: Periksa apakah persamaan bidang penampang memiliki konstanta D = 0 (melewati O); Verifikasi numerik: Bidang x + y − z = 0 memotong S²(R) pada lingkaran besar; bidang z = R/2 membentuk li.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran besar memiliki pusat O dan jari-jari maksimum R; kelilingnya tepat 2πR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah persamaan bidang penampang memiliki konstanta D = 0 (melewati O).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bidang x + y − z = 0 memotong S²(R) pada lingkaran besar; bidang z = R/2 membentuk lingkaran kecil berjari-jari (√3/2)R.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyeksi peta Mercator atau navigasi pelayaran (Buku 23). Khusus 2A (Definisi lingkaran besar (great circle) dan bidang pusat): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 1 (Bola di R³ dan Persamaan Permukaan Sferis) dan menyiapkan Subbab 2B (Lingkaran kecil (small circle) dan jari-jari paralel lintang) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Periksa apakah persamaan bidang penampang memiliki'.</p>

  </details>

  <details>
  <summary><h3>B. Lingkaran kecil (small circle) dan jari-jari paralel lintang</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jari-jari dan keliling lingkaran kecil pada lintang φ tetap: r(φ) = R cos φ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan lingkaran kecil (small circle) dan jari-jari paralel lintang menggunakan data r(φ) = R cos φ.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung jari-jari dan keliling lingkaran kecil pada lintang φ tetap: r(φ) = R cos φ; Inti teknis B2: Substitusikan besar lintang φ ke cos φ untuk memperoleh jari-jari penampang; Verifikasi numerik: Pada lintang φ = 60°U, cos 60° = 1/2 sehingga keliling lingkaran kecil paralel hanya .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>r(φ) = R cos φ; keliling paralel lintang = 2πR cos φ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan besar lintang φ ke cos φ untuk memperoleh jari-jari penampang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lintang φ = 60°U, cos 60° = 1/2 sehingga keliling lingkaran kecil paralel hanya separuh keliling khatulistiwa (πR).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyeksi peta Mercator atau navigasi pelayaran (Buku 23). Khusus 2B (Lingkaran kecil (small circle) dan jari-jari paralel lintang): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 2A (Definisi lingkaran besar (great circle) dan bidang pusat) serta menopang 2C (Ketunggalan lingkaran besar melalui dua titik tak antipodal) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada lingkaran kecil (small circle) dan jari-jari paralel lintang seperti yang terlihat dalam contoh Pada lintang φ = 60°U, cos 60° = 1/2 sehingga.</p>

  </details>

  <details>
  <summary><h3>C. Ketunggalan lingkaran besar melalui dua titik tak antipodal</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa dua titik P, Q yang tidak antipodal menentukan tepat satu lingkaran besar melalui bidang OPQ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi ketunggalan lingkaran besar melalui dua titik tak antipodal menggunakan data Dua vektor OP dan OQ bebas linear ⇔ P ≠ ±Q.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa dua titik P, Q yang tidak antipodal menentukan tepat satu lingkaran besar melalui bidang OPQ; Inti teknis C2: Hitung n = OP × OQ; Verifikasi numerik: Untuk P = (1, 0, 0) dan Q = (0, 1, 0), n = (0, 0, 1) sehingga bidangnya adalah z = 0 .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua vektor OP dan OQ bebas linear ⇔ P ≠ ±Q; normal bidang adalah n = OP × OQ ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n = OP × OQ; persamaan bidang lingkaran besar adalah n · r = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk P = (1, 0, 0) dan Q = (0, 1, 0), n = (0, 0, 1) sehingga bidangnya adalah z = 0 (khatulistiwa). Jika P = (0, 0, 1) dan Q = (0, 0, −1), ada tak hingga lingkaran besar (semua meridian).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyeksi peta Mercator atau navigasi pelayaran (Buku 23). Khusus 2C (Ketunggalan lingkaran besar melalui dua titik tak antipodal): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 2B (Lingkaran kecil (small circle) dan jari-jari paralel lintang) serta menopang 2D (Perpotongan dua lingkaran besar di dua titik antipodal) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai ketunggalan lingkaran besar melalui dua titik tak antipodal di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>D. Perpotongan dua lingkaran besar di dua titik antipodal</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa dua lingkaran besar berbeda selalu berpotongan tepat di dua titik yang saling antipodal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan perpotongan dua lingkaran besar di dua titik antipodal menggunakan data Irisan dua bidang berbeda melalui O adalah satu garis lurus melalui O,.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa dua lingkaran besar berbeda selalu berpotongan tepat di dua titik yang saling antipodal; Inti teknis D2: Ambil hasil kali silang normal n_1 × n_2 untuk menemukan arah garis potong, lalu normalisasikan ke panjang R; Verifikasi numerik: Lingkaran besar x = 0 dan y = 0 berpotongan di garis sumbu-z, yakni kutub utara (0, 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan dua bidang berbeda melalui O adalah satu garis lurus melalui O, yang memotong S²(R) di {P, −P}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil hasil kali silang normal n_1 × n_2 untuk menemukan arah garis potong, lalu normalisasikan ke panjang R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lingkaran besar x = 0 dan y = 0 berpotongan di garis sumbu-z, yakni kutub utara (0, 0, R) dan kutub selatan (0, 0, −R).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyeksi peta Mercator atau navigasi pelayaran (Buku 23). Khusus 2D (Perpotongan dua lingkaran besar di dua titik antipodal): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 2C (Ketunggalan lingkaran besar melalui dua titik tak antipodal) serta menopang 2E (Kutub (poles) dari suatu lingkaran besar dan lingkaran kecil) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh perpotongan dua lingkaran besar di dua titik antipodal tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>E. Kutub (poles) dari suatu lingkaran besar dan lingkaran kecil</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan sepasang kutub suatu lingkaran sebagai dua titik antipodal pada sumbu tegak lurus bidang lingkaran tersebut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji kutub (poles) dari suatu lingkaran besar dan lingkaran kecil menggunakan data Setiap titik pada lingkaran besar berjarak tepat 90° (πR/2) dari kedua.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan sepasang kutub suatu lingkaran sebagai dua titik antipodal pada sumbu tegak lurus bidang lingkaran tersebut; Inti teknis E2: Normalisasikan vektor normal bidang ±n/||n|| untuk memperoleh kedua kutub di bola satuan; Verifikasi numerik: Kutub-kutub khatulistiwa adalah kutub utara (0, 0, 1) dan kutub selatan (0, 0, −1); j.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik pada lingkaran besar berjarak tepat 90° (πR/2) dari kedua kutubnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasikan vektor normal bidang ±n/||n|| untuk memperoleh kedua kutub di bola satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kutub-kutub khatulistiwa adalah kutub utara (0, 0, 1) dan kutub selatan (0, 0, −1); jarak dari kutub utara ke tiap titik khatulistiwa tepat 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyeksi peta Mercator atau navigasi pelayaran (Buku 23). Khusus 2E (Kutub (poles) dari suatu lingkaran besar dan lingkaran kecil): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 setelah 2D dan menjembatani Bab 3 (Jarak Sferis dan Busur Terpendek (Geodesik)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan kutub (poles) dari suatu lingkaran besar dan lingkaran kecil, atau mengabaikan syarat Setiap titik pada lingkaran besar berjarak te.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Jarak Sferis dan Busur Terpendek (Geodesik)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan jarak sferis melalui sudut pusat antara dua vektor posisi serta membandingkannya dengan jarak tali busur Euclidean dan jarak sepanjang paralel.</p>

  <details>
  <summary><h3>A. Definisi jarak sferis d_S(P, Q) lewat sudut pusat</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan jarak sferis d_S(P, Q) = R · θ dengan cos θ = (P · Q) / R² dan 0 ≤ θ ≤ π.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan definisi jarak sferis d_s(p, q) lewat sudut pusat menggunakan data d_S(P, Q) = R arccos((P · Q) / R²).</p>

  <h4>Poin bahasan</h4>
  <p>Menetapkan jarak sferis d_S(P, Q) = R · θ dengan cos θ = (P · Q) / R² dan 0 ≤ θ ≤ π; Inti teknis A3: Hitung hasil kali titik P · Q, bagi dengan R², lalu terapkan arccos untuk sudut pusat θ dalam radian; Verifikasi numerik: Untuk P = (1, 0, 0) dan Q = (1/2, √3/2, 0) di bola satuan, P · Q = 1/2 ⇒ θ = π/3 (60°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_S(P, Q) = R arccos((P · Q) / R²); pada bola satuan d_S(P, Q) = θ ∈ [0, π].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung hasil kali titik P · Q, bagi dengan R², lalu terapkan arccos untuk sudut pusat θ dalam radian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk P = (1, 0, 0) dan Q = (1/2, √3/2, 0) di bola satuan, P · Q = 1/2 ⇒ θ = π/3 (60°), sehingga d_S = π/3 ≈ 1,0472.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan model bola sempurna berjari-jari R; koreksi ellipsoid WGS84 bukan fokus utama. Khusus 3A (Definisi jarak sferis d_S(P, Q) lewat sudut pusat): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 2 (Lingkaran Besar dan Lingkaran Kecil) dan menyiapkan Subbab 3B (Konversi satuan sudut pusat: radian, derajat, dan mil laut) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh definisi jarak sferis d_s(p, q) lewat sudut pusat tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>B. Konversi satuan sudut pusat: radian, derajat, dan mil laut</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan panjang busur 1' (satu menit busur) di lingkaran besar Bumi dengan definisi historis 1 mil laut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi konversi satuan sudut pusat: radian, derajat, dan mil laut menggunakan data 1° = π/180 rad ≈ 0,017453 rad.</p>

  <h4>Poin bahasan</h4>
  <p>Menghubungkan panjang busur 1' (satu menit busur) di lingkaran besar Bumi dengan definisi historis 1 mil laut; Inti teknis B3: Kalikan sudut pusat dalam derajat dengan 60 untuk mil laut atau dengan (π/180)R untuk km; Verifikasi numerik: Dua titik di meridian sama dengan selisih lintang 10° terpisah sejauh 10 × 60 = 600 m.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1° = π/180 rad ≈ 0,017453 rad; 1' pada Bumi ≈ 1 mil laut (1,852 km); 1° ≈ 60 mil laut ≈ 111,19 km (untuk R = 6.371 km).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan sudut pusat dalam derajat dengan 60 untuk mil laut atau dengan (π/180)R untuk km.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua titik di meridian sama dengan selisih lintang 10° terpisah sejauh 10 × 60 = 600 mil laut ≈ 1.111,9 km.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan model bola sempurna berjari-jari R; koreksi ellipsoid WGS84 bukan fokus utama. Khusus 3B (Konversi satuan sudut pusat): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 3A (Definisi jarak sferis d_S(P, Q) lewat sudut pusat) serta menopang 3C (Hubungan jarak sferis dengan panjang tali busur Euclidean) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan konversi satuan sudut pusat, atau mengabaikan syarat 1° = π/180 rad ≈ 0,017453 rad.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan jarak sferis dengan panjang tali busur Euclidean</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan kaitan c = 2R sin(θ/2) antara panjang tali busur lurus menembus bola dan panjang busur sferis Rθ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan hubungan jarak sferis dengan panjang tali busur euclidean menggunakan data c = ||P − Q|| = 2R sin(θ/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan kaitan c = 2R sin(θ/2) antara panjang tali busur lurus menembus bola dan panjang busur sferis Rθ; Inti teknis C3: Ubah c menjadi θ = 2 arcsin(c / (2R)), lalu kalikan dengan R untuk memperoleh panjang busur; Verifikasi numerik: Pada bola satuan, dua titik berjarak tali busur c = √2 memenuhi sin(θ/2) = √2/2 ⇒ θ =.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>c = ||P − Q|| = 2R sin(θ/2); selalu berlaku c ≤ Rθ dengan kesamaan hanya bila P = Q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah c menjadi θ = 2 arcsin(c / (2R)), lalu kalikan dengan R untuk memperoleh panjang busur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bola satuan, dua titik berjarak tali busur c = √2 memenuhi sin(θ/2) = √2/2 ⇒ θ = π/2 (90°), sedangkan panjang busur π/2 ≈ 1,5708 &gt; 1,4142.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan model bola sempurna berjari-jari R; koreksi ellipsoid WGS84 bukan fokus utama. Khusus 3C (Hubungan jarak sferis dengan panjang tali busur Euclidean): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 3B (Konversi satuan sudut pusat: radian, derajat, dan mil laut) serta menopang 3D (Perbandingan jarak lingkaran besar vs busur lingkaran kecil) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Ubah c menjadi θ = 2 arcsin(c / (2R)), lalu kalika'.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan jarak lingkaran besar vs busur lingkaran kecil</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara numerik bahwa busur lingkaran besar selalu lebih pendek daripada busur lingkaran kecil penghubung dua titik yang sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji perbandingan jarak lingkaran besar vs busur lingkaran kecil menggunakan data Sepanjang paralel lintang φ, jarak antara Δλ adalah R cos φ · Δλ, seda.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan secara numerik bahwa busur lingkaran besar selalu lebih pendek daripada busur lingkaran kecil penghubung dua titik yang sama; Inti teknis D3: Hitung keduanya untuk (φ, Δλ) tertentu dan bandingkan selisihnya; Verifikasi numerik: Dua titik di lintang 60°U berjarak bujur 180°: sepanjang paralel jaraknya R(1/2)π = (.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sepanjang paralel lintang φ, jarak antara Δλ adalah R cos φ · Δλ, sedangkan jarak lingkaran besar memenuhi sin(θ/2) = cos φ sin(Δλ/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keduanya untuk (φ, Δλ) tertentu dan bandingkan selisihnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua titik di lintang 60°U berjarak bujur 180°: sepanjang paralel jaraknya R(1/2)π = (π/2)R ≈ 1,5708R; lewat lingkaran besar (melintasi kutub utara!) sudut pusatnya 60° = π/3 ≈ 1,0472R — lebih hemat 33,3%!</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan model bola sempurna berjari-jari R; koreksi ellipsoid WGS84 bukan fokus utama. Khusus 3D (Perbandingan jarak lingkaran besar vs busur lingkaran kecil): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 3C (Hubungan jarak sferis dengan panjang tali busur Euclidean) serta menopang 3E (Sifat ruang metrik dari jarak sferis (ketidaksamaan segitiga)) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada perbandingan jarak lingkaran besar vs busur lingkaran kecil seperti yang terlihat dalam contoh Dua titik di lintang 60°U berjarak bujur 180°.</p>

  </details>

  <details>
  <summary><h3>E. Sifat ruang metrik dari jarak sferis (ketidaksamaan segitiga)</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi ketiga aksioma metrik bagi d_S(P, Q) pada S²(R) beserta kasus kesamaan ketika titik ketiga terletak pada busur terpendek.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan sifat ruang metrik dari jarak sferis (ketidaksamaan segitiga) menggunakan data d_S(P, Q) ≥ 0, simetris, dan d_S(P, R) ≤ d_S(P, Q) + d_S(Q, R) (kelak .</p>

  <h4>Poin bahasan</h4>
  <p>Memverifikasi ketiga aksioma metrik bagi d_S(P, Q) pada S²(R) beserta kasus kesamaan ketika titik ketiga terletak pada busur terpendek; Inti teknis E3: Periksa kasus kesamaan saat Q terletak di busur minor lingkaran besar PR; Verifikasi numerik: Untuk P = (0°, 0°), Q = (0°, 40°), R = (0°, 90°), berlaku d_S(P, R) = 90° = 40° + 50°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_S(P, Q) ≥ 0, simetris, dan d_S(P, R) ≤ d_S(P, Q) + d_S(Q, R) (kelak menjadi ketidaksamaan sisi segitiga sferis).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kasus kesamaan saat Q terletak di busur minor lingkaran besar PR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk P = (0°, 0°), Q = (0°, 40°), R = (0°, 90°), berlaku d_S(P, R) = 90° = 40° + 50° = d_S(P, Q) + d_S(Q, R).</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan model bola sempurna berjari-jari R; koreksi ellipsoid WGS84 bukan fokus utama. Khusus 3E (Sifat ruang metrik dari jarak sferis (ketidaksamaan segitiga)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 setelah 3D dan menjembatani Bab 4 (Sudut Sferis dan Orientasi Bidang Singgung) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai sifat ruang metrik dari jarak sferis (ketidaksamaan segitiga) di luar domain Eulerian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sudut Sferis dan Orientasi Bidang Singgung</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan sudut antara dua lingkaran besar melalui sudut antara garis singgung atau sudut dihedral antara bidang-bidang pusatnya.</p>

  <details>
  <summary><h3>A. Definisi sudut sferis antara dua busur lingkaran besar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa sudut sferis di titik potong P adalah sudut antara vektor singgung t_1 dan t_2 di P yang terletak pada bidang singgung T_P S².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi definisi sudut sferis antara dua busur lingkaran besar menggunakan data cos α = (t_1 · t_2) / (||t_1|| ||t_2||) dengan 0 ≤ α ≤ π.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa sudut sferis di titik potong P adalah sudut antara vektor singgung t_1 dan t_2 di P yang terletak pada bidang singgung T_P S²; Inti teknis A4: Tentukan vektor singgung tiap busur di P (tegak lurus OP dan terletak di bidang lingkaran besar masing-masing); Verifikasi numerik: Meridian 0° dan meridian 90°T bertemu di kutub utara dengan vektor singgung (1, 0, 0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos α = (t_1 · t_2) / (||t_1|| ||t_2||) dengan 0 ≤ α ≤ π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan vektor singgung tiap busur di P (tegak lurus OP dan terletak di bidang lingkaran besar masing-masing).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meridian 0° dan meridian 90°T bertemu di kutub utara dengan vektor singgung (1, 0, 0) dan (0, 1, 0), sehingga sudut sferisnya tepat 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji sudut di permukaan bola, bukan sudut bidang datar dari Buku 01–04. Khusus 4A (Definisi sudut sferis antara dua busur lingkaran besar): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 3 (Jarak Sferis dan Busur Terpendek (Geodesik)) dan menyiapkan Subbab 4B (Kesetaraan sudut sferis dengan sudut dihedral dua bidang) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada definisi sudut sferis antara dua busur lingkaran besar seperti yang terlihat dalam contoh Meridian 0° dan meridian 90°T bertemu di kutu.</p>

  </details>

  <details>
  <summary><h3>B. Kesetaraan sudut sferis dengan sudut dihedral dua bidang</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa sudut antara garis singgung di P persis sama dengan sudut antara bidang normal n_1 dan n_2 dari kedua lingkaran besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan kesetaraan sudut sferis dengan sudut dihedral dua bidang menggunakan data cos α = (n_1 · n_2) / (||n_1|| ||n_2||) untuk normal terarah yang kons.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa sudut antara garis singgung di P persis sama dengan sudut antara bidang normal n_1 dan n_2 dari kedua lingkaran besar; Inti teknis B4: Gunakan sifat OP ⊥ n_1, OP ⊥ n_2 dan t_i = n_i × OP untuk menyimpulkan sudut (t_1, t_2) = sudut (n_1, n_2); Verifikasi numerik: Untuk bidang y = 0 (n_1 = (0, 1, 0)) dan x = y (n_2 = (1, −1, 0)), cos α = −1/√2 atau.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos α = (n_1 · n_2) / (||n_1|| ||n_2||) untuk normal terarah yang konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat OP ⊥ n_1, OP ⊥ n_2 dan t_i = n_i × OP untuk menyimpulkan sudut (t_1, t_2) = sudut (n_1, n_2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bidang y = 0 (n_1 = (0, 1, 0)) dan x = y (n_2 = (1, −1, 0)), cos α = −1/√2 atau 1/√2 sehingga sudut lancipnya tepat 45°.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji sudut di permukaan bola, bukan sudut bidang datar dari Buku 01–04. Khusus 4B (Kesetaraan sudut sferis dengan sudut dihedral dua bidang): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 4A (Definisi sudut sferis antara dua busur lingkaran besar) serta menopang 4C (Jarak kutub-ke-kutub sama dengan sudut sferis) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai kesetaraan sudut sferis dengan sudut dihedral dua bidang di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>C. Jarak kutub-ke-kutub sama dengan sudut sferis</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jarak sferis antara dua kutub seorientasi dari dua lingkaran besar tepat sama dengan sudut potong di antara kedua lingkaran besar itu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji jarak kutub-ke-kutub sama dengan sudut sferis menggunakan data d_S(K_1, K_2) = α pada bola satuan karena K_1 = n_1 dan K_2 = n_2.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa jarak sferis antara dua kutub seorientasi dari dua lingkaran besar tepat sama dengan sudut potong di antara kedua lingkaran besar itu; Inti teknis C4: Hitung arccos(K_1 · K_2) untuk memperoleh sudut potong secara langsung; Verifikasi numerik: Ini adalah kunci geometris di balik konstruksi segitiga kutub (polar triangle) pada B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_S(K_1, K_2) = α pada bola satuan karena K_1 = n_1 dan K_2 = n_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung arccos(K_1 · K_2) untuk memperoleh sudut potong secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ini adalah kunci geometris di balik konstruksi segitiga kutub (polar triangle) pada Bab 7.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji sudut di permukaan bola, bukan sudut bidang datar dari Buku 01–04. Khusus 4C (Jarak kutub-ke-kutub sama dengan sudut sferis): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 4B (Kesetaraan sudut sferis dengan sudut dihedral dua bidang) serta menopang 4D (Sudut berpelurus dan simetri di titik antipodal) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh jarak kutub-ke-kutub sama dengan sudut sferis tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>D. Sudut berpelurus dan simetri di titik antipodal</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dua lingkaran besar yang berpotongan di P dan −P membentuk sudut yang persis sama di kedua titik antipodal tersebut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan sudut berpelurus dan simetri di titik antipodal menggunakan data Di titik potong P, terbentuk 4 sudut: α, π − α, α, π − α.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa dua lingkaran besar yang berpotongan di P dan −P membentuk sudut yang persis sama di kedua titik antipodal tersebut; Inti teknis D4: Verifikasi dengan membalik tanda vektor singgung di −P; Verifikasi numerik: Jika dua lingkaran besar berpotongan dengan sudut 35° di satu titik, sudut tumpul seb.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di titik potong P, terbentuk 4 sudut: α, π − α, α, π − α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dengan membalik tanda vektor singgung di −P.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua lingkaran besar berpotongan dengan sudut 35° di satu titik, sudut tumpul sebelahnya 145° dan di titik antipodal juga 35° dan 145°.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji sudut di permukaan bola, bukan sudut bidang datar dari Buku 01–04. Khusus 4D (Sudut berpelurus dan simetri di titik antipodal): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 4C (Jarak kutub-ke-kutub sama dengan sudut sferis) serta menopang 4E (Busur tegak lurus dan sifat meridian terhadap khatulistiwa) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan sudut berpelurus dan simetri di titik antipodal, atau mengabaikan syarat Di titik potong P, terbentuk 4 sudut: α, π − .</p>

  </details>

  <details>
  <summary><h3>E. Busur tegak lurus dan sifat meridian terhadap khatulistiwa</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa lingkaran besar melalui kutub suatu lingkaran besar C selalu memotong C secara tegak lurus (90°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung busur tegak lurus dan sifat meridian terhadap khatulistiwa menggunakan data n_1 ⊥ K_2 dan K_2 = n_2 ⇒ n_1 · n_2 = 0 ⇒ α = 90°.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa lingkaran besar melalui kutub suatu lingkaran besar C selalu memotong C secara tegak lurus (90°); Inti teknis E4: Periksa apakah bidang lingkaran besar melalui sumbu kutub dari C; Verifikasi numerik: Semua garis bujur (meridian) memotong garis khatulistiwa pada sudut tepat 90°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_1 ⊥ K_2 dan K_2 = n_2 ⇒ n_1 · n_2 = 0 ⇒ α = 90°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah bidang lingkaran besar melalui sumbu kutub dari C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua garis bujur (meridian) memotong garis khatulistiwa pada sudut tepat 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji sudut di permukaan bola, bukan sudut bidang datar dari Buku 01–04. Khusus 4E (Busur tegak lurus dan sifat meridian terhadap khatulistiwa): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 setelah 4D dan menjembatani Bab 5 (Bulan Sabit Sferis (Lune) dan Luasnya) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Periksa apakah bidang lingkaran besar melalui sumb'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bulan Sabit Sferis (Lune) dan Luasnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas daerah sederhana di antara dua setengah lingkaran besar (lune) dan menurunkan rumus luasnya yang langsung menjadi tulang punggung Teorema Girard.</p>

  <details>
  <summary><h3>A. Definisi lune (biangle) dan sudut bukaan A</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan lune sebagai daerah pada permukaan bola yang dibatasi oleh dua setengah lingkaran besar yang bertemu di sepasang titik antipodal dengan sudut A ∈ (0, π).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan definisi lune (biangle) dan sudut bukaan a menggunakan data Dua meridian dengan selisih bujur A membentuk satu lune bersudut A (da.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan lune sebagai daerah pada permukaan bola yang dibatasi oleh dua setengah lingkaran besar yang bertemu di sepasang titik antipodal dengan sudut A ∈ (0, π); Inti teknis A5: Perhatikan batas lune selalu berupa sepasang busur berukuran πR; Verifikasi numerik: Wilayah antara bujur 0° dan bujur 90°T (dari kutub utara ke kutub selatan) adalah lun.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua meridian dengan selisih bujur A membentuk satu lune bersudut A (dalam radian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan batas lune selalu berupa sepasang busur berukuran πR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Wilayah antara bujur 0° dan bujur 90°T (dari kutub utara ke kutub selatan) adalah lune bersudut A = π/2 (seperempat bola).</p>

  <h4>Batas Cakupan</h4>
  <p>Luas dihitung dari sudut bukaan radian A; belum melibatkan luas segitiga tiga-sisi. Khusus 5A (Definisi lune (biangle) dan sudut bukaan A): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 4 (Sudut Sferis dan Orientasi Bidang Singgung) dan menyiapkan Subbab 5B (Rumus luas lune: L(A) = 2R²A) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan definisi lune (biangle) dan sudut bukaan a, atau mengabaikan syarat Dua meridian dengan selisih bujur A membentuk.</p>

  </details>

  <details>
  <summary><h3>B. Rumus luas lune: L(A) = 2R²A</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan luas lune secara proporsional terhadap total luas bola 4πR²: L(A) / (4πR²) = A / (2π) ⇒ L(A) = 2R²A.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji rumus luas lune: l(a) = 2r²a menggunakan data L(A) = 2R²A (dengan A dalam radian).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan luas lune secara proporsional terhadap total luas bola 4πR²: L(A) / (4πR²) = A / (2π) ⇒ L(A) = 2R²A; Inti teknis B5: Pastikan A diubah ke radian (A_rad = A_deg · π / 180) sebelum dikalikan 2R²; Verifikasi numerik: Untuk A = 60° = π/3 rad pada bola satuan, luas lune adalah 2(π/3) = 2π/3 ≈ 2,0944 (te.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L(A) = 2R²A (dengan A dalam radian); pada bola satuan L(A) = 2A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan A diubah ke radian (A_rad = A_deg · π / 180) sebelum dikalikan 2R².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 60° = π/3 rad pada bola satuan, luas lune adalah 2(π/3) = 2π/3 ≈ 2,0944 (tepat 1/6 luas bola 4π).</p>

  <h4>Batas Cakupan</h4>
  <p>Luas dihitung dari sudut bukaan radian A; belum melibatkan luas segitiga tiga-sisi. Khusus 5B (Rumus luas lune): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 5A (Definisi lune (biangle) dan sudut bukaan A) serta menopang 5C (Pasangan lune antipodal yang saling menutupi) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Pastikan A diubah ke radian (A_rad = A_deg · π / 1'.</p>

  </details>

  <details>
  <summary><h3>C. Pasangan lune antipodal yang saling menutupi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dua lingkaran besar penuh membagi seluruh bola menjadi 4 lune: dua bersudut A dan dua bersudut π − A.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan pasangan lune antipodal yang saling menutupi menggunakan data Jumlah luas keempat lune: 2(2R²A) + 2(2R²(π − A)) = 4πR².</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa dua lingkaran besar penuh membagi seluruh bola menjadi 4 lune: dua bersudut A dan dua bersudut π − A; Inti teknis C5: Gunakan simetri antipodal P ↦ −P untuk mencocokkan dua lune berseberangan; Verifikasi numerik: Bila dua lingkaran besar berpotongan 45° (π/4), terbentuk dua lune berluas πR²/2 dan .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah luas keempat lune: 2(2R²A) + 2(2R²(π − A)) = 4πR².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simetri antipodal P ↦ −P untuk mencocokkan dua lune berseberangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila dua lingkaran besar berpotongan 45° (π/4), terbentuk dua lune berluas πR²/2 dan dua lune berluas 3πR²/2; jumlahnya tepat 4πR².</p>

  <h4>Batas Cakupan</h4>
  <p>Luas dihitung dari sudut bukaan radian A; belum melibatkan luas segitiga tiga-sisi. Khusus 5C (Pasangan lune antipodal yang saling menutupi): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 5B (Rumus luas lune: L(A) = 2R²A) serta menopang 5D (Kasus ekstrem lune: setengah bola (A = π)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada pasangan lune antipodal yang saling menutupi seperti yang terlihat dalam contoh Bila dua lingkaran besar berpotongan 45° (π/4.</p>

  </details>

  <details>
  <summary><h3>D. Kasus ekstrem lune: setengah bola (A = π)</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan batas A → 0 (luas → 0) dan A → π (belahan bola berluas 2πR²).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung kasus ekstrem lune: setengah bola (a = π) menggunakan data L(π) = 2R²π = 2πR² (tepat setengah luas bola).</p>

  <h4>Poin bahasan</h4>
  <p>Menafsirkan batas A → 0 (luas → 0) dan A → π (belahan bola berluas 2πR²); Inti teknis D5: Gunakan kasus ekstrem ini untuk menguji kewajaran rumus luas lune; Verifikasi numerik: Pada Bumi (R = 6.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L(π) = 2R²π = 2πR² (tepat setengah luas bola).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kasus ekstrem ini untuk menguji kewajaran rumus luas lune.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bumi (R = 6.371 km), satu zona waktu bujur 15° (π/12 rad) memiliki luas lune 2R²(π/12) = πR²/6 ≈ 2,125 × 10⁷ km².</p>

  <h4>Batas Cakupan</h4>
  <p>Luas dihitung dari sudut bukaan radian A; belum melibatkan luas segitiga tiga-sisi. Khusus 5D (Kasus ekstrem lune): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 5C (Pasangan lune antipodal yang saling menutupi) serta menopang 5E (Latihan proporsi luas lune pada bola Bumi) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai kasus ekstrem lune di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>E. Latihan proporsi luas lune pada bola Bumi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rumus L(A) = 2R²A pada pembagian wilayah bujur geografis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan latihan proporsi luas lune pada bola bumi menggunakan data Selisih bujur Δλ dalam derajat memberi luas lune = (Δλ / 360°) · 4πR² .</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan rumus L(A) = 2R²A pada pembagian wilayah bujur geografis; Inti teknis E5: Substitusikan Δλ dan R = 6.371 km; Verifikasi numerik: Selisih bujur 30° di Bumi (antara kutub utara dan kutub selatan) mencakup tepat 1/12 .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih bujur Δλ dalam derajat memberi luas lune = (Δλ / 360°) · 4πR² = (Δλ / 90°) πR².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan Δλ dan R = 6.371 km.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih bujur 30° di Bumi (antara kutub utara dan kutub selatan) mencakup tepat 1/12 luas permukaan Bumi ≈ 4,25 × 10⁷ km².</p>

  <h4>Batas Cakupan</h4>
  <p>Luas dihitung dari sudut bukaan radian A; belum melibatkan luas segitiga tiga-sisi. Khusus 5E (Latihan proporsi luas lune pada bola Bumi): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 setelah 5D dan menjembatani Bab 6 (Segitiga Sferis: Definisi, Syarat Sah, dan Antipodal) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh latihan proporsi luas lune pada bola bumi tanpa memeriksa orientasi atau skala R.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Segitiga Sferis: Definisi, Syarat Sah, dan Antipodal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan segitiga sferis Eulerian (setiap sisi &lt; π, setiap sudut &lt; π) beserta pengenalannya terhadap segitiga pelengkap.</p>

  <details>
  <summary><h3>A. Definisi segitiga sferis ABC yang sah (Eulerian)</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan segitiga sferis sebagai irisan 3 belahan bola tertutup yang dibatasi busur minor lingkaran besar penghubung 3 titik tak segaris-besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji definisi segitiga sferis abc yang sah (eulerian) menggunakan data Sisi a = d_S(B, C), b = d_S(C, A), c = d_S(A, B) dengan 0 &lt; a, b, c &lt; .</p>

  <h4>Poin bahasan</h4>
  <p>Menetapkan segitiga sferis sebagai irisan 3 belahan bola tertutup yang dibatasi busur minor lingkaran besar penghubung 3 titik tak segaris-besar; Inti teknis A6: Pastikan ketiga titik tidak berada pada satu lingkaran besar yang sama dan tidak ada pasangan antipodal; Verifikasi numerik: Segitiga tri-kuadranal: A(1, 0, 0), B(0, 1, 0), C(0, 0, 1) memiliki sisi a = b = c = .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisi a = d_S(B, C), b = d_S(C, A), c = d_S(A, B) dengan 0 &lt; a, b, c &lt; π dan 0 &lt; A, B, C &lt; π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ketiga titik tidak berada pada satu lingkaran besar yang sama dan tidak ada pasangan antipodal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga tri-kuadranal: A(1, 0, 0), B(0, 1, 0), C(0, 0, 1) memiliki sisi a = b = c = 90° dan sudut A = B = C = 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada segitiga Eulerian (setiap sisi dan sudut lebih kecil dari π). Khusus 6A (Definisi segitiga sferis ABC yang sah (Eulerian)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 5 (Bulan Sabit Sferis (Lune) dan Luasnya) dan menyiapkan Subbab 6B (Konvensi penamaan sisi berhadapan dengan sudut) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai definisi segitiga sferis abc yang sah (eulerian) di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi penamaan sisi berhadapan dengan sudut</h3></summary>

  <p><strong>Catatan:</strong> Membakukan notasi huruf besar A, B, C untuk sudut (dan verteks) serta huruf kecil a, b, c untuk panjang sudut pusat sisi di hadapannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan konvensi penamaan sisi berhadapan dengan sudut menggunakan data Sisi a berhadapan dengan sudut A.</p>

  <h4>Poin bahasan</h4>
  <p>Membakukan notasi huruf besar A, B, C untuk sudut (dan verteks) serta huruf kecil a, b, c untuk panjang sudut pusat sisi di hadapannya; Inti teknis B6: Selalu nyatakan satuan sisi (derajat/radian) secara eksplisit pada bola satuan; Verifikasi numerik: Jika A di khatulistiwa 0°, B di khatulistiwa 60°T, dan C di kutub utara, maka c = 60°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisi a berhadapan dengan sudut A; sisi b dengan B; sisi c dengan C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu nyatakan satuan sisi (derajat/radian) secara eksplisit pada bola satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika A di khatulistiwa 0°, B di khatulistiwa 60°T, dan C di kutub utara, maka c = 60°, a = 90°, b = 90°, sudut C = 60°, A = B = 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada segitiga Eulerian (setiap sisi dan sudut lebih kecil dari π). Khusus 6B (Konvensi penamaan sisi berhadapan dengan sudut): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 6A (Definisi segitiga sferis ABC yang sah (Eulerian)) serta menopang 6C (Tiga lingkaran besar membentuk 8 segitiga sferis) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh konvensi penamaan sisi berhadapan dengan sudut tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>C. Tiga lingkaran besar membentuk 8 segitiga sferis</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa perpotongan 3 lingkaran besar umum membagi seluruh permukaan bola menjadi tepat 8 segitiga yang berpasangan antipodal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung tiga lingkaran besar membentuk 8 segitiga sferis menggunakan data Ke-8 segitiga terdiri atas 4 pasang segitiga kongruen antipodal (misal.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa perpotongan 3 lingkaran besar umum membagi seluruh permukaan bola menjadi tepat 8 segitiga yang berpasangan antipodal; Inti teknis C6: Bila satu segitiga memiliki sisi (a, b, c), tiga segitiga tetangganya memiliki sisi (a, π−b, π−c), (π−a, b, π−c), dan (π−a, π−b, c); Verifikasi numerik: Tiga bidang koordinat x = 0, y = 0, z = 0 membagi bola menjadi 8 oktan yang masing-ma.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ke-8 segitiga terdiri atas 4 pasang segitiga kongruen antipodal (misal ABC dan A'B'C').</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila satu segitiga memiliki sisi (a, b, c), tiga segitiga tetangganya memiliki sisi (a, π−b, π−c), (π−a, b, π−c), dan (π−a, π−b, c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga bidang koordinat x = 0, y = 0, z = 0 membagi bola menjadi 8 oktan yang masing-masing adalah segitiga siku-siku tri-kuadranal.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada segitiga Eulerian (setiap sisi dan sudut lebih kecil dari π). Khusus 6C (Tiga lingkaran besar membentuk 8 segitiga sferis): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 6B (Konvensi penamaan sisi berhadapan dengan sudut) serta menopang 6D (Segitiga pelengkap (colunar triangle)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan tiga lingkaran besar membentuk 8 segitiga sferis, atau mengabaikan syarat Ke-8 segitiga terdiri atas 4 pasang segitiga .</p>

  </details>

  <details>
  <summary><h3>D. Segitiga pelengkap (colunar triangle)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan segitiga yang terbentuk dari sisa sebuah lune di samping segitiga ABC, dengan sisi (a, π − b, π − c) dan sudut (A, π − B, π − C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan segitiga pelengkap (colunar triangle) menggunakan data ABC ∪ A'BC membentuk lune bersudut A.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan segitiga yang terbentuk dari sisa sebuah lune di samping segitiga ABC, dengan sisi (a, π − b, π − c) dan sudut (A, π − B, π − C); Inti teknis D6: Ubah dua sisi dan dua sudut berdekatan ke suplemennya π − x; Verifikasi numerik: Jika ABC memiliki sisi (60°, 70°, 80°), segitiga kolunar terhadap A memiliki sisi (60.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ABC ∪ A'BC membentuk lune bersudut A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah dua sisi dan dua sudut berdekatan ke suplemennya π − x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ABC memiliki sisi (60°, 70°, 80°), segitiga kolunar terhadap A memiliki sisi (60°, 110°, 100°).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada segitiga Eulerian (setiap sisi dan sudut lebih kecil dari π). Khusus 6D (Segitiga pelengkap (colunar triangle)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 6C (Tiga lingkaran besar membentuk 8 segitiga sferis) serta menopang 6E (Segitiga sferis degenerat dan non-Eulerian (peringatan)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Ubah dua sisi dan dua sudut berdekatan ke suplemen'.</p>

  </details>

  <details>
  <summary><h3>E. Segitiga sferis degenerat dan non-Eulerian (peringatan)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan segitiga Eulerian (sisi, sudut &lt; π) dari segitiga refleks yang jarang dipakai pada penyelesaian standar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi segitiga sferis degenerat dan non-eulerian (peringatan) menggunakan data Segitiga dengan satu sisi ≥ π atau satu titik di busur antara dua lain.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan segitiga Eulerian (sisi, sudut &lt; π) dari segitiga refleks yang jarang dipakai pada penyelesaian standar; Inti teknis E6: Jika ada sisi &gt; π, gunakan busur minor 2π − s sebagai gantinya agar masuk konvensi standar; Verifikasi numerik: Tiga titik (0°, 0°), (0°, 90°), dan (0°, 180°) semuanya di khatulistiwa sehingga gaga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga dengan satu sisi ≥ π atau satu titik di busur antara dua lainnya disebut non-Eulerian atau degenerat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ada sisi &gt; π, gunakan busur minor 2π − s sebagai gantinya agar masuk konvensi standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga titik (0°, 0°), (0°, 90°), dan (0°, 180°) semuanya di khatulistiwa sehingga gagal membentuk segitiga sferis sejati.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada segitiga Eulerian (setiap sisi dan sudut lebih kecil dari π). Khusus 6E (Segitiga sferis degenerat dan non-Eulerian (peringatan)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 setelah 6D dan menjembatani Bab 7 (Segitiga Kutub (Polar Triangle) dan Dualitas) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada segitiga sferis degenerat dan non-eulerian (peringatan) seperti yang terlihat dalam contoh Tiga titik (0°, 0°), (0°, 90°), dan (0°, 180°.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Segitiga Kutub (Polar Triangle) dan Dualitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan salah satu alat paling ajaib di trigonometri sferis: segitiga kutub A'B'C' yang menukar peran sisi dan sudut.</p>

  <details>
  <summary><h3>A. Konstruksi segitiga kutub A'B'C' dari ABC</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan A' sebagai kutub lingkaran besar BC yang berada di belahan bola yang sama dengan A (dan serupa untuk B', C').</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan konstruksi segitiga kutub a'b'c' dari abc menggunakan data d_S(A, A') &lt; π/2, d_S(B, B') &lt; π/2, d_S(C, C') &lt; π/2.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan A' sebagai kutub lingkaran besar BC yang berada di belahan bola yang sama dengan A (dan serupa untuk B', C'); Inti teknis A7: Hitung A' = (B × C) / ||B × C|| dengan tanda dipilih sehingga A · A' &gt; 0; Verifikasi numerik: Untuk segitiga tri-kuadranal A(1,0,0), B(0,1,0), C(0,0,1), segitiga kutubnya berimpit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_S(A, A') &lt; π/2, d_S(B, B') &lt; π/2, d_S(C, C') &lt; π/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung A' = (B × C) / ||B × C|| dengan tanda dipilih sehingga A · A' &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga tri-kuadranal A(1,0,0), B(0,1,0), C(0,0,1), segitiga kutubnya berimpit tepat dengan dirinya sendiri (swadual!).</p>

  <h4>Batas Cakupan</h4>
  <p>Dualitas diturunkan khusus untuk segitiga kutub pada S². Khusus 7A (Konstruksi segitiga kutub A'B'C' dari ABC): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 6 (Segitiga Sferis: Definisi, Syarat Sah, dan Antipodal) dan menyiapkan Subbab 7B (Teorema timbal-balik: polar dari polar adalah segitiga asal) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Hitung A' = (B × C) / ||B × C|| dengan tanda dipil'.</p>

  </details>

  <details>
  <summary><h3>B. Teorema timbal-balik: polar dari polar adalah segitiga asal</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika A'B'C' adalah segitiga kutub dari ABC, maka ABC adalah segitiga kutub dari A'B'C'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung teorema timbal-balik: polar dari polar adalah segitiga asal menggunakan data d_S(A, B') = π/2 dan d_S(A, C') = π/2 ⇒ A adalah kutub lingkaran besar.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa jika A'B'C' adalah segitiga kutub dari ABC, maka ABC adalah segitiga kutub dari A'B'C'; Inti teknis B7: Gunakan simetri sifat tegak lurus A · B' = 0 dan A · C' = 0; Verifikasi numerik: Teorema ini menjadi dasar langsung bahwa setiap identitas sisi-sudut memiliki identit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_S(A, B') = π/2 dan d_S(A, C') = π/2 ⇒ A adalah kutub lingkaran besar B'C' di sisi A'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simetri sifat tegak lurus A · B' = 0 dan A · C' = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teorema ini menjadi dasar langsung bahwa setiap identitas sisi-sudut memiliki identitas dualnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dualitas diturunkan khusus untuk segitiga kutub pada S². Khusus 7B (Teorema timbal-balik): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 7A (Konstruksi segitiga kutub A'B'C' dari ABC) serta menopang 7C (Hubungan suplemen: a' = π − A dan A' = π − a) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada teorema timbal-balik: polar dari polar adalah segitiga asal seperti yang terlihat dalam contoh Teorema ini menjadi dasar langsung bahwa seti.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan suplemen: a' = π − A dan A' = π − a</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan identitas fundamental yang menukar sisi dan sudut antara segitiga asal dan segitiga kutubnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan hubungan suplemen: a' = π − a dan a' = π − a menggunakan data a' = π − A, b' = π − B, c' = π − C dan A' = π − a, B' = π − b, C' = π .</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan identitas fundamental yang menukar sisi dan sudut antara segitiga asal dan segitiga kutubnya; Inti teknis C7: Untuk memperoleh identitas dual dari rumus trigonometri sferis apa pun, ganti tiap sudut dengan π − sisi dan tiap sisi dengan π − sudut; Verifikasi numerik: Jika segitiga ABC memiliki sudut A = 70°, B = 80°, C = 90°, maka sisi segitiga kutubn.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = π − A, b' = π − B, c' = π − C dan A' = π − a, B' = π − b, C' = π − c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memperoleh identitas dual dari rumus trigonometri sferis apa pun, ganti tiap sudut dengan π − sisi dan tiap sisi dengan π − sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika segitiga ABC memiliki sudut A = 70°, B = 80°, C = 90°, maka sisi segitiga kutubnya adalah a' = 110°, b' = 100°, c' = 90°! (Todhunter, 2025).</p>

  <h4>Batas Cakupan</h4>
  <p>Dualitas diturunkan khusus untuk segitiga kutub pada S². Khusus 7C (Hubungan suplemen): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 7B (Teorema timbal-balik: polar dari polar adalah segitiga asal) serta menopang 7D (Bukti batas jumlah sudut (180° hingga 540°) lewat segitiga kutub) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai hubungan suplemen di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>D. Bukti batas jumlah sudut (180° hingga 540°) lewat segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan pertidaksamaan sisi 0 &lt; a' + b' + c' &lt; 2π pada segitiga kutub untuk membuktikan 180° &lt; A + B + C &lt; 540°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi bukti batas jumlah sudut (180° hingga 540°) lewat segitiga kutub menggunakan data 0 &lt; (π − A) + (π − B) + (π − C) &lt; 2π ⇔ π &lt; A + B + C &lt; 3π.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan pertidaksamaan sisi 0 &lt; a' + b' + c' &lt; 2π pada segitiga kutub untuk membuktikan 180° &lt; A + B + C &lt; 540°; Inti teknis D7: Tambahkan ketiga persamaan a' = π − A lalu pindah ruas; Verifikasi numerik: Karena π &lt; A + B + C &lt; 3π, segitiga dengan jumlah sudut 270° (tri-kuadranal) atau bah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>0 &lt; (π − A) + (π − B) + (π − C) &lt; 2π ⇔ π &lt; A + B + C &lt; 3π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan ketiga persamaan a' = π − A lalu pindah ruas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena π &lt; A + B + C &lt; 3π, segitiga dengan jumlah sudut 270° (tri-kuadranal) atau bahkan 400° sangat mungkin terjadi di permukaan bola!</p>

  <h4>Batas Cakupan</h4>
  <p>Dualitas diturunkan khusus untuk segitiga kutub pada S². Khusus 7D (Bukti batas jumlah sudut (180° hingga 540°) lewat segitiga kutub): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 7C (Hubungan suplemen: a' = π − A dan A' = π − a) serta menopang 7E (Contoh perhitungan lengkap segitiga kutub dari koordinat vektor) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh bukti batas jumlah sudut (180° hingga 540°) lewat segitiga kutub tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan lengkap segitiga kutub dari koordinat vektor</h3></summary>

  <p><strong>Catatan:</strong> Menghitung segitiga kutub eksplisit dan memverifikasi rumus a' = π − A secara numerik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan contoh perhitungan lengkap segitiga kutub dari koordinat vektor menggunakan data Gunakan hasil kali silang normalisasi untuk A', B', C', lalu hitung ja.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung segitiga kutub eksplisit dan memverifikasi rumus a' = π − A secara numerik; Inti teknis E7: Cek apakah a' + A = 180° tepat sampai desimal keempat; Verifikasi numerik: Jika A(1,0,0), B(0,1,0), dan C(0, 1/√2, 1/√2) (b = 90°, c = 90°, a = 45°), maka A' = .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hasil kali silang normalisasi untuk A', B', C', lalu hitung jarak sferis d_S(B', C').</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah a' + A = 180° tepat sampai desimal keempat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika A(1,0,0), B(0,1,0), dan C(0, 1/√2, 1/√2) (b = 90°, c = 90°, a = 45°), maka A' = (1, 0, 0), B' = (0, 1/√2, −1/√2), C' = (0, 0, 1); terlihat a' = d_S(B', C') = 135° = 180° − 45° = 180° − A!</p>

  <h4>Batas Cakupan</h4>
  <p>Dualitas diturunkan khusus untuk segitiga kutub pada S². Khusus 7E (Contoh perhitungan lengkap segitiga kutub dari koordinat vektor): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 setelah 7D dan menjembatani Bab 8 (Pertidaksamaan Sisi dan Sudut Segitiga Sferis) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan contoh perhitungan lengkap segitiga kutub dari koordinat vektor, atau mengabaikan syarat Gunakan hasil kali silang normalisasi untuk A.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pertidaksamaan Sisi dan Sudut Segitiga Sferis</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh syarat perlu agar tiga sisi (a, b, c) atau tiga sudut (A, B, C) benar-benar dapat membentuk segitiga sferis Eulerian.</p>

  <details>
  <summary><h3>A. Ketidaksamaan segitiga sferis: jumlah dua sisi dan selisih sisi</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan ketidaksamaan sisi langsung dari ketidaksamaan metrik jarak sferis (Bab 3E).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung ketidaksamaan segitiga sferis: jumlah dua sisi dan selisih sisi menggunakan data 0 &lt; a, b, c &lt; π (Todhunter, 2025).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan ketidaksamaan sisi langsung dari ketidaksamaan metrik jarak sferis (Bab 3E); Inti teknis A8: Uji ketiga pasang jumlah sisi harus lebih besar dari sisi ketiga; Verifikasi numerik: Sisi (40°, 50°, 100°) GAGAL membentuk segitiga sferis karena 40° + 50° = 90° &lt; 100°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>0 &lt; a, b, c &lt; π; a + b &gt; c, b + c &gt; a, c + a &gt; b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketiga pasang jumlah sisi harus lebih besar dari sisi ketiga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisi (40°, 50°, 100°) GAGAL membentuk segitiga sferis karena 40° + 50° = 90° &lt; 100°. Sisi (60°, 70°, 80°) LOLOS (Todhunter, 2025).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya syarat perlu berbasis panjang sisi dan besar sudut, bukan algoritma konstruksi. Khusus 8A (Ketidaksamaan segitiga sferis): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 7 (Segitiga Kutub (Polar Triangle) dan Dualitas) dan menyiapkan Subbab 8B (Batas keliling segitiga sferis (antara 0 dan 2π)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh ketidaksamaan segitiga sferis tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>B. Batas keliling segitiga sferis (antara 0 dan 2π)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah panjang ketiga sisi segitiga sferis selalu kurang dari satu lingkaran besar penuh (360°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan batas keliling segitiga sferis (antara 0 dan 2π) menggunakan data 0 &lt; a + b + c &lt; 2π (360°).</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa jumlah panjang ketiga sisi segitiga sferis selalu kurang dari satu lingkaran besar penuh (360°); Inti teknis B8: Jumlahkan a + b + c; Verifikasi numerik: Tiga sisi (130°, 130°, 130°) memenuhi ketidaksamaan segitiga 130 + 130 &gt; 130, tetapi .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>0 &lt; a + b + c &lt; 2π (360°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan a + b + c; gunakan sifat perpanjangan dua sisi hingga bertemu di titik antipodal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga sisi (130°, 130°, 130°) memenuhi ketidaksamaan segitiga 130 + 130 &gt; 130, tetapi GAGAL karena kelilingnya 390° &gt; 360°! (Todhunter, 2025).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya syarat perlu berbasis panjang sisi dan besar sudut, bukan algoritma konstruksi. Khusus 8B (Batas keliling segitiga sferis (antara 0 dan 2π)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 8A (Ketidaksamaan segitiga sferis: jumlah dua sisi dan selisih sisi) serta menopang 8C (Ketidaksamaan sudut hasil dualitas segitiga kutub) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan batas keliling segitiga sferis (antara 0 dan 2π), atau mengabaikan syarat 0 &lt; a + b + c &lt; 2π (360°)..</p>

  </details>

  <details>
  <summary><h3>C. Ketidaksamaan sudut hasil dualitas segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan ketidaksamaan sisi pada segitiga kutub untuk memperoleh syarat A + B − C &lt; π.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi ketidaksamaan sudut hasil dualitas segitiga kutub menggunakan data Untuk semua sudut: A + B + C &gt; π, A + B + C &lt; 3π, dan A + B &lt; π + C.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan ketidaksamaan sisi pada segitiga kutub untuk memperoleh syarat A + B − C &lt; π; Inti teknis C8: Substitusi a' = π − A ke a' + b' &gt; c' menghasilkan π − A + π − B &gt; π − C ⇔ A + B − C &lt; π; Verifikasi numerik: Sudut (170°, 170°, 10°) memenuhi 180° &lt; 350° &lt; 540°, tetapi GAGAL karena 170° + 170° .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua sudut: A + B + C &gt; π, A + B + C &lt; 3π, dan A + B &lt; π + C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi a' = π − A ke a' + b' &gt; c' menghasilkan π − A + π − B &gt; π − C ⇔ A + B − C &lt; π.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sudut (170°, 170°, 10°) memenuhi 180° &lt; 350° &lt; 540°, tetapi GAGAL karena 170° + 170° − 10° = 330° &gt; 180°! (Todhunter, 2025).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya syarat perlu berbasis panjang sisi dan besar sudut, bukan algoritma konstruksi. Khusus 8C (Ketidaksamaan sudut hasil dualitas segitiga kutub): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 8B (Batas keliling segitiga sferis (antara 0 dan 2π)) serta menopang 8D (Hubungan urutan sisi dan sudut berhadapan) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Substitusi a' = π − A ke a' + b' &gt; c' menghasilkan'.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan urutan sisi dan sudut berhadapan</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa dalam segitiga sferis berlaku a &gt; b ⇔ A &gt; B dan a = b ⇔ A = B (segitiga sama kaki).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan hubungan urutan sisi dan sudut berhadapan menggunakan data a = b ⇔ A = B.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa dalam segitiga sferis berlaku a &gt; b ⇔ A &gt; B dan a = b ⇔ A = B (segitiga sama kaki); Inti teknis D8: Gunakan simetri lipat untuk sama kaki dan ketidaksamaan sisi untuk kasus tak sama; Verifikasi numerik: Jika suatu segitiga sferis memiliki dua sisi sama panjang 75° dan 75°, kedua sudut di.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a = b ⇔ A = B; a &gt; b ⇔ A &gt; B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simetri lipat untuk sama kaki dan ketidaksamaan sisi untuk kasus tak sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu segitiga sferis memiliki dua sisi sama panjang 75° dan 75°, kedua sudut di hadapannya pasti sama besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya syarat perlu berbasis panjang sisi dan besar sudut, bukan algoritma konstruksi. Khusus 8D (Hubungan urutan sisi dan sudut berhadapan): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 8C (Ketidaksamaan sudut hasil dualitas segitiga kutub) serta menopang 8E (Daftar periksa validitas 3 sisi dan 3 sudut) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada hubungan urutan sisi dan sudut berhadapan seperti yang terlihat dalam contoh Jika suatu segitiga sferis memiliki dua sisi .</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa validitas 3 sisi dan 3 sudut</h3></summary>

  <p><strong>Catatan:</strong> Menyusun checklist cepat untuk menolak tripel sisi atau tripel sudut yang mustahil sebelum melakukan perhitungan panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji daftar periksa validitas 3 sisi dan 3 sudut menggunakan data Cek (SSS): 0 &lt; s_i &lt; 180°, jumlah 2 &gt; ketiga, total &lt; 360°. Cek (AAA):.</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun checklist cepat untuk menolak tripel sisi atau tripel sudut yang mustahil sebelum melakukan perhitungan panjang; Inti teknis E8: Jalankan ketiga cek secara berurutan pada setiap soal baru; Verifikasi numerik: Tripel sudut (100°, 110°, 120°): total = 330° ∈ (180°, 540°), dan 110 + 120 − 100 = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek (SSS): 0 &lt; s_i &lt; 180°, jumlah 2 &gt; ketiga, total &lt; 360°. Cek (AAA): 0 &lt; θ_i &lt; 180°, total ∈ (180°, 540°), θ_i + θ_j − θ_k &lt; 180°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan ketiga cek secara berurutan pada setiap soal baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tripel sudut (100°, 110°, 120°): total = 330° ∈ (180°, 540°), dan 110 + 120 − 100 = 130° &lt; 180° ⇒ VALID!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya syarat perlu berbasis panjang sisi dan besar sudut, bukan algoritma konstruksi. Khusus 8E (Daftar periksa validitas 3 sisi dan 3 sudut): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 setelah 8D dan menjembatani Bab 9 (Lebihan Sferis (Spherical Excess) dan Teorema Girard) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai daftar periksa validitas 3 sisi dan 3 sudut di luar domain Eulerian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Lebihan Sferis (Spherical Excess) dan Teorema Girard</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan rumus klasik Girard untuk luas segitiga sferis: Luas = R²E, dengan E = A + B + C − π dalam radian.</p>

  <details>
  <summary><h3>A. Definisi lebihan sferis E = A + B + C − π</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan spherical excess E sebagai kelebihan jumlah ketiga sudut segitiga sferis dari 180° (π radian).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan definisi lebihan sferis e = a + b + c − π menggunakan data E = A + B + C − π (radian), atau E_deg = A + B + C − 180°.</p>

  <h4>Poin bahasan</h4>
  <p>Mendefinisikan spherical excess E sebagai kelebihan jumlah ketiga sudut segitiga sferis dari 180° (π radian); Inti teknis A9: Selalu konversikan E_deg ke radian dengan E = E_deg · (π / 180) sebelum menghitung luas; Verifikasi numerik: Untuk segitiga tri-kuadranal (90°, 90°, 90°), E = 270° − 180° = 90° = π/2 rad.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E = A + B + C − π (radian), atau E_deg = A + B + C − 180°; rentang 0 &lt; E &lt; 2π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konversikan E_deg ke radian dengan E = E_deg · (π / 180) sebelum menghitung luas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga tri-kuadranal (90°, 90°, 90°), E = 270° − 180° = 90° = π/2 rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus Girard berlaku pada permukaan bola; geometri hiperbolik berada di cabang Geometri. Khusus 9A (Definisi lebihan sferis E = A + B + C − π): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 8 (Pertidaksamaan Sisi dan Sudut Segitiga Sferis) dan menyiapkan Subbab 9B (Bukti elegan Teorema Girard memakai enam lune) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada definisi lebihan sferis e = a + b + c − π seperti yang terlihat dalam contoh Untuk segitiga tri-kuadranal (90°, 90°, 90°),.</p>

  </details>

  <details>
  <summary><h3>B. Bukti elegan Teorema Girard memakai enam lune</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah luas enam lune bersudut A, B, C menutup seluruh bola sekali ditambah 4 kali luas segitiga ABC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi bukti elegan teorema girard memakai enam lune menggunakan data 2(2R²A) + 2(2R²B) + 2(2R²C) = 4πR² + 4·Luas(ABC) ⇒ Luas(ABC) = R²(A + .</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa jumlah luas enam lune bersudut A, B, C menutup seluruh bola sekali ditambah 4 kali luas segitiga ABC; Inti teknis B9: Gunakan pasangan segitiga antipodal A'B'C' agar ketiga pasang lune menutupi seluruh bola tanpa celah; Verifikasi numerik: Substitusi E = π/2 pada segitiga tri-kuadranal memberi Luas = R²(π/2) = πR²/2, tepat .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>2(2R²A) + 2(2R²B) + 2(2R²C) = 4πR² + 4·Luas(ABC) ⇒ Luas(ABC) = R²(A + B + C − π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pasangan segitiga antipodal A'B'C' agar ketiga pasang lune menutupi seluruh bola tanpa celah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Substitusi E = π/2 pada segitiga tri-kuadranal memberi Luas = R²(π/2) = πR²/2, tepat 1/8 dari luas total bola 4πR²!</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus Girard berlaku pada permukaan bola; geometri hiperbolik berada di cabang Geometri. Khusus 9B (Bukti elegan Teorema Girard memakai enam lune): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 9A (Definisi lebihan sferis E = A + B + C − π) serta menopang 9C (Luas segitiga sferis pada bola Bumi (skala kecil vs besar)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai bukti elegan teorema girard memakai enam lune di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>C. Luas segitiga sferis pada bola Bumi (skala kecil vs besar)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung luas segitiga geografis dan membandingkannya dengan rumus segitiga datar untuk melihat pengaruh kelengkungan Bumi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan luas segitiga sferis pada bola bumi (skala kecil vs besar) menggunakan data Luas = R²E dengan R = 6.371 km (R² ≈ 4,059 × 10⁷ km²).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung luas segitiga geografis dan membandingkannya dengan rumus segitiga datar untuk melihat pengaruh kelengkungan Bumi; Inti teknis C9: Perhatikan bahwa 1 detik busur lebihan sferis (E = 1'') setara dengan luas sekitar 196,8 km² di Bumi!; Verifikasi numerik: Segitiga kecil dengan lebihan sudut hanya E = 1' = 1/60° ≈ 2,9089 × 10⁻⁴ rad sudah me.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas = R²E dengan R = 6.371 km (R² ≈ 4,059 × 10⁷ km²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa 1 detik busur lebihan sferis (E = 1'') setara dengan luas sekitar 196,8 km² di Bumi!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga kecil dengan lebihan sudut hanya E = 1' = 1/60° ≈ 2,9089 × 10⁻⁴ rad sudah memiliki luas ≈ 11.807 km².</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus Girard berlaku pada permukaan bola; geometri hiperbolik berada di cabang Geometri. Khusus 9C (Luas segitiga sferis pada bola Bumi (skala kecil vs besar)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 9B (Bukti elegan Teorema Girard memakai enam lune) serta menopang 9D (Menghitung batas lebihan sferis E dari 0 hingga 2π) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh luas segitiga sferis pada bola bumi (skala kecil vs besar) tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung batas lebihan sferis E dari 0 hingga 2π</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara visual bagaimana segitiga sangat kecil memberi E → 0 (mendekati datar) dan segitiga sangat besar mendekati belahan bola memberi E → 2π.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji menghitung batas lebihan sferis e dari 0 hingga 2π menggunakan data Batas bawah E → 0⁺ (geometri Euclidean lokal).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara visual bagaimana segitiga sangat kecil memberi E → 0 (mendekati datar) dan segitiga sangat besar mendekati belahan bola memberi E → 2π; Inti teknis D9: Bandingkan E dengan luas total bola 4πR²; Verifikasi numerik: Tidak ada segitiga sferis Eulerian yang memiliki luas melebihi setengah permukaan bol.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah E → 0⁺ (geometri Euclidean lokal); batas atas E → 2π⁻ (luas → 2πR²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan E dengan luas total bola 4πR².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tidak ada segitiga sferis Eulerian yang memiliki luas melebihi setengah permukaan bola (2πR²).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus Girard berlaku pada permukaan bola; geometri hiperbolik berada di cabang Geometri. Khusus 9D (Menghitung batas lebihan sferis E dari 0 hingga 2π): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 9C (Luas segitiga sferis pada bola Bumi (skala kecil vs besar)) serta menopang 9E (Contoh perhitungan terpadu lebihan sferis dan luas) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan menghitung batas lebihan sferis e dari 0 hingga 2π, atau mengabaikan syarat Batas bawah E → 0⁺ (geometri Euclidean lokal).</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan terpadu lebihan sferis dan luas</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan perhitungan luas segitiga sferis dengan sudut dalam derajat-menit-detik (DMS).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan contoh perhitungan terpadu lebihan sferis dan luas menggunakan data Ubah DMS ke derajat desimal → hitung E_deg = A + B + C − 180° → konver.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan perhitungan luas segitiga sferis dengan sudut dalam derajat-menit-detik (DMS); Inti teknis E9: Jaga ketelitian minimal 6 angka penting saat E sangat kecil; Verifikasi numerik: Untuk A = 72°30', B = 64°15', C = 53°15': A + B + C = 190° ⇒ E = 10° = π/18 rad ≈ 0,1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ubah DMS ke derajat desimal → hitung E_deg = A + B + C − 180° → konversi ke radian → kalikan R².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga ketelitian minimal 6 angka penting saat E sangat kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 72°30', B = 64°15', C = 53°15': A + B + C = 190° ⇒ E = 10° = π/18 rad ≈ 0,174533 rad. Pada bola R = 10 cm, luas = 100 × 0,174533 ≈ 17,45 cm².</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus Girard berlaku pada permukaan bola; geometri hiperbolik berada di cabang Geometri. Khusus 9E (Contoh perhitungan terpadu lebihan sferis dan luas): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 setelah 9D dan menjembatani Bab 10 (Poligon Sferis dan Generalisasi Teorema Girard) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Jaga ketelitian minimal 6 angka penting saat E san'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Poligon Sferis dan Generalisasi Teorema Girard</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas Teorema Girard ke poligon sferis cembung dengan n sisi melalui triangulasi dari satu sudut.</p>

  <details>
  <summary><h3>A. Pembagian poligon sferis n-sisi menjadi n − 2 segitiga</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa poligon sferis cembung n-sisi memiliki lebihan sudut E_n = ∑ θ_i − (n − 2)π.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi pembagian poligon sferis n-sisi menjadi n − 2 segitiga menggunakan data Luas(P_n) = R² (∑_{i=1}^{n} θ_i − (n − 2)π).</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa poligon sferis cembung n-sisi memiliki lebihan sudut E_n = ∑ θ_i − (n − 2)π; Inti teknis A10: Tarik n − 3 diagonal lingkaran besar dari satu titik sudut ke semua sudut tak bersebelahan; Verifikasi numerik: Sebuah segiempat sferis dengan keempat sudut 100° memiliki E_4 = 400° − 360° = 40° = .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas(P_n) = R² (∑_{i=1}^{n} θ_i − (n − 2)π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik n − 3 diagonal lingkaran besar dari satu titik sudut ke semua sudut tak bersebelahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah segiempat sferis dengan keempat sudut 100° memiliki E_4 = 400° − 360° = 40° = 2π/9 rad ≈ 0,6981 rad, sehingga luasnya ≈ 0,6981 R².</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya poligon sferis cembung; poligon cekung berpotongan diri berada di luar bahasan. Khusus 10A (Pembagian poligon sferis n-sisi menjadi n − 2 segitiga): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 9 (Lebihan Sferis (Spherical Excess) dan Teorema Girard) dan menyiapkan Subbab 10B (Kasus khusus segiempat sferis dan bujur sangkar sferis) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan pembagian poligon sferis n-sisi menjadi n − 2 segitiga, atau mengabaikan syarat Luas(P_n) = R² (∑_{i=1}^{n} θ_i − (n − 2)π)..</p>

  </details>

  <details>
  <summary><h3>B. Kasus khusus segiempat sferis dan bujur sangkar sferis</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa di permukaan bola tidak ada persegi panjang dengan keempat sudut 90°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan kasus khusus segiempat sferis dan bujur sangkar sferis menggunakan data Jika θ_1 = θ_2 = θ_3 = θ_4 = 90°, maka E_4 = 360° − 360° = 0 ⇒ luas = .</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa di permukaan bola tidak ada persegi panjang dengan keempat sudut 90°; Inti teknis B10: Perlihatkan bahwa sisi berhadapan dengan sudut 90° pada bujur sangkar sferis harus melengkung lebih pendek dari khatulistiwa; Verifikasi numerik: Suatu daerah lintang-bujur di antara 0°U dan 45°U memang membentuk sudut 90° di khatu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika θ_1 = θ_2 = θ_3 = θ_4 = 90°, maka E_4 = 360° − 360° = 0 ⇒ luas = 0 (mustahil!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perlihatkan bahwa sisi berhadapan dengan sudut 90° pada bujur sangkar sferis harus melengkung lebih pendek dari khatulistiwa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu daerah lintang-bujur di antara 0°U dan 45°U memang membentuk sudut 90° di khatulistiwa, tetapi sisi atasnya (45°U) adalah lingkaran kecil, bukan lingkaran besar!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya poligon sferis cembung; poligon cekung berpotongan diri berada di luar bahasan. Khusus 10B (Kasus khusus segiempat sferis dan bujur sangkar sferis): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 10A (Pembagian poligon sferis n-sisi menjadi n − 2 segitiga) serta menopang 10C (Hubungan poligon sferis dengan sudut luar) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Perlihatkan bahwa sisi berhadapan dengan sudut 90°'.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan poligon sferis dengan sudut luar</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus alternatif luas poligon memakai jumlah sudut luar β_i = π − θ_i: Luas = R²(2π − ∑ β_i).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji hubungan poligon sferis dengan sudut luar menggunakan data ∑ θ_i − (n − 2)π = 2π − ∑ (π − θ_i) = 2π − ∑ β_i.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan rumus alternatif luas poligon memakai jumlah sudut luar β_i = π − θ_i: Luas = R²(2π − ∑ β_i); Inti teknis C10: Gunakan β_i = π − θ_i pada setiap verteks poligon cembung; Verifikasi numerik: Jika lima sudut luar sebuah segilima sferis semuanya 60° (π/3), maka ∑ β_i = 5π/3 dan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∑ θ_i − (n − 2)π = 2π − ∑ (π − θ_i) = 2π − ∑ β_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan β_i = π − θ_i pada setiap verteks poligon cembung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika lima sudut luar sebuah segilima sferis semuanya 60° (π/3), maka ∑ β_i = 5π/3 dan luas = R²(2π − 5π/3) = (π/3)R².</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya poligon sferis cembung; poligon cekung berpotongan diri berada di luar bahasan. Khusus 10C (Hubungan poligon sferis dengan sudut luar): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 10B (Kasus khusus segiempat sferis dan bujur sangkar sferis) serta menopang 10D (Cacat sudut polihedra dan kaitan dengan bola) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada hubungan poligon sferis dengan sudut luar seperti yang terlihat dalam contoh Jika lima sudut luar sebuah segilima sferis s.</p>

  </details>

  <details>
  <summary><h3>D. Cacat sudut polihedra dan kaitan dengan bola</h3></summary>

  <p><strong>Catatan:</strong> Memproyeksikan polihedron konveks dari pusatnya ke bola satuan sehingga jumlah lebihan semua muka tepat sama dengan 4π.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan cacat sudut polihedra dan kaitan dengan bola menggunakan data ∑_{muka} Luas(muka) = 4πR² ⇒ ∑ E_muka = 4π.</p>

  <h4>Poin bahasan</h4>
  <p>Memproyeksikan polihedron konveks dari pusatnya ke bola satuan sehingga jumlah lebihan semua muka tepat sama dengan 4π; Inti teknis D10: Cek pada kubus (6 persegi, tiap sudut 120°): tiap muka E = 4(120°) − 360° = 120° = 2π/3; Verifikasi numerik: Pada tetrahedron beraturan, tiap sudut segitiga sferisnya 120° ⇒ E = 180° = π; 4 × π .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∑_{muka} Luas(muka) = 4πR² ⇒ ∑ E_muka = 4π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek pada kubus (6 persegi, tiap sudut 120°): tiap muka E = 4(120°) − 360° = 120° = 2π/3; 6 × 2π/3 = 4π!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tetrahedron beraturan, tiap sudut segitiga sferisnya 120° ⇒ E = 180° = π; 4 × π = 4π!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya poligon sferis cembung; poligon cekung berpotongan diri berada di luar bahasan. Khusus 10D (Cacat sudut polihedra dan kaitan dengan bola): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 10C (Hubungan poligon sferis dengan sudut luar) serta menopang 10E (Latihan perhitungan luas poligon sferis) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai cacat sudut polihedra dan kaitan dengan bola di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>E. Latihan perhitungan luas poligon sferis</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rumus E_n pada segilima dan segienam sferis beraturan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung latihan perhitungan luas poligon sferis menggunakan data Untuk poligon beraturan n-sisi bersudut θ: Luas = R²(nθ − (n − 2)π).</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan rumus E_n pada segilima dan segienam sferis beraturan; Inti teknis E10: Cek batas bawah θ &gt; (n − 2)π / n (sudut poligon Euclidean); Verifikasi numerik: Pada segilima sferis beraturan bersudut 112° (lebih dari 108°), E_5 = 560° − 540° = 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk poligon beraturan n-sisi bersudut θ: Luas = R²(nθ − (n − 2)π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas bawah θ &gt; (n − 2)π / n (sudut poligon Euclidean).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segilima sferis beraturan bersudut 112° (lebih dari 108°), E_5 = 560° − 540° = 20° = π/9 rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya poligon sferis cembung; poligon cekung berpotongan diri berada di luar bahasan. Khusus 10E (Latihan perhitungan luas poligon sferis): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 setelah 10D dan menjembatani Bab 11 (Segitiga Sferis di Berbagai Posisi Khusus) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh latihan perhitungan luas poligon sferis tanpa memeriksa orientasi atau skala R.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Segitiga Sferis di Berbagai Posisi Khusus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah bentuk-bentuk segitiga istimewa: siku-siku, kuadranal, tri-kuadranal, dan sama sisi (sebelum masuk ke Aturan Napier di Buku 21).</p>

  <details>
  <summary><h3>A. Segitiga sama sisi sferis (a = b = c)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa pada segitiga sama sisi sferis, A = B = C &gt; 60° dan sudut meningkat seiring panjang sisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan segitiga sama sisi sferis (a = b = c) menggunakan data a = b = c ⇒ A = B = C ∈ (π/3, π).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa pada segitiga sama sisi sferis, A = B = C &gt; 60° dan sudut meningkat seiring panjang sisi; Inti teknis A11: Untuk segitiga kecil, A ≈ 60° + a²/(4√3) dalam radian; Verifikasi numerik: Segitiga sama sisi bersisi 90° memiliki ketiga sudut tepat 90°; segitiga sama sisi be.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a = b = c ⇒ A = B = C ∈ (π/3, π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk segitiga kecil, A ≈ 60° + a²/(4√3) dalam radian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga sama sisi bersisi 90° memiliki ketiga sudut tepat 90°; segitiga sama sisi bersisi 120° memiliki ketiga sudut &gt; 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus segitiga siku-siku disiapkan di sini; Aturan Napier penuh milik Buku 21. Khusus 11A (Segitiga sama sisi sferis (a = b = c)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 10 (Poligon Sferis dan Generalisasi Teorema Girard) dan menyiapkan Subbab 11B (Segitiga sama kaki sferis dan simetri garis bagi) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai segitiga sama sisi sferis (a = b = c) di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>B. Segitiga sama kaki sferis dan simetri garis bagi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa garis tinggi, garis berat, dan garis bagi dari sudut puncak berimpit pada segitiga sama kaki sferis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji segitiga sama kaki sferis dan simetri garis bagi menggunakan data b = c ⇒ B = C.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa garis tinggi, garis berat, dan garis bagi dari sudut puncak berimpit pada segitiga sama kaki sferis; Inti teknis B11: Gunakan sifat refleksi terhadap bidang pusat lingkaran besar dari puncak ke titik tengah alas; Verifikasi numerik: Setiap segitiga sama kaki sferis dapat dipecah menjadi dua segitiga siku-siku identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b = c ⇒ B = C; garis berat dari A membagi segitiga menjadi dua segitiga siku-siku sferis kongruen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat refleksi terhadap bidang pusat lingkaran besar dari puncak ke titik tengah alas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap segitiga sama kaki sferis dapat dipecah menjadi dua segitiga siku-siku identik (siap untuk Buku 21!).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus segitiga siku-siku disiapkan di sini; Aturan Napier penuh milik Buku 21. Khusus 11B (Segitiga sama kaki sferis dan simetri garis bagi): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 11A (Segitiga sama sisi sferis (a = b = c)) serta menopang 11C (Segitiga siku-siku sferis (satu, dua, atau tiga sudut 90°)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh segitiga sama kaki sferis dan simetri garis bagi tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>C. Segitiga siku-siku sferis (satu, dua, atau tiga sudut 90°)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa segitiga sferis boleh memiliki 1, 2, atau bahkan 3 sudut siku-siku sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan segitiga siku-siku sferis (satu, dua, atau tiga sudut 90°) menggunakan data 1 sudut 90° (normal).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan mengapa segitiga sferis boleh memiliki 1, 2, atau bahkan 3 sudut siku-siku sekaligus; Inti teknis C11: Pastikan 180° &lt; A + B + C &lt; 540° tetap terpenuhi pada ketiga jenis; Verifikasi numerik: Segitiga (khatulistiwa 0°, khatulistiwa 40°T, kutub utara) adalah birektangular: A = .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1 sudut 90° (normal); 2 sudut 90° (birektangular, dua sisi 90°); 3 sudut 90° (trirektangular, semua sisi 90°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan 180° &lt; A + B + C &lt; 540° tetap terpenuhi pada ketiga jenis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga (khatulistiwa 0°, khatulistiwa 40°T, kutub utara) adalah birektangular: A = B = 90°, C = 40°, a = b = 90°, c = 40°.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus segitiga siku-siku disiapkan di sini; Aturan Napier penuh milik Buku 21. Khusus 11C (Segitiga siku-siku sferis (satu, dua, atau tiga sudut 90°)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 11B (Segitiga sama kaki sferis dan simetri garis bagi) serta menopang 11D (Segitiga kuadranal (satu sisi tepat 90°)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan segitiga siku-siku sferis (satu, dua, atau tiga sudut 90°), atau mengabaikan syarat 1 sudut 90° (normal).</p>

  </details>

  <details>
  <summary><h3>D. Segitiga kuadranal (satu sisi tepat 90°)</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan segitiga yang salah satu sisinya berukuran 90° (π/2) dan kaitannya sebagai kutub dari segitiga siku-siku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung segitiga kuadranal (satu sisi tepat 90°) menggunakan data Segitiga ABC kuadranal (c = 90°) ⇔ segitiga kutub A'B'C' siku-siku (C'.</p>

  <h4>Poin bahasan</h4>
  <p>Mengenalkan segitiga yang salah satu sisinya berukuran 90° (π/2) dan kaitannya sebagai kutub dari segitiga siku-siku; Inti teknis D11: Gunakan hubungan suplemen Bab 7C; Verifikasi numerik: Setiap segitiga dengan satu titik di kutub utara dan dua titik lain di khatulistiwa b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga ABC kuadranal (c = 90°) ⇔ segitiga kutub A'B'C' siku-siku (C' = 90°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hubungan suplemen Bab 7C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap segitiga dengan satu titik di kutub utara dan dua titik lain di khatulistiwa bersifat birektangular sekaligus bi-kuadranal.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus segitiga siku-siku disiapkan di sini; Aturan Napier penuh milik Buku 21. Khusus 11D (Segitiga kuadranal (satu sisi tepat 90°)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 11C (Segitiga siku-siku sferis (satu, dua, atau tiga sudut 90°)) serta menopang 11E (Ringkasan batas nilai sudut pada segitiga siku-siku) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Gunakan hubungan suplemen Bab 7C.'.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan batas nilai sudut pada segitiga siku-siku</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan tabel kasus tanda sisi-sudut (lancip vs tumpul) pada segitiga dengan C = 90° sebagai jembatan ke Buku 21.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan ringkasan batas nilai sudut pada segitiga siku-siku menggunakan data Pada segitiga siku-siku sferis, sisi a dan sudut di hadapannya A selal.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan tabel kasus tanda sisi-sudut (lancip vs tumpul) pada segitiga dengan C = 90° sebagai jembatan ke Buku 21; Inti teknis E11: Catat bahwa tidak ada kewajiban A + B = 90° di permukaan bola!; Verifikasi numerik: Pada segitiga tri-kuadranal, C = 90° tetapi A + B = 180° (bukan 90°!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada segitiga siku-siku sferis, sisi a dan sudut di hadapannya A selalu berada pada kuadran yang sama (keduanya lancip, keduanya tumpul, atau keduanya 90°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat bahwa tidak ada kewajiban A + B = 90° di permukaan bola!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal, C = 90° tetapi A + B = 180° (bukan 90°!).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat khusus segitiga siku-siku disiapkan di sini; Aturan Napier penuh milik Buku 21. Khusus 11E (Ringkasan batas nilai sudut pada segitiga siku-siku): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 setelah 11D dan menjembatani Bab 12 (Batas Geometris Datar (R → ∞) dan Aproksimasi Lokal) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada ringkasan batas nilai sudut pada segitiga siku-siku seperti yang terlihat dalam contoh Pada segitiga tri-kuadranal, C = 90° tetapi A.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas Geometris Datar (R → ∞) dan Aproksimasi Lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana geometri sferis mereduksi secara mulus ke geometri bidang Euclidean ketika ukuran segitiga sangat kecil dibandingkan jari-jari R.</p>

  <details>
  <summary><h3>A. Skala sudut pusat a = s_a / R saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Mengganti sisi sudut a, b, c dengan panjang fisik s_a/R, s_b/R, s_c/R dan mengamati perilakunya saat R membesar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji skala sudut pusat a = s_a / r saat r → ∞ menggunakan data sin(s/R) ≈ s/R − s³/(6R³), cos(s/R) ≈ 1 − s²/(2R²).</p>

  <h4>Poin bahasan</h4>
  <p>Mengganti sisi sudut a, b, c dengan panjang fisik s_a/R, s_b/R, s_c/R dan mengamati perilakunya saat R membesar; Inti teknis A12: Gunakan ekspansi deret Taylor orde 1 atau 2 untuk s/R ≪ 1; Verifikasi numerik: Untuk segitiga bersisi s = 10 km di Bumi (R = 6.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(s/R) ≈ s/R − s³/(6R³), cos(s/R) ≈ 1 − s²/(2R²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ekspansi deret Taylor orde 1 atau 2 untuk s/R ≪ 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga bersisi s = 10 km di Bumi (R = 6.371 km), s/R ≈ 0,00157 rad sehingga sin(s/R) dan s/R cocok sampai 6 angka di belakang koma!</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan Taylor hanya valid saat panjang sisi fisik jauh lebih kecil dari R. Khusus 12A (Skala sudut pusat a = s_a / R saat R → ∞): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 11 (Segitiga Sferis di Berbagai Posisi Khusus) dan menyiapkan Subbab 12B (Konvergensi jumlah sudut ke 180° dan E → 0) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Gunakan ekspansi deret Taylor orde 1 atau 2 untuk '.</p>

  </details>

  <details>
  <summary><h3>B. Konvergensi jumlah sudut ke 180° dan E → 0</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa untuk segitiga kecil bersisi fisik tetap, lebihan sferis E = Luas / R² → 0 saat R → ∞.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan konvergensi jumlah sudut ke 180° dan e → 0 menggunakan data E = A + B + C − π ≈ (Luas_datar) / R².</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa untuk segitiga kecil bersisi fisik tetap, lebihan sferis E = Luas / R² → 0 saat R → ∞; Inti teknis B12: Bagi luas segitiga datar dengan R² untuk menaksir besar lebihan sudut; Verifikasi numerik: Segitiga sama sisi 1 km² di Bumi memiliki lebihan sudut E ≈ 1 / (6371)² ≈ 2,46 × 10⁻⁸.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E = A + B + C − π ≈ (Luas_datar) / R².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi luas segitiga datar dengan R² untuk menaksir besar lebihan sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga sama sisi 1 km² di Bumi memiliki lebihan sudut E ≈ 1 / (6371)² ≈ 2,46 × 10⁻⁸ rad ≈ 0,0051 detik busur — jauh di bawah batas alat ukur biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan Taylor hanya valid saat panjang sisi fisik jauh lebih kecil dari R. Khusus 12B (Konvergensi jumlah sudut ke 180° dan E → 0): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 12A (Skala sudut pusat a = s_a / R saat R → ∞) serta menopang 12C (Teorema Legendre (pratinjau koreksi kelengkungan)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada konvergensi jumlah sudut ke 180° dan e → 0 seperti yang terlihat dalam contoh Segitiga sama sisi 1 km² di Bumi memiliki leb.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Legendre (pratinjau koreksi kelengkungan)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan aturan praktis survei geodesi: kurangi tiap sudut segitiga sferis kecil sebesar E/3 lalu hitung sebagai segitiga datar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung teorema legendre (pratinjau koreksi kelengkungan) menggunakan data A' = A − E/3, B' = B − E/3, C' = C − E/3 memenuhi A' + B' + C' = 180°.</p>

  <h4>Poin bahasan</h4>
  <p>Memperkenalkan aturan praktis survei geodesi: kurangi tiap sudut segitiga sferis kecil sebesar E/3 lalu hitung sebagai segitiga datar; Inti teknis C12: Gunakan koreksi Legendre bila sisi segitiga &lt; 200 km di Bumi; Verifikasi numerik: Bila segitiga geodesi memiliki sudut A = 60°00'03'', B = 60°00'03'', C = 60°00'03'', .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A' = A − E/3, B' = B − E/3, C' = C − E/3 memenuhi A' + B' + C' = 180°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koreksi Legendre bila sisi segitiga &lt; 200 km di Bumi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila segitiga geodesi memiliki sudut A = 60°00'03'', B = 60°00'03'', C = 60°00'03'', maka E = 9'' sehingga sudut datar ekuivalennya adalah masing-masing 60°00'00''.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan Taylor hanya valid saat panjang sisi fisik jauh lebih kecil dari R. Khusus 12C (Teorema Legendre (pratinjau koreksi kelengkungan)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 12B (Konvergensi jumlah sudut ke 180° dan E → 0) serta menopang 12D (Kapan geometri datar mulai gagal secara signifikan?) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai teorema legendre (pratinjau koreksi kelengkungan) di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>D. Kapan geometri datar mulai gagal secara signifikan?</h3></summary>

  <p><strong>Catatan:</strong> Menghitung ambang ukuran segitiga (s ≈ 100 km, 500 km, 2.000 km) ketika koreksi sferis melampaui toleransi 1% atau 1 menit busur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan kapan geometri datar mulai gagal secara signifikan? menggunakan data Galat relatif ≈ (s/R)² / 6.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung ambang ukuran segitiga (s ≈ 100 km, 500 km, 2.000 km) ketika koreksi sferis melampaui toleransi 1% atau 1 menit busur; Inti teknis D12: Masukkan panjang sisi s ke (s/R)²/6 untuk memeriksa galat relatif; Verifikasi numerik: Pada s = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif ≈ (s/R)² / 6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan panjang sisi s ke (s/R)²/6 untuk memeriksa galat relatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada s = 1.000 km (s/R ≈ 0,157), galat relatif rumus datar ≈ 0,41%. Pada s = 5.000 km (antar-benua), s/R ≈ 0,785 sehingga geometri datar gagal total (~10% galat)!</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan Taylor hanya valid saat panjang sisi fisik jauh lebih kecil dari R. Khusus 12D (Kapan geometri datar mulai gagal secara signifikan?): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 12C (Teorema Legendre (pratinjau koreksi kelengkungan)) serta menopang 12E (Contoh perhitungan koreksi kelengkungan geodesi) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh kapan geometri datar mulai gagal secara signifikan? tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan koreksi kelengkungan geodesi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan perkiraan E ≈ Luas / R² untuk memverifikasi sudut segitiga survei berskala provinsi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi contoh perhitungan koreksi kelengkungan geodesi menggunakan data E(detik busur) ≈ 206265 × Luas / R².</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan perkiraan E ≈ Luas / R² untuk memverifikasi sudut segitiga survei berskala provinsi; Inti teknis E12: Kalikan radian dengan 206.265 untuk memperoleh detik busur; Verifikasi numerik: Segitiga survei dengan luas 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E(detik busur) ≈ 206265 × Luas / R².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan radian dengan 206.265 untuk memperoleh detik busur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga survei dengan luas 1.000 km² memiliki lebihan sferis E ≈ 206.265 × 1.000 / 4,059 × 10⁷ ≈ 5,08''.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan Taylor hanya valid saat panjang sisi fisik jauh lebih kecil dari R. Khusus 12E (Contoh perhitungan koreksi kelengkungan geodesi): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 setelah 12D dan menjembatani Bab 13 (Kekongruenan Segitiga Sferis) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan contoh perhitungan koreksi kelengkungan geodesi, atau mengabaikan syarat E(detik busur) ≈ 206265 × Luas / R²..</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kekongruenan Segitiga Sferis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kriteria kekongruenan segitiga sferis (SSS, SAS, ASA, dan fakta mengejutkan AAA!) yang tidak ada padanannya di bidang datar.</p>

  <details>
  <summary><h3>A. Kriteria SSS, SAS, dan ASA pada bola</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa ketiga kriteria kekongruenan klasik Euclid tetap berlaku pada bola dengan jari-jari sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan kriteria sss, sas, dan asa pada bola menggunakan data Dua segitiga sferis kongruen (atau simetris cermin) bila memiliki SSS,.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa ketiga kriteria kekongruenan klasik Euclid tetap berlaku pada bola dengan jari-jari sama; Inti teknis A13: Periksa orientasi titik sudut apakah kongruen langsung atau kongruen refleksi (enantiomorf); Verifikasi numerik: Di permukaan bola, dua segitiga yang merupakan bayangan cermin satu sama lain (sepert.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua segitiga sferis kongruen (atau simetris cermin) bila memiliki SSS, SAS, atau ASA yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa orientasi titik sudut apakah kongruen langsung atau kongruen refleksi (enantiomorf).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di permukaan bola, dua segitiga yang merupakan bayangan cermin satu sama lain (seperti di belahan utara dan selatan) sama luas tetapi tidak dapat digeser langsung tanpa keluar dari bola.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menelaah kekongruenan pada satu bola berjari-jari tetap R. Khusus 13A (Kriteria SSS, SAS, dan ASA pada bola): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 12 (Batas Geometris Datar (R → ∞) dan Aproksimasi Lokal) dan menyiapkan Subbab 13B (Fakta unik: AAA menjamin kekongruenan (tidak ada kesebangunan!)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh kriteria sss, sas, dan asa pada bola tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>B. Fakta unik: AAA menjamin kekongruenan (tidak ada kesebangunan!)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan melalui segitiga kutub bahwa dua segitiga sferis dengan ketiga sudut sama (AAA) pasti memiliki ketiga sisi sama!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung fakta unik: aaa menjamin kekongruenan (tidak ada kesebangunan!) menggunakan data A_1 = A_2, B_1 = B_2, C_1 = C_2 ⇒ a'_1 = a'_2, b'_1 = b'_2, c'_1 = c'_.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan melalui segitiga kutub bahwa dua segitiga sferis dengan ketiga sudut sama (AAA) pasti memiliki ketiga sisi sama!; Inti teknis B13: Di bola berjari-jari tetap R, tidak ada segitiga yang 'sebangun tapi beda ukuran' — ukuran menentukan sudut dan sebaliknya; Verifikasi numerik: Satu-satunya segitiga sama sisi sferis yang memiliki ketiga sudut 90° adalah segitiga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A_1 = A_2, B_1 = B_2, C_1 = C_2 ⇒ a'_1 = a'_2, b'_1 = b'_2, c'_1 = c'_2 ⇒ (oleh SSS kutub) A'_1 = A'_2 ⇒ a_1 = a_2!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di bola berjari-jari tetap R, tidak ada segitiga yang 'sebangun tapi beda ukuran' — ukuran menentukan sudut dan sebaliknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu-satunya segitiga sama sisi sferis yang memiliki ketiga sudut 90° adalah segitiga bersisi 90° (tak mungkin bersisi 45° atau 120°!).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menelaah kekongruenan pada satu bola berjari-jari tetap R. Khusus 13B (Fakta unik): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 13A (Kriteria SSS, SAS, dan ASA pada bola) serta menopang 13C (Mengapa kesebangunan gagal pada bola?) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan fakta unik, atau mengabaikan syarat A_1 = A_2, B_1 = B_2, C_1 = C_2 ⇒ a'_1 = a'_2.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa kesebangunan gagal pada bola?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara intuitif hubungan skala luas = R²E: memperbesar segitiga otomatis memperbesar lebihan sudut E.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan mengapa kesebangunan gagal pada bola? menggunakan data Luas sebanding dengan E = A + B + C − π.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara intuitif hubungan skala luas = R²E: memperbesar segitiga otomatis memperbesar lebihan sudut E; Inti teknis C13: Bandingkan dua segitiga datar sama sisi (sama-sama 60°, beda luas) dengan dua segitiga sferis sama sisi; Verifikasi numerik: Jika dua segitiga sferis memiliki sudut identik, lebihan sudut E-nya sama sehingga lu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas sebanding dengan E = A + B + C − π.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua segitiga datar sama sisi (sama-sama 60°, beda luas) dengan dua segitiga sferis sama sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua segitiga sferis memiliki sudut identik, lebihan sudut E-nya sama sehingga luasnya R²E wajib persis sama!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menelaah kekongruenan pada satu bola berjari-jari tetap R. Khusus 13C (Mengapa kesebangunan gagal pada bola?): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 13B (Fakta unik: AAA menjamin kekongruenan (tidak ada kesebangunan!)) serta menopang 13D (Kongruen langsung vs simetris (pencerminan)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Bandingkan dua segitiga datar sama sisi (sama-sama'.</p>

  </details>

  <details>
  <summary><h3>D. Kongruen langsung vs simetris (pencerminan)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan segitiga kongruen orientasi positif dari pasangan refleksinya (seperti tangan kiri dan tangan kanan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi kongruen langsung vs simetris (pencerminan) menggunakan data Pencerminan terhadap bidang lingkaran besar mempertahankan semua panja.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan segitiga kongruen orientasi positif dari pasangan refleksinya (seperti tangan kiri dan tangan kanan); Inti teknis D13: Uji tanda determinan triple product (A × B) · C; Verifikasi numerik: Segitiga ABC dan segitiga antipodalnya A'B'C' selalu kongruen simetris (enantiomorf),.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencerminan terhadap bidang lingkaran besar mempertahankan semua panjang sisi dan sudut tetapi membalik orientasi siklis A−B−C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda determinan triple product (A × B) · C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga ABC dan segitiga antipodalnya A'B'C' selalu kongruen simetris (enantiomorf), memiliki luas sama, namun det = −det.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menelaah kekongruenan pada satu bola berjari-jari tetap R. Khusus 13D (Kongruen langsung vs simetris (pencerminan)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 13C (Mengapa kesebangunan gagal pada bola?) serta menopang 13E (Latihan penentuan jenis kekongruenan) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada kongruen langsung vs simetris (pencerminan) seperti yang terlihat dalam contoh Segitiga ABC dan segitiga antipodalnya A'B'C'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan penentuan jenis kekongruenan</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi pasangan segitiga pada bola yang kongruen langsung, kongruen simetris, atau tidak kongruen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan latihan penentuan jenis kekongruenan menggunakan data Gunakan tanda triple product dan daftar 3 sisi/sudut.</p>

  <h4>Poin bahasan</h4>
  <p>Mengidentifikasi pasangan segitiga pada bola yang kongruen langsung, kongruen simetris, atau tidak kongruen; Inti teknis E13: Bila dua sisi sama (a = b), segitiga dapat diimpitkan dengan bayangan cerminnya sendiri; Verifikasi numerik: Segitiga tri-kuadranal sama dengan bayangan cerminnya sendiri; segitiga dengan sisi (.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan tanda triple product dan daftar 3 sisi/sudut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila dua sisi sama (a = b), segitiga dapat diimpitkan dengan bayangan cerminnya sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga tri-kuadranal sama dengan bayangan cerminnya sendiri; segitiga dengan sisi (50°, 60°, 70°) tidak dapat digeser menutupi cerminnya di permukaan bola.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menelaah kekongruenan pada satu bola berjari-jari tetap R. Khusus 13E (Latihan penentuan jenis kekongruenan): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 setelah 13D dan menjembatani Bab 14 (Koordinat Geografis dan Istilah Dasar Bola Bumi) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai latihan penentuan jenis kekongruenan di luar domain Eulerian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Koordinat Geografis dan Istilah Dasar Bola Bumi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelaraskan bahasa geometri sferis abstrak dengan istilah standar bola Bumi: khatulistiwa, meridian, paralel, lintang, dan bujur.</p>

  <details>
  <summary><h3>A. Khatulistiwa, kutub, dan meridian sebagai lingkaran besar</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan unsur bola Bumi dengan objek Bab 2: khatulistiwa dan semua meridian adalah lingkaran besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung khatulistiwa, kutub, dan meridian sebagai lingkaran besar menggunakan data Lintang φ ∈ [−90°, 90°].</p>

  <h4>Poin bahasan</h4>
  <p>Menghubungkan unsur bola Bumi dengan objek Bab 2: khatulistiwa dan semua meridian adalah lingkaran besar; Inti teknis A14: Pastikan konvensi tanda konsisten: U (+), S (−), T (+), B (−); Verifikasi numerik: Titik di Banda Aceh (~5,55°U, 95,32°T) memiliki kolatitude 90° − 5,55° = 84,45° dari .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lintang φ ∈ [−90°, 90°]; bujur λ ∈ (−180°, 180°]; kolatitude c = 90° − φ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan konvensi tanda konsisten: U (+), S (−), T (+), B (−).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik di Banda Aceh (~5,55°U, 95,32°T) memiliki kolatitude 90° − 5,55° = 84,45° dari kutub utara.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah geografis dipakai sebagai konteks; perhitungan jalur kapal milik Buku 23. Khusus 14A (Khatulistiwa, kutub, dan meridian sebagai lingkaran besar): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 13 (Kekongruenan Segitiga Sferis) dan menyiapkan Subbab 14B (Paralel lintang sebagai lingkaran kecil) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada khatulistiwa, kutub, dan meridian sebagai lingkaran besar seperti yang terlihat dalam contoh Titik di Banda Aceh (~5,55°U, 95,32°T) memili.</p>

  </details>

  <details>
  <summary><h3>B. Paralel lintang sebagai lingkaran kecil</h3></summary>

  <p><strong>Catatan:</strong> Menghitung keliling dan jarak 1° bujur pada lintang φ tertentu: Δs = 60 cos φ mil laut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan paralel lintang sebagai lingkaran kecil menggunakan data 1° selisih bujur pada lintang φ ≈ 111,19 cos φ km (atau 60 cos φ mil l.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung keliling dan jarak 1° bujur pada lintang φ tertentu: Δs = 60 cos φ mil laut; Inti teknis B14: Masukkan nilai φ ke cos φ; Verifikasi numerik: Pada khatulistiwa (φ = 0°), 1° bujur ≈ 111,19 km; pada lintang 60°U (cos 60° = 0,5), .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1° selisih bujur pada lintang φ ≈ 111,19 cos φ km (atau 60 cos φ mil laut).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan nilai φ ke cos φ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada khatulistiwa (φ = 0°), 1° bujur ≈ 111,19 km; pada lintang 60°U (cos 60° = 0,5), 1° bujur hanya ≈ 55,60 km!</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah geografis dipakai sebagai konteks; perhitungan jalur kapal milik Buku 23. Khusus 14B (Paralel lintang sebagai lingkaran kecil): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 14A (Khatulistiwa, kutub, dan meridian sebagai lingkaran besar) serta menopang 14C (Membentuk segitiga kutub P-A-B dari dua kota) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai paralel lintang sebagai lingkaran kecil di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>C. Membentuk segitiga kutub P-A-B dari dua kota</h3></summary>

  <p><strong>Catatan:</strong> Menggambarkan segitiga sferis dengan verteks kutub utara P dan dua titik geografis A(φ_A, λ_A) dan B(φ_B, λ_B).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi membentuk segitiga kutub p-a-b dari dua kota menggunakan data Sisi PA = 90° − φ_A, sisi PB = 90° − φ_B, dan sudut di kutub ∠APB = |λ.</p>

  <h4>Poin bahasan</h4>
  <p>Menggambarkan segitiga sferis dengan verteks kutub utara P dan dua titik geografis A(φ_A, λ_A) dan B(φ_B, λ_B); Inti teknis C14: Perhatikan bahwa ini adalah konfigurasi SAS (sisi-sudut-sisi) yang siap diselesaikan di Buku 22–23!; Verifikasi numerik: Untuk A di khatulistiwa (0°, 0°) dan B di (0°, 90°T), segitiga PAB adalah tri-kuadran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisi PA = 90° − φ_A, sisi PB = 90° − φ_B, dan sudut di kutub ∠APB = |λ_A − λ_B|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa ini adalah konfigurasi SAS (sisi-sudut-sisi) yang siap diselesaikan di Buku 22–23!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A di khatulistiwa (0°, 0°) dan B di (0°, 90°T), segitiga PAB adalah tri-kuadranal dengan PA = 90°, PB = 90°, dan ∠APB = 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah geografis dipakai sebagai konteks; perhitungan jalur kapal milik Buku 23. Khusus 14C (Membentuk segitiga kutub P-A-B dari dua kota): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 14B (Paralel lintang sebagai lingkaran kecil) serta menopang 14D (Selisih lintang dan bujur sebagai sudut pusat) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh membentuk segitiga kutub p-a-b dari dua kota tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>D. Selisih lintang dan bujur sebagai sudut pusat</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jarak sederhana sepanjang meridian yang sama atau sepanjang khatulistiwa tanpa memerlukan hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan selisih lintang dan bujur sebagai sudut pusat menggunakan data Jika λ_A = λ_B: d = R |φ_A − φ_B|. Jika φ_A = φ_B = 0°: d = R |λ_A − λ.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung jarak sederhana sepanjang meridian yang sama atau sepanjang khatulistiwa tanpa memerlukan hukum kosinus; Inti teknis D14: Ambil selisih sudut dalam derajat (≤ 180°) lalu ubah ke km atau mil laut; Verifikasi numerik: Kota A (10°U, 100°T) dan B (20°S, 100°T) berada di meridian sama, sehingga jarak sfer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika λ_A = λ_B: d = R |φ_A − φ_B|. Jika φ_A = φ_B = 0°: d = R |λ_A − λ_B|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil selisih sudut dalam derajat (≤ 180°) lalu ubah ke km atau mil laut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kota A (10°U, 100°T) dan B (20°S, 100°T) berada di meridian sama, sehingga jarak sferisnya tepat 30° = 1.800 mil laut ≈ 3.335,8 km.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah geografis dipakai sebagai konteks; perhitungan jalur kapal milik Buku 23. Khusus 14D (Selisih lintang dan bujur sebagai sudut pusat): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 14C (Membentuk segitiga kutub P-A-B dari dua kota) serta menopang 14E (Latihan singkat model bola vs ellipsoid Bumi (batas asumsi)) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan selisih lintang dan bujur sebagai sudut pusat, atau mengabaikan syarat Jika λ_A = λ_B: d = R |φ_A − φ_B|. Jika φ_A =.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat model bola vs ellipsoid Bumi (batas asumsi)</h3></summary>

  <p><strong>Catatan:</strong> Mencatat batas model bola sempurna (R = 6.371 km) terhadap bentuk Bumi sebenarnya (ellipsoid WGS84 dengan kepepatan f ≈ 1/298,257).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji latihan singkat model bola vs ellipsoid bumi (batas asumsi) menggunakan data Jari-jari ekuator a ≈ 6.378,1 km, kutub b ≈ 6.356,8 km.</p>

  <h4>Poin bahasan</h4>
  <p>Mencatat batas model bola sempurna (R = 6.371 km) terhadap bentuk Bumi sebenarnya (ellipsoid WGS84 dengan kepepatan f ≈ 1/298,257); Inti teknis E14: Untuk pemodelan dasar dan trigonometri sferis, gunakan bola sempurna R = 6.371 km; Verifikasi numerik: Kesalahan model bola dibanding ellipsoid untuk jarak besar umumnya kurang dari 0,5% —.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari ekuator a ≈ 6.378,1 km, kutub b ≈ 6.356,8 km; selisih relatif ≈ 0,33%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pemodelan dasar dan trigonometri sferis, gunakan bola sempurna R = 6.371 km.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan model bola dibanding ellipsoid untuk jarak besar umumnya kurang dari 0,5% — cukup akurat untuk pemahaman awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah geografis dipakai sebagai konteks; perhitungan jalur kapal milik Buku 23. Khusus 14E (Latihan singkat model bola vs ellipsoid Bumi (batas asumsi)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 setelah 14D dan menjembatani Bab 15 (Lingkaran Dalam dan Lingkaran Luar Segitiga Sferis) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Untuk pemodelan dasar dan trigonometri sferis, gun'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Lingkaran Dalam dan Lingkaran Luar Segitiga Sferis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan konstruksi lingkaran kecil dalam (incircle) dan luar (circumcircle) segitiga sferis beserta jari-jari sudutnya r dan R_s.</p>

  <details>
  <summary><h3>A. Lingkaran dalam (incircle) dan jari-jari sudut r</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan perpotongan ketiga garis bagi sudut segitiga sferis yang berjarak sferis sama r dari ketiga sisinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan lingkaran dalam (incircle) dan jari-jari sudut r menggunakan data Pusat lingkaran dalam I berada di dalam segitiga dengan 0 &lt; r &lt; π/2.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan perpotongan ketiga garis bagi sudut segitiga sferis yang berjarak sferis sama r dari ketiga sisinya; Inti teknis A15: Tarik busur tegak lurus dari I ke sisi a, b, c; Verifikasi numerik: Untuk segitiga tri-kuadranal (90°, 90°, 90°), pusat I berada di (1/√3, 1/√3, 1/√3) se.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pusat lingkaran dalam I berada di dalam segitiga dengan 0 &lt; r &lt; π/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik busur tegak lurus dari I ke sisi a, b, c; ketiganya memiliki panjang sudut r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga tri-kuadranal (90°, 90°, 90°), pusat I berada di (1/√3, 1/√3, 1/√3) sehingga cos r = √(2/3) dan r ≈ 35,26°.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas r dan R_s secara geometris tanpa memperluas ke lingkaran Malfatti sferis. Khusus 15A (Lingkaran dalam (incircle) dan jari-jari sudut r): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 14 (Koordinat Geografis dan Istilah Dasar Bola Bumi) dan menyiapkan Subbab 15B (Lingkaran luar (circumcircle) dan jari-jari sudut R_s) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan lingkaran dalam (incircle) dan jari-jari sudut r, atau mengabaikan syarat Pusat lingkaran dalam I berada di dalam segit.</p>

  </details>

  <details>
  <summary><h3>B. Lingkaran luar (circumcircle) dan jari-jari sudut R_s</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan lingkaran kecil tunggal yang melalui ketiga verteks A, B, C dengan pusat O_s berjarak sferis sama R_s.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi lingkaran luar (circumcircle) dan jari-jari sudut r_s menggunakan data Setiap tiga titik tak segaris-besar di S² menentukan satu bidang datar.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan lingkaran kecil tunggal yang melalui ketiga verteks A, B, C dengan pusat O_s berjarak sferis sama R_s; Inti teknis B15: Normalisasi hasil kali silang (B − A) × (C − A) untuk memperoleh sumbu pusat lingkaran luar; Verifikasi numerik: Untuk segitiga tri-kuadranal A(1,0,0), B(0,1,0), C(0,0,1), pusat lingkaran luar adala.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tiga titik tak segaris-besar di S² menentukan satu bidang datar yang memotong bola pada satu lingkaran kecil unik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi hasil kali silang (B − A) × (C − A) untuk memperoleh sumbu pusat lingkaran luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga tri-kuadranal A(1,0,0), B(0,1,0), C(0,0,1), pusat lingkaran luar adalah (1/√3, 1/√3, 1/√3) sehingga cos R_s = 1/√3 dan R_s ≈ 54,74° (perhatikan r + R_s = 90°!).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas r dan R_s secara geometris tanpa memperluas ke lingkaran Malfatti sferis. Khusus 15B (Lingkaran luar (circumcircle) dan jari-jari sudut R_s): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 15A (Lingkaran dalam (incircle) dan jari-jari sudut r) serta menopang 15C (Dualitas r + R'_s = 90° via segitiga kutub) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Normalisasi hasil kali silang (B − A) × (C − A) un'.</p>

  </details>

  <details>
  <summary><h3>C. Dualitas r + R'_s = 90° via segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa lingkaran dalam segitiga ABC menjadi kutub bagi lingkaran luar segitiga kutub A'B'C'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan dualitas r + r'_s = 90° via segitiga kutub menggunakan data r + R'_s = π/2 dan R_s + r' = π/2.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa lingkaran dalam segitiga ABC menjadi kutub bagi lingkaran luar segitiga kutub A'B'C'; Inti teknis C15: Karena segitiga tri-kuadranal swadual, langsung diperoleh r + R_s = 90°!; Verifikasi numerik: Uji numerik dari Bab 15A–B: 35,26° + 54,74° = 90,00° — cocok sempurna!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>r + R'_s = π/2 dan R_s + r' = π/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena segitiga tri-kuadranal swadual, langsung diperoleh r + R_s = 90°!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji numerik dari Bab 15A–B: 35,26° + 54,74° = 90,00° — cocok sempurna!</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas r dan R_s secara geometris tanpa memperluas ke lingkaran Malfatti sferis. Khusus 15C (Dualitas r + R'_s = 90° via segitiga kutub): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 15B (Lingkaran luar (circumcircle) dan jari-jari sudut R_s) serta menopang 15D (Titik tinggi dan lingkaran singgung luar (pratinjau)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada dualitas r + r'_s = 90° via segitiga kutub seperti yang terlihat dalam contoh Uji numerik dari Bab 15A–B: 35,26° + 54,74° =.</p>

  </details>

  <details>
  <summary><h3>D. Titik tinggi dan lingkaran singgung luar (pratinjau)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara singkat keberadaan 3 lingkaran singgung luar (escribed circles) di dalam tiga segitiga kolunar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji titik tinggi dan lingkaran singgung luar (pratinjau) menggunakan data Setiap segitiga kolunar memiliki satu lingkaran dalam yang menyinggung.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara singkat keberadaan 3 lingkaran singgung luar (escribed circles) di dalam tiga segitiga kolunar; Inti teknis D15: Gunakan konstruksi garis bagi sudut luar; Verifikasi numerik: Empat lingkaran (1 dalam + 3 luar) menjadi dasar berbagai identitas sudut lanjut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap segitiga kolunar memiliki satu lingkaran dalam yang menyinggung satu sisi dan perpanjangan dua sisi lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan konstruksi garis bagi sudut luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat lingkaran (1 dalam + 3 luar) menjadi dasar berbagai identitas sudut lanjut.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas r dan R_s secara geometris tanpa memperluas ke lingkaran Malfatti sferis. Khusus 15D (Titik tinggi dan lingkaran singgung luar (pratinjau)): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 15C (Dualitas r + R'_s = 90° via segitiga kutub) serta menopang 15E (Latihan mencari pusat lingkaran luar dari 3 titik di bola) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai titik tinggi dan lingkaran singgung luar (pratinjau) di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>E. Latihan mencari pusat lingkaran luar dari 3 titik di bola</h3></summary>

  <p><strong>Catatan:</strong> Menghitung vektor normal bidang yang melewati tiga titik A, B, C di R³ untuk memperoleh jari-jari sudut R_s.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan latihan mencari pusat lingkaran luar dari 3 titik di bola menggunakan data n = (B − A) × (C − A).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung vektor normal bidang yang melewati tiga titik A, B, C di R³ untuk memperoleh jari-jari sudut R_s; Inti teknis E15: Pastikan memilih arah ±n yang memberi O_s · A &gt; 0; Verifikasi numerik: Untuk A(1,0,0), B(0,1,0), C(0,0,1): B − A = (−1,1,0), C − A = (−1,0,1), sehingga n = .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n = (B − A) × (C − A); O_s = n/||n||; R_s = arccos(O_s · A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan memilih arah ±n yang memberi O_s · A &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A(1,0,0), B(0,1,0), C(0,0,1): B − A = (−1,1,0), C − A = (−1,0,1), sehingga n = (1,1,1) dan cos R_s = 1/√3 ⇒ R_s ≈ 54,74°.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas r dan R_s secara geometris tanpa memperluas ke lingkaran Malfatti sferis. Khusus 15E (Latihan mencari pusat lingkaran luar dari 3 titik di bola): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 setelah 15D dan menjembatani Bab 16 (Proyeksi Datar dan Visualisasi Bola (Ringkas)) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh latihan mencari pusat lingkaran luar dari 3 titik di bola tanpa memeriksa orientasi atau skala R.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Proyeksi Datar dan Visualisasi Bola (Ringkas)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan secara ringkas bagaimana lingkaran besar digambarkan pada peta datar melalui proyeksi gnomonik dan stereografis.</p>

  <details>
  <summary><h3>A. Proyeksi gnomonik: lingkaran besar menjadi garis lurus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan proyeksi dari pusat bola O ke bidang singgung sehingga setiap lingkaran besar terpetakan menjadi garis lurus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi proyeksi gnomonik: lingkaran besar menjadi garis lurus menggunakan data Titik (x, y, z) dengan z &gt; 0 diproyeksikan ke (x/z, y/z) pada bidang z.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan proyeksi dari pusat bola O ke bidang singgung sehingga setiap lingkaran besar terpetakan menjadi garis lurus; Inti teknis A16: Keunggulan utama: rute terpendek tampak sebagai garis lurus, tetapi sudut dan luas mengalami distorsi besar; Verifikasi numerik: Titik (0, 0, 1) jatuh ke (0, 0), sedangkan titik pada lintang 45°U (z = 1/√2) jatuh k.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik (x, y, z) dengan z &gt; 0 diproyeksikan ke (x/z, y/z) pada bidang z = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keunggulan utama: rute terpendek tampak sebagai garis lurus, tetapi sudut dan luas mengalami distorsi besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik (0, 0, 1) jatuh ke (0, 0), sedangkan titik pada lintang 45°U (z = 1/√2) jatuh ke jarak 1 dari pusat peta.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan visual proyeksi datar; rumus kartografi penuh bukan bagian buku ini. Khusus 16A (Proyeksi gnomonik): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 15 (Lingkaran Dalam dan Lingkaran Luar Segitiga Sferis) dan menyiapkan Subbab 16B (Proyeksi stereografis: pelestarian sudut (konformal)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai proyeksi gnomonik di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>B. Proyeksi stereografis: pelestarian sudut (konformal)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan proyeksi dari kutub selatan (0, 0, −1) ke bidang ekuator z = 0 yang melestarikan sudut dan memetakan lingkaran ke lingkaran/garis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan proyeksi stereografis: pelestarian sudut (konformal) menggunakan data X = x/(1 + z), Y = y/(1 + z).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan proyeksi dari kutub selatan (0, 0, −1) ke bidang ekuator z = 0 yang melestarikan sudut dan memetakan lingkaran ke lingkaran/garis; Inti teknis B16: Cek sifat konformal: dua lingkaran besar berpotongan sudut α tetap berpotongan sudut α di peta stereografis; Verifikasi numerik: Khatulistiwa (z = 0) dipetakan tetap menjadi lingkaran satuan X² + Y² = 1; kutub utar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X = x/(1 + z), Y = y/(1 + z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek sifat konformal: dua lingkaran besar berpotongan sudut α tetap berpotongan sudut α di peta stereografis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Khatulistiwa (z = 0) dipetakan tetap menjadi lingkaran satuan X² + Y² = 1; kutub utara (0, 0, 1) jatuh tepat ke (0, 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan visual proyeksi datar; rumus kartografi penuh bukan bagian buku ini. Khusus 16B (Proyeksi stereografis): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 16A (Proyeksi gnomonik: lingkaran besar menjadi garis lurus) serta menopang 16C (Mengapa semua peta datar mendistorsi bola?) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh proyeksi stereografis tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa semua peta datar mendistorsi bola?</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan secara intuitif bahwa karena kelengkungan bola positif (E &gt; 0), tidak ada peta datar yang sekaligus menjaga jarak, sudut, dan luas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji mengapa semua peta datar mendistorsi bola? menggunakan data Distorsi peta tak terhindarkan (akibat Teorema Egregium Gauss).</p>

  <h4>Poin bahasan</h4>
  <p>Menyatakan secara intuitif bahwa karena kelengkungan bola positif (E &gt; 0), tidak ada peta datar yang sekaligus menjaga jarak, sudut, dan luas; Inti teknis C16: Pilih proyeksi sesuai keperluan: gnomonik untuk rute, stereografis untuk sudut, Mercator untuk arah kompas tetap; Verifikasi numerik: Pada peta Mercator, Greenland tampak sebesar Afrika padahal luas aslinya hanya sekita.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Distorsi peta tak terhindarkan (akibat Teorema Egregium Gauss).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih proyeksi sesuai keperluan: gnomonik untuk rute, stereografis untuk sudut, Mercator untuk arah kompas tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada peta Mercator, Greenland tampak sebesar Afrika padahal luas aslinya hanya sekitar 1/14 luas Afrika!</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan visual proyeksi datar; rumus kartografi penuh bukan bagian buku ini. Khusus 16C (Mengapa semua peta datar mendistorsi bola?): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 16B (Proyeksi stereografis: pelestarian sudut (konformal)) serta menopang 16D (Kurva rhumb line (loksodrom) vs lingkaran besar) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan mengapa semua peta datar mendistorsi bola?, atau mengabaikan syarat Distorsi peta tak terhindarkan (akibat Teorem.</p>

  </details>

  <details>
  <summary><h3>D. Kurva rhumb line (loksodrom) vs lingkaran besar</h3></summary>

  <p><strong>Catatan:</strong> Membedakan secara singkat lintasan berarah kompas konstan (loksodrom) dari busur terpendek lingkaran besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan kurva rhumb line (loksodrom) vs lingkaran besar menggunakan data Loksodrom tampak lurus di peta Mercator tetapi lebih panjang dari busu.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan secara singkat lintasan berarah kompas konstan (loksodrom) dari busur terpendek lingkaran besar; Inti teknis D16: Bandingkan rute Jakarta–London atau Tokyo–Seattle di kedua peta; Verifikasi numerik: Pada peta datar, rute terpendek melengkung ke arah kutub.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Loksodrom tampak lurus di peta Mercator tetapi lebih panjang dari busur lingkaran besar (kecuali sepanjang khatulistiwa atau meridian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rute Jakarta–London atau Tokyo–Seattle di kedua peta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada peta datar, rute terpendek melengkung ke arah kutub.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan visual proyeksi datar; rumus kartografi penuh bukan bagian buku ini. Khusus 16D (Kurva rhumb line (loksodrom) vs lingkaran besar): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 16C (Mengapa semua peta datar mendistorsi bola?) serta menopang 16E (Latihan konversi proyeksi stereografis 3 titik) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Bandingkan rute Jakarta–London atau Tokyo–Seattle '.</p>

  </details>

  <details>
  <summary><h3>E. Latihan konversi proyeksi stereografis 3 titik</h3></summary>

  <p><strong>Catatan:</strong> Menghitung bayangan stereografis dari titik-titik sudut segitiga tri-kuadranal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung latihan konversi proyeksi stereografis 3 titik menggunakan data Masukkan (x, y, z) ke (x/(1+z), y/(1+z)).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung bayangan stereografis dari titik-titik sudut segitiga tri-kuadranal; Inti teknis E16: Verifikasi sudut potong ketiganya tetap 90° di peta datar!; Verifikasi numerik: Bayangan A(1,0,0) → (1,0); B(0,1,0) → (0,1); C(0,0,1) → (0,0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Masukkan (x, y, z) ke (x/(1+z), y/(1+z)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi sudut potong ketiganya tetap 90° di peta datar!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bayangan A(1,0,0) → (1,0); B(0,1,0) → (0,1); C(0,0,1) → (0,0). Ketiga segmen/busur di peta bertemu dengan sudut tepat 90°!</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan visual proyeksi datar; rumus kartografi penuh bukan bagian buku ini. Khusus 16E (Latihan konversi proyeksi stereografis 3 titik): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 setelah 16D dan menjembatani Bab 17 (Kesalahan Umum dalam Geometri Sferis) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada latihan konversi proyeksi stereografis 3 titik seperti yang terlihat dalam contoh Bayangan A(1,0,0) → (1,0); B(0,1,0) → (0,1); .</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Geometri Sferis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan paling kerap terjadi akibat membawa kebiasaan geometri bidang datar secara mentah ke permukaan bola.</p>

  <details>
  <summary><h3>A. Memakai A + B + C = 180° pada bola</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan bahwa pada bola jumlah sudut selalu STRICT &gt; 180° dan &lt; 540°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan memakai a + b + c = 180° pada bola menggunakan data 180° &lt; A + B + C &lt; 540°.</p>

  <h4>Poin bahasan</h4>
  <p>Meluruskan bahwa pada bola jumlah sudut selalu STRICT &gt; 180° dan &lt; 540°; Inti teknis A17: Selalu cek lebihan sferis E = A + B + C − 180° &gt; 0; Verifikasi numerik: Mencoba mencari C = 180° − A − B saat A = 100° dan B = 90° menghasilkan sudut negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>180° &lt; A + B + C &lt; 540°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek lebihan sferis E = A + B + C − 180° &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencoba mencari C = 180° − A − B saat A = 100° dan B = 90° menghasilkan sudut negatif yang mustahil!</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan khusus konsep Buku 20 sebelum memasuki Buku 21 dan 22. Khusus 17A (Memakai A + B + C = 180° pada bola): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 16 (Proyeksi Datar dan Visualisasi Bola (Ringkas)) dan menyiapkan Subbab 17B (Mengira jarak paralel lintang adalah jarak terpendek) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Selalu cek lebihan sferis E = A + B + C − 180° &gt; 0'.</p>

  </details>

  <details>
  <summary><h3>B. Mengira jarak paralel lintang adalah jarak terpendek</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa di luar khatulistiwa, busur paralel adalah lingkaran kecil yang selalu lebih panjang daripada lingkaran besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji mengira jarak paralel lintang adalah jarak terpendek menggunakan data d_S ≤ R cos φ · Δλ dengan kesamaan hanya di φ = 0° atau Δλ = 0°.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa di luar khatulistiwa, busur paralel adalah lingkaran kecil yang selalu lebih panjang daripada lingkaran besar; Inti teknis B17: Gunakan selalu sudut pusat d_S = R arccos(P · Q / R²); Verifikasi numerik: Di lintang 60°U, rute paralel bujur 180° lebih panjang sekitar 50% dibanding rute mel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_S ≤ R cos φ · Δλ dengan kesamaan hanya di φ = 0° atau Δλ = 0°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selalu sudut pusat d_S = R arccos(P · Q / R²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di lintang 60°U, rute paralel bujur 180° lebih panjang sekitar 50% dibanding rute melintasi kutub utara.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan khusus konsep Buku 20 sebelum memasuki Buku 21 dan 22. Khusus 17B (Mengira jarak paralel lintang adalah jarak terpendek): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 17A (Memakai A + B + C = 180° pada bola) serta menopang 17C (Lupa mengubah E ke radian saat menghitung luas) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada mengira jarak paralel lintang adalah jarak terpendek seperti yang terlihat dalam contoh Di lintang 60°U, rute paralel bujur 180° lebi.</p>

  </details>

  <details>
  <summary><h3>C. Lupa mengubah E ke radian saat menghitung luas</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan galat faktor 180/π ≈ 57,3 kali bila memakai E dalam derajat langsung di rumus R²E.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan lupa mengubah e ke radian saat menghitung luas menggunakan data Luas = R² · E_rad = R² · E_deg · (π/180).</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan galat faktor 180/π ≈ 57,3 kali bila memakai E dalam derajat langsung di rumus R²E; Inti teknis C17: Pastikan selalu menuliskan satuan radian sebelum mengalikan dengan R²; Verifikasi numerik: Pada R = 1 dan E = 90° (tri-kuadranal), memakai derajat menghasilkan 90 (salah besar,.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas = R² · E_rad = R² · E_deg · (π/180).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan selalu menuliskan satuan radian sebelum mengalikan dengan R².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R = 1 dan E = 90° (tri-kuadranal), memakai derajat menghasilkan 90 (salah besar, luas seluruh bola saja 4π ≈ 12,57!), bukan π/2 ≈ 1,571.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan khusus konsep Buku 20 sebelum memasuki Buku 21 dan 22. Khusus 17C (Lupa mengubah E ke radian saat menghitung luas): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 17B (Mengira jarak paralel lintang adalah jarak terpendek) serta menopang 17D (Menukar sisi a (sudut) dengan panjang busur fisik s_a) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai lupa mengubah e ke radian saat menghitung luas di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>D. Menukar sisi a (sudut) dengan panjang busur fisik s_a</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa dalam semua rumus trigonometri sferis (terutama Buku 21–22), a, b, c selalu berupa sudut pusat (radian/derajat), bukan kilometer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung menukar sisi a (sudut) dengan panjang busur fisik s_a menggunakan data a = s_a / R (dalam radian).</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan bahwa dalam semua rumus trigonometri sferis (terutama Buku 21–22), a, b, c selalu berupa sudut pusat (radian/derajat), bukan kilometer; Inti teknis D17: Bagi panjang fisik s_a dengan R sebelum memasukkannya ke sin a atau cos a; Verifikasi numerik: Jangan pernah menulis sin(500 km); tulis sin(500/6371 rad) = sin(4,497°).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a = s_a / R (dalam radian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi panjang fisik s_a dengan R sebelum memasukkannya ke sin a atau cos a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jangan pernah menulis sin(500 km); tulis sin(500/6371 rad) = sin(4,497°).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan khusus konsep Buku 20 sebelum memasuki Buku 21 dan 22. Khusus 17D (Menukar sisi a (sudut) dengan panjang busur fisik s_a): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 17C (Lupa mengubah E ke radian saat menghitung luas) serta menopang 17E (Mengira dua segitiga dengan sudut sama (AAA) boleh beda ukuran) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh menukar sisi a (sudut) dengan panjang busur fisik s_a tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>E. Mengira dua segitiga dengan sudut sama (AAA) boleh beda ukuran</h3></summary>

  <p><strong>Catatan:</strong> Mengulang bukti Bab 13B bahwa pada bola tetap R, AAA otomatis menentukan ukuran dan sisi segitiga secara tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan mengira dua segitiga dengan sudut sama (aaa) boleh beda ukuran menggunakan data AAA ⇒ SSS (melalui segitiga kutub).</p>

  <h4>Poin bahasan</h4>
  <p>Mengulang bukti Bab 13B bahwa pada bola tetap R, AAA otomatis menentukan ukuran dan sisi segitiga secara tunggal; Inti teknis E17: Ingat hubungan Luas = R²(A + B + C − π); Verifikasi numerik: Memperbesar segitiga di permukaan bola selalu mengubah besar ketiga sudutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>AAA ⇒ SSS (melalui segitiga kutub).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat hubungan Luas = R²(A + B + C − π).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memperbesar segitiga di permukaan bola selalu mengubah besar ketiga sudutnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kesalahan khusus konsep Buku 20 sebelum memasuki Buku 21 dan 22. Khusus 17E (Mengira dua segitiga dengan sudut sama (AAA) boleh beda ukuran): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 setelah 17D dan menjembatani Bab 18 (Latihan Sintesis dan Transisi ke Buku 21–22) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan mengira dua segitiga dengan sudut sama (aaa) boleh beda ukuran, atau mengabaikan syarat AAA ⇒ SSS (melalui segitiga kutub)..</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Sintesis dan Transisi ke Buku 21–22</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh materi geometri sferis dalam satu paket soal terpadu serta menjembatani pembaca menuju Aturan Napier (Buku 21) dan Hukum Trigonometri Sferis (Buku 22).</p>

  <details>
  <summary><h3>A. Peta hubungan Buku 20 ke Buku 21 dan 22</h3></summary>

  <p><strong>Catatan:</strong> Memetakan seluruh hasil Buku 20 yang langsung menjadi prasyarat Buku 21 (Napier) dan Buku 22 (Hukum Kosinus/Sinus).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan serta menguji peta hubungan buku 20 ke buku 21 dan 22 menggunakan data Segitiga kutub → aturan dualitas.</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan seluruh hasil Buku 20 yang langsung menjadi prasyarat Buku 21 (Napier) dan Buku 22 (Hukum Kosinus/Sinus); Inti teknis A18: Pastikan batas cakupan antar buku tetap bersih tanpa pengulangan; Verifikasi numerik: Di Buku 21, segitiga siku-siku C = 90° akan diselesaikan cepat dengan lingkaran Napie.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga kutub → aturan dualitas; jarak sferis sudut pusat → sisi a, b, c; E &gt; 0 → pemeriksaan konsistensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan batas cakupan antar buku tetap bersih tanpa pengulangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Buku 21, segitiga siku-siku C = 90° akan diselesaikan cepat dengan lingkaran Napier; di Buku 22, segitiga oblik diselesaikan dengan hukum kosinus dan sinus sferis.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi akhir Buku 20; tidak mengulang penurunan Aturan Napier atau hukum oblik. Khusus 18A (Peta hubungan Buku 20 ke Buku 21 dan 22): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 17 (Kesalahan Umum dalam Geometri Sferis) dan menyiapkan Subbab 18B (Latihan sintesis 1: irisan bidang, lingkaran besar, dan jarak sferis) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh peta hubungan buku 20 ke buku 21 dan 22 tanpa memeriksa orientasi atau skala R.</p>

  </details>

  <details>
  <summary><h3>B. Latihan sintesis 1: irisan bidang, lingkaran besar, dan jarak sferis</h3></summary>

  <p><strong>Catatan:</strong> Soal terpadu menghitung jari-jari lingkaran kecil, normal lingkaran besar, dan jarak sferis dua titik di R³.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis dan menerapkan latihan sintesis 1: irisan bidang, lingkaran besar, dan jarak sferis menggunakan data r = √(R² − d²), n = P × Q, θ = arccos(P · Q / R²).</p>

  <h4>Poin bahasan</h4>
  <p>Soal terpadu menghitung jari-jari lingkaran kecil, normal lingkaran besar, dan jarak sferis dua titik di R³; Inti teknis B18: Verifikasi hasil menggunakan satuan radian dan derajat; Verifikasi numerik: Diberikan P(1,0,0) dan Q(0, 1/√2, 1/√2) di S²: P · Q = 0 sehingga θ = 90° (π/2), norm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>r = √(R² − d²), n = P × Q, θ = arccos(P · Q / R²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi hasil menggunakan satuan radian dan derajat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan P(1,0,0) dan Q(0, 1/√2, 1/√2) di S²: P · Q = 0 sehingga θ = 90° (π/2), normal bidang n = (0, −1/√2, 1/√2), dan kedua kutubnya adalah ±n.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi akhir Buku 20; tidak mengulang penurunan Aturan Napier atau hukum oblik. Khusus 18B (Latihan sintesis 1): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 18A (Peta hubungan Buku 20 ke Buku 21 dan 22) serta menopang 18C (Latihan sintesis 2: konstruksi segitiga kutub dan verifikasi) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menerapkan asumsi datar ketika mengerjakan latihan sintesis 1, atau mengabaikan syarat r = √(R² − d²), n = P × Q, θ = arccos(P · Q /.</p>

  </details>

  <details>
  <summary><h3>C. Latihan sintesis 2: konstruksi segitiga kutub dan verifikasi</h3></summary>

  <p><strong>Catatan:</strong> Soal konstruksi penuh segitiga kutub dari 3 sudut/sisi dan verifikasi a' + A = 180°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung latihan sintesis 2: konstruksi segitiga kutub dan verifikasi menggunakan data a' = π − A, b' = π − B, c' = π − C.</p>

  <h4>Poin bahasan</h4>
  <p>Soal konstruksi penuh segitiga kutub dari 3 sudut/sisi dan verifikasi a' + A = 180°; Inti teknis C18: Cek pertidaksamaan 0 &lt; a' + b' + c' &lt; 360°; Verifikasi numerik: Jika ABC memiliki A = 80°, B = 95°, C = 115°, maka a' = 100°, b' = 85°, c' = 65° (tot.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = π − A, b' = π − B, c' = π − C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek pertidaksamaan 0 &lt; a' + b' + c' &lt; 360°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ABC memiliki A = 80°, B = 95°, C = 115°, maka a' = 100°, b' = 85°, c' = 65° (total = 250° &lt; 360°, valid!).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi akhir Buku 20; tidak mengulang penurunan Aturan Napier atau hukum oblik. Khusus 18C (Latihan sintesis 2): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 18B (Latihan sintesis 1: irisan bidang, lingkaran besar, dan jarak sferis) serta menopang 18D (Latihan sintesis 3: lebihan sferis, luas lune, dan poligon) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda atau satuan derajat/radian saat mengeksekusi langkah 'Cek pertidaksamaan 0 &lt; a' + b' + c' &lt; 360°.'.</p>

  </details>

  <details>
  <summary><h3>D. Latihan sintesis 3: lebihan sferis, luas lune, dan poligon</h3></summary>

  <p><strong>Catatan:</strong> Soal perbandingan luas segitiga, segiempat sferis, dan lune pada bola Bumi R = 6.371 km.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan serta membedakan latihan sintesis 3: lebihan sferis, luas lune, dan poligon menggunakan data L_lune = 2R²A, L_segitiga = R²E, L_poligon = R²(∑ θ_i − (n−2)π).</p>

  <h4>Poin bahasan</h4>
  <p>Soal perbandingan luas segitiga, segiempat sferis, dan lune pada bola Bumi R = 6.371 km; Inti teknis D18: Ubah semua sudut ke radian sebelum mengalikan R²; Verifikasi numerik: Segitiga sferis dengan sudut (90°, 60°, 60°) memiliki E = 30° = π/6 rad, sehingga lua.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L_lune = 2R²A, L_segitiga = R²E, L_poligon = R²(∑ θ_i − (n−2)π).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah semua sudut ke radian sebelum mengalikan R².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga sferis dengan sudut (90°, 60°, 60°) memiliki E = 30° = π/6 rad, sehingga luasnya tepat πR²/6 (1/24 dari luas total bola!).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi akhir Buku 20; tidak mengulang penurunan Aturan Napier atau hukum oblik. Khusus 18D (Latihan sintesis 3): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 18C (Latihan sintesis 2: konstruksi segitiga kutub dan verifikasi) serta menopang 18E (Latihan sintesis 4: uji validitas SSS, AAA, dan koreksi Legendre) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menafsirkan kasus batas pada latihan sintesis 3: lebihan sferis, luas lune, dan poligon seperti yang terlihat dalam contoh Segitiga sferis dengan sudut (90°, 60°, 60°) .</p>

  </details>

  <details>
  <summary><h3>E. Latihan sintesis 4: uji validitas SSS, AAA, dan koreksi Legendre</h3></summary>

  <p><strong>Catatan:</strong> Soal diagnostik menolak tripel sisi/sudut mustahil dan menghitung sudut datar ekuivalen segitiga kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi latihan sintesis 4: uji validitas sss, aaa, dan koreksi legendre menggunakan data Gunakan checklist Bab 8E dan koreksi E/3 dari Bab 12C.</p>

  <h4>Poin bahasan</h4>
  <p>Soal diagnostik menolak tripel sisi/sudut mustahil dan menghitung sudut datar ekuivalen segitiga kecil; Inti teknis E18: Tolak segera jika keliling ≥ 360° atau A + B + C ≤ 180°; Verifikasi numerik: Tripel (120°, 120°, 120°) punya keliling 360° sehingga DEGENERAT (berada pada satu li.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan checklist Bab 8E dan koreksi E/3 dari Bab 12C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak segera jika keliling ≥ 360° atau A + B + C ≤ 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tripel (120°, 120°, 120°) punya keliling 360° sehingga DEGENERAT (berada pada satu lingkaran besar penuh!).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi akhir Buku 20; tidak mengulang penurunan Aturan Napier atau hukum oblik. Khusus 18E (Latihan sintesis 4): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada Subbab 18D (Latihan sintesis 3: lebihan sferis, luas lune, dan poligon) serta menopang 18F (Uji diagnostik akhir: benar/salah geometri sferis) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan validitas sebelum memakai latihan sintesis 4 di luar domain Eulerian.</p>

  </details>

  <details>
  <summary><h3>F. Uji diagnostik akhir: benar/salah geometri sferis</h3></summary>

  <p><strong>Catatan:</strong> Lima pernyataan uji benar/salah beserta kewajiban alasan matematis atau contoh tandingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mensintesis serta menyelesaikan uji diagnostik akhir: benar/salah geometri sferis menggunakan data Mencakup lingkaran besar, jarak antipodal, AAA, E, dan proyeksi gnomon.</p>

  <h4>Poin bahasan</h4>
  <p>Lima pernyataan uji benar/salah beserta kewajiban alasan matematis atau contoh tandingan; Inti teknis F18: Beri contoh tandingan eksplisit (misal segitiga tri-kuadranal) untuk setiap pernyataan salah; Verifikasi numerik: (1) 'Dua lingkaran besar berbeda berpotongan di tepat dua titik antipodal' (Benar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencakup lingkaran besar, jarak antipodal, AAA, E, dan proyeksi gnomonik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri contoh tandingan eksplisit (misal segitiga tri-kuadranal) untuk setiap pernyataan salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1) 'Dua lingkaran besar berbeda berpotongan di tepat dua titik antipodal' (Benar). (2) 'Segitiga sferis dapat memiliki tiga sudut 90°' (Benar). (3) 'Dua segitiga sferis dengan AAA sama selalu kongruen pada bola yang sama' (Benar). (4) 'Luas lune 90° adalah πR²/2' (Benar). (5) 'Di luar khatulistiwa, busur paralel adalah jalur terpendek' (Salah).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi akhir Buku 20; tidak mengulang penurunan Aturan Napier atau hukum oblik. Khusus 18F (Uji diagnostik akhir): tidak merambah bagian lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan seluruh rangkaian Geometri Sferis dan Segitiga Sferis dan menjadi prasyarat Buku 21 (Aturan Napier) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka tunggal dari contoh uji diagnostik akhir tanpa memeriksa orientasi atau skala R.</p>

  </details>

</details>
