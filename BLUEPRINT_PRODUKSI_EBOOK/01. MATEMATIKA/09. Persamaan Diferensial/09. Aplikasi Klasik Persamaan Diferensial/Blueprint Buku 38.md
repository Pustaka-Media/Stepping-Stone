<h1>Model Mekanika: Pendulum, Pegas, dan Getaran Teredam</h1>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Batas Cakupan:</strong> pendulum sederhana serta tak-linear, massa-pegas teredam-terpaksa, resonansi mekanis, energi osilator, dan reduksi model orde dua ke sistem orde satu; teori stabilitas serta analisis nonliniernya menjadi milik rumpun 06, dan penyelesaian numeriknya menjadi milik cabang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan pemodelan mekanika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun hukum gerak Newton, gaya pegas Hooke, dan gaya redam viskos ke dalam persamaan diferensial orde dua.</p>

  <details>
  <summary><h3>A. Hukum Newton sebagai dasar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir hukum newton sebagai dasar pada bahasan gagasan pemodelan mekanika secara tepat dan terukur (unit 1.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip hukum newton sebagai dasar dalam konteks gagasan pemodelan mekanika, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada hukum newton sebagai dasar selalu bekerja melawan arah simpangan atau kecepatan dalam gagasan pemodelan mekanika (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada hukum newton sebagai dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.1: Fenomena pelayangan (beat) muncul saat ω dekat namun tidak sama dengan ω₀ tanpa redaman, membentuk selubung amplitudo berfrekuensi |ω − ω₀|/2 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi hukum newton sebagai dasar menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman hukum newton sebagai dasar memperkuat fondasi Bab 1 dan menyiapkan langkah pemodelan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di hukum newton sebagai dasar ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis contoh kasus pada bahasan gagasan pemodelan mekanika secara tepat dan terukur (unit 1.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip contoh kasus dalam konteks gagasan pemodelan mekanika, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam contoh kasus meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.2: Pada getaran terpaksa dengan ω jauh di atas ω₀, amplitudo tunak mendekati F₀/(mω²) dan fasa respons tertinggal hampir π radian dari gaya dorong (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Redaman gesekan kering Coulomb dan pegas nonlinier Duffing lanjut berada di luar ruang lingkup dasar contoh kasus.</p>
  <h4>Keterkaitan</h4><p>Kajian contoh kasus memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada contoh kasus: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memeriksa hasil pada bahasan gagasan pemodelan mekanika secara tepat dan terukur (unit 1.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip memeriksa hasil dalam konteks gagasan pemodelan mekanika, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum memeriksa hasil mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.3: Untuk m = 1 kg dan k = 9 N/m, konstanta redaman kritis bernilai c_crit = 2√(mk) = 6 N·s/m; nilai c = 6 memberi kembalinya posisi tercepat tanpa osilasi (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan memeriksa hasil diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Pendekatan memeriksa hasil menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum memeriksa hasil ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah menyimpulkan pada bahasan gagasan pemodelan mekanika secara tepat dan terukur (unit 1.4).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip menyimpulkan dalam konteks gagasan pemodelan mekanika, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan menyimpulkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.4: Sistem massa-pegas tanpa redaman m = 2 kg dan k = 18 N/m memenuhi 2x″ + 18x = 0 dengan ω₀ = 3 rad/s dan periode T = 2π/3 ≈ 2.0944 s (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menyimpulkan memperkuat fondasi Bab 1 dan menyiapkan langkah pemodelan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada menyimpulkan: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis latihan menyusun gaya pada bahasan gagasan pemodelan mekanika secara tepat dan terukur (unit 1.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip latihan menyusun gaya dalam konteks gagasan pemodelan mekanika, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam latihan menyusun gaya meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak latihan menyusun gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.5: Pendulum taklinear penuh θ″ + (g/L) sin θ = 0 tidak lagi memiliki periode yang bebas dari simpangan awal θ₀ (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan latihan menyusun gaya berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Pemahaman latihan menyusun gaya memperkuat fondasi Bab 1 dan menyiapkan langkah pemodelan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum latihan menyusun gaya ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi memeriksa syarat awal gerak pada bahasan gagasan pemodelan mekanika secara tepat dan terukur (unit 1.6).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa syarat awal gerak dalam konteks gagasan pemodelan mekanika, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam memeriksa syarat awal gerak meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model memeriksa syarat awal gerak berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 1.6: Pada simpangan awal θ₀ = 60°, koreksi deret periode T/T₀ ≈ 1 + ¼ sin²(30°) + (9/64) sin⁴(30°) ≈ 1.0713 (lebih lambat sekitar 7,1%) (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Analisis memeriksa syarat awal gerak membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Penguasaan memeriksa syarat awal gerak terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di memeriksa syarat awal gerak ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Massa pegas tanpa redaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas getaran harmonik bebas tanpa redaman beserta amplitudo, frekuensi sudut alami, dan fase awal.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan contoh kasus pada bahasan massa pegas tanpa redaman secara tepat dan terukur (unit 2.1).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip contoh kasus dalam konteks massa pegas tanpa redaman, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada contoh kasus selalu bekerja melawan arah simpangan atau kecepatan dalam massa pegas tanpa redaman (Perko, 2001).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum II Newton ΣF = m x″ lalu kumpulkan seluruh suku posisi serta kecepatan di ruas kiri guna merampungkan model contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.1: Fenomena pelayangan (beat) muncul saat ω dekat namun tidak sama dengan ω₀ tanpa redaman, membentuk selubung amplitudo berfrekuensi |ω − ω₀|/2 (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Kajian contoh kasus memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada contoh kasus: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa hasil pada bahasan massa pegas tanpa redaman secara tepat dan terukur (unit 2.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa hasil dalam konteks massa pegas tanpa redaman, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada memeriksa hasil terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.2: Pendulum taklinear penuh θ″ + (g/L) sin θ = 0 tidak lagi memiliki periode yang bebas dari simpangan awal θ₀ (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Analisis memeriksa hasil membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Taksiran memeriksa hasil menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di memeriksa hasil ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan menyimpulkan pada bahasan massa pegas tanpa redaman secara tepat dan terukur (unit 2.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip menyimpulkan dalam konteks massa pegas tanpa redaman, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian menyimpulkan tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model menyimpulkan berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.3: Pada getaran terpaksa dengan ω jauh di atas ω₀, amplitudo tunak mendekati F₀/(mω²) dan fasa respons tertinggal hampir π radian dari gaya dorong (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan menyimpulkan diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Taksiran menyimpulkan menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa menyimpulkan menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mencatat hasil pada bahasan massa pegas tanpa redaman secara tepat dan terukur (unit 2.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip mencatat hasil dalam konteks massa pegas tanpa redaman, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam mencatat hasil meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.4: Energi total osilator E(t) = ½mv² + ½kx² memenuhi dE/dt = −c v² ≤ 0 sehingga energi mekanik selalu menyusut ketika redaman c positif (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis mencatat hasil membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Konsep mencatat hasil langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada mencatat hasil.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan memeriksa syarat awal gerak pada bahasan massa pegas tanpa redaman secara tepat dan terukur (unit 2.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip memeriksa syarat awal gerak dalam konteks massa pegas tanpa redaman, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons memeriksa syarat awal gerak di massa pegas tanpa redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada memeriksa syarat awal gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 2.5: Fenomena pelayangan (beat) muncul saat ω dekat namun tidak sama dengan ω₀ tanpa redaman, membentuk selubung amplitudo berfrekuensi |ω − ω₀|/2 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa syarat awal gerak mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Pendekatan memeriksa syarat awal gerak menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa syarat awal gerak, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Massa pegas teredam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menambahkan gaya redaman sebanding kecepatan dan mengkaji peluruhan eksponensial amplitudo gerak.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis contoh kasus pada bahasan massa pegas teredam secara tepat dan terukur (unit 3.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip contoh kasus dalam konteks massa pegas teredam, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian contoh kasus tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.1: Aproksimasi sin θ ≈ θ pada θ = 0,2 rad (11,5°) memiliki galat relatif hanya sekitar 0,67%, tetapi pada θ = 1 rad (57,3°) galatnya melebar menjadi 18,8% (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep contoh kasus langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada contoh kasus: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi memeriksa hasil pada bahasan massa pegas teredam secara tepat dan terukur (unit 3.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip memeriksa hasil dalam konteks massa pegas teredam, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan memeriksa hasil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.2: Substitusi v = x′ mengubah m x″ + c x′ + k x = 0 menjadi sistem orde satu x′ = v dan v′ = −(k/m)x − (c/m)v (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Analisis memeriksa hasil membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa hasil memperkuat fondasi Bab 2 dan menyiapkan langkah pemodelan pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum memeriksa hasil ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi menyimpulkan pada bahasan massa pegas teredam secara tepat dan terukur (unit 3.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip menyimpulkan dalam konteks massa pegas teredam, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum menyimpulkan mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.3: Pada kasus lebih kritis x″ + 10x′ + 9x = 0, akar karakteristik r₁ = −1 dan r₂ = −9 menghasilkan solusi x(t) = A e⁻ᵗ + B e⁻⁹ᵗ yang tidak pernah berosilasi (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyimpulkan mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Taksiran menyimpulkan menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada menyimpulkan: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi mencatat hasil pada bahasan massa pegas teredam secara tepat dan terukur (unit 3.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mencatat hasil dalam konteks massa pegas teredam, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada mencatat hasil selalu bekerja melawan arah simpangan atau kecepatan dalam massa pegas teredam (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.4: Pada beban pegas yang ditarik diam hingga setimbang statis x_st = mg/k, gaya gravitasi saling meniadakan dengan peregangan awal sehingga persamaan tetap homogen (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencatat hasil berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Kajian mencatat hasil memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Pada mencatat hasil, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan latihan menyusun gaya pada bahasan massa pegas teredam secara tepat dan terukur (unit 3.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip latihan menyusun gaya dalam konteks massa pegas teredam, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase latihan menyusun gaya memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal latihan menyusun gaya melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 3.5: Rasio redaman takberdimensi ζ = c/(2√(mk)) memisahkan gerak kurang kritis (ζ kurang dari 1), kritis (ζ = 1), dan lebih kritis (ζ lebih dari 1) (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Struktur latihan menyusun gaya melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di latihan menyusun gaya ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Peredaman kurang kritis dan lebih kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan respons kurang kritis (underdamped), kritis, dan lebih kritis (overdamped) dari diskriminan karakteristik.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi contoh kasus pada bahasan peredaman kurang kritis dan lebih kritis secara tepat dan terukur (unit 4.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip contoh kasus dalam konteks peredaman kurang kritis dan lebih kritis, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada contoh kasus terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.1: Pendulum linear panjang L = 0,98 m dengan g = 9,8 m/s² memiliki ω₀ = √(g/L) = √10 ≈ 3,1623 rad/s dan periode T₀ ≈ 1,9869 s (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Struktur contoh kasus melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa contoh kasus menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir memeriksa hasil pada bahasan peredaman kurang kritis dan lebih kritis secara tepat dan terukur (unit 4.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip memeriksa hasil dalam konteks peredaman kurang kritis dan lebih kritis, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan memeriksa hasil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal memeriksa hasil melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.2: Pendulum taklinear penuh θ″ + (g/L) sin θ = 0 tidak lagi memiliki periode yang bebas dari simpangan awal θ₀ (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa hasil berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Pendekatan memeriksa hasil menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di memeriksa hasil ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menyimpulkan pada bahasan peredaman kurang kritis dan lebih kritis secara tepat dan terukur (unit 4.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip menyimpulkan dalam konteks peredaman kurang kritis dan lebih kritis, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam menyimpulkan meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.3: Menguji simpangan awal x(0) = 0,2 m dan x′(0) = 0 pada x″ + 16x = 0 menghasilkan x(t) = 0,2 cos(4t) dengan energi total konstan (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan menyimpulkan diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Hasil menyimpulkan membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada menyimpulkan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan mencatat hasil pada bahasan peredaman kurang kritis dan lebih kritis secara tepat dan terukur (unit 4.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip mencatat hasil dalam konteks peredaman kurang kritis dan lebih kritis, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam mencatat hasil meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.4: Untuk m = 1 kg dan k = 9 N/m, konstanta redaman kritis bernilai c_crit = 2√(mk) = 6 N·s/m; nilai c = 6 memberi kembalinya posisi tercepat tanpa osilasi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencatat hasil berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Struktur mencatat hasil melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Pada mencatat hasil, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir latihan menyusun gaya pada bahasan peredaman kurang kritis dan lebih kritis secara tepat dan terukur (unit 4.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip latihan menyusun gaya dalam konteks peredaman kurang kritis dan lebih kritis, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons latihan menyusun gaya di peredaman kurang kritis dan lebih kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada latihan menyusun gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.5: Amplitudo tunak terpaksa A(ω) = F₀ / √((k − mω²)² + c²ω²) mencapai puncak di frekuensi resonansi teredam ω_r = √(ω₀² − c²/(2m²)) bila c² kurang dari 2mk (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi latihan menyusun gaya menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Taksiran latihan menyusun gaya menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa latihan menyusun gaya menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan memeriksa syarat awal gerak pada bahasan peredaman kurang kritis dan lebih kritis secara tepat dan terukur (unit 4.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa syarat awal gerak dalam konteks peredaman kurang kritis dan lebih kritis, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada memeriksa syarat awal gerak selalu bekerja melawan arah simpangan atau kecepatan dalam peredaman kurang kritis dan lebih kritis (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum II Newton ΣF = m x″ lalu kumpulkan seluruh suku posisi serta kecepatan di ruas kiri guna merampungkan model memeriksa syarat awal gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 4.6: Untuk suspensi mobil m = 400 kg dan k = 16.000 N/m, redaman kritis adalah c_crit = 2√(6.400.000) ≈ 5.059,6 N·s/m (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan memeriksa syarat awal gerak diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Pendekatan memeriksa syarat awal gerak menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum memeriksa syarat awal gerak ke sistem orde satu dua dimensi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Massa pegas terpaksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis getaran terpaksa dengan gaya dorong sinusoid, respons transien, dan respons tunak.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi contoh kasus pada bahasan massa pegas terpaksa secara tepat dan terukur (unit 5.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip contoh kasus dalam konteks massa pegas terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase contoh kasus memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.1: Pada getaran terpaksa dengan ω jauh di atas ω₀, amplitudo tunak mendekati F₀/(mω²) dan fasa respons tertinggal hampir π radian dari gaya dorong (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Kajian contoh kasus mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Penguasaan contoh kasus terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di contoh kasus ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memeriksa hasil pada bahasan massa pegas terpaksa secara tepat dan terukur (unit 5.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa hasil dalam konteks massa pegas terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian memeriksa hasil tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.2: Persamaan teredam x″ + 2x′ + 5x = 0 (m = 1, c = 2, k = 5) memiliki akar r = −1 ± 2i sehingga gerak kurang kritis meluruh dengan faktor e⁻ᵗ dan frekuensi kuasi ω_d = 2 rad/s (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Penguasaan memeriksa hasil terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa memeriksa hasil menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi menyimpulkan pada bahasan massa pegas terpaksa secara tepat dan terukur (unit 5.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip menyimpulkan dalam konteks massa pegas terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada menyimpulkan terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal menyimpulkan melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.3: Aproksimasi sin θ ≈ θ pada θ = 0,2 rad (11,5°) memiliki galat relatif hanya sekitar 0,67%, tetapi pada θ = 1 rad (57,3°) galatnya melebar menjadi 18,8% (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan menyimpulkan diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Struktur menyimpulkan melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada menyimpulkan, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan mencatat hasil pada bahasan massa pegas terpaksa secara tepat dan terukur (unit 5.4).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mencatat hasil dalam konteks massa pegas terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase mencatat hasil memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum II Newton ΣF = m x″ lalu kumpulkan seluruh suku posisi serta kecepatan di ruas kiri guna merampungkan model mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.4: Energi total osilator E(t) = ½mv² + ½kx² memenuhi dE/dt = −c v² ≤ 0 sehingga energi mekanik selalu menyusut ketika redaman c positif (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Hasil mencatat hasil membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa mencatat hasil menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi memeriksa syarat awal gerak pada bahasan massa pegas terpaksa secara tepat dan terukur (unit 5.5).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip memeriksa syarat awal gerak dalam konteks massa pegas terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada memeriksa syarat awal gerak selalu bekerja melawan arah simpangan atau kecepatan dalam massa pegas terpaksa (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model memeriksa syarat awal gerak berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 5.5: Pada beban pegas yang ditarik diam hingga setimbang statis x_st = mg/k, gaya gravitasi saling meniadakan dengan peregangan awal sehingga persamaan tetap homogen (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi memeriksa syarat awal gerak menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa syarat awal gerak langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada memeriksa syarat awal gerak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Resonansi mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas resonansi murni tanpa redaman serta puncak frekuensi resonansi praktis pada sistem teredam.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi contoh kasus pada bahasan resonansi mekanis secara tepat dan terukur (unit 6.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip contoh kasus dalam konteks resonansi mekanis, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam contoh kasus meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.1: Fenomena pelayangan (beat) muncul saat ω dekat namun tidak sama dengan ω₀ tanpa redaman, membentuk selubung amplitudo berfrekuensi |ω − ω₀|/2 (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Struktur contoh kasus melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di contoh kasus ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan memeriksa hasil pada bahasan resonansi mekanis secara tepat dan terukur (unit 6.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa hasil dalam konteks resonansi mekanis, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan memeriksa hasil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.2: Untuk suspensi mobil m = 400 kg dan k = 16.000 N/m, redaman kritis adalah c_crit = 2√(6.400.000) ≈ 5.059,6 N·s/m (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Redaman gesekan kering Coulomb dan pegas nonlinier Duffing lanjut berada di luar ruang lingkup dasar memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Struktur memeriksa hasil melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menyimpulkan pada bahasan resonansi mekanis secara tepat dan terukur (unit 6.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip menyimpulkan dalam konteks resonansi mekanis, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase menyimpulkan memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.3: Amplitudo tunak terpaksa A(ω) = F₀ / √((k − mω²)² + c²ω²) mencapai puncak di frekuensi resonansi teredam ω_r = √(ω₀² − c²/(2m²)) bila c² kurang dari 2mk (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi menyimpulkan menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Hasil menyimpulkan membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada menyimpulkan, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan mencatat hasil pada bahasan resonansi mekanis secara tepat dan terukur (unit 6.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mencatat hasil dalam konteks resonansi mekanis, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada mencatat hasil selalu bekerja melawan arah simpangan atau kecepatan dalam resonansi mekanis (Perko, 2001).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.4: Menguji simpangan awal x(0) = 0,2 m dan x′(0) = 0 pada x″ + 16x = 0 menghasilkan x(t) = 0,2 cos(4t) dengan energi total konstan (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pendekatan mencatat hasil menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum mencatat hasil ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis latihan menyusun gaya pada bahasan resonansi mekanis secara tepat dan terukur (unit 6.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip latihan menyusun gaya dalam konteks resonansi mekanis, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan latihan menyusun gaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model latihan menyusun gaya berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 6.5: Fenomena pelayangan (beat) muncul saat ω dekat namun tidak sama dengan ω₀ tanpa redaman, membentuk selubung amplitudo berfrekuensi |ω − ω₀|/2 (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Kajian latihan menyusun gaya mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Penguasaan latihan menyusun gaya terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa latihan menyusun gaya menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pendulum sederhana linearisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan model pendulum sederhana melalui aproksimasi sudut kecil sin θ ≈ θ.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan contoh kasus pada bahasan pendulum sederhana linearisasi secara tepat dan terukur (unit 7.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip contoh kasus dalam konteks pendulum sederhana linearisasi, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada contoh kasus terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.1: Pada simpangan awal θ₀ = 60°, koreksi deret periode T/T₀ ≈ 1 + ¼ sin²(30°) + (9/64) sin⁴(30°) ≈ 1.0713 (lebih lambat sekitar 7,1%) (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan contoh kasus berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Penguasaan contoh kasus terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada contoh kasus.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa hasil pada bahasan pendulum sederhana linearisasi secara tepat dan terukur (unit 7.2).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip memeriksa hasil dalam konteks pendulum sederhana linearisasi, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase memeriksa hasil memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.2: Energi total osilator E(t) = ½mv² + ½kx² memenuhi dE/dt = −c v² ≤ 0 sehingga energi mekanik selalu menyusut ketika redaman c positif (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Kajian memeriksa hasil memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada memeriksa hasil: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan menyimpulkan pada bahasan pendulum sederhana linearisasi secara tepat dan terukur (unit 7.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks pendulum sederhana linearisasi, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons menyimpulkan di pendulum sederhana linearisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model menyimpulkan berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.3: Resonansi murni x″ + 9x = 6 cos(3t) menghasilkan solusi partikular x_p(t) = t sin(3t) sehingga amplitudo tumbuh linear tanpa batas seiring waktu (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyimpulkan berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Struktur menyimpulkan melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum menyimpulkan ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir mencatat hasil pada bahasan pendulum sederhana linearisasi secara tepat dan terukur (unit 7.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip mencatat hasil dalam konteks pendulum sederhana linearisasi, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum mencatat hasil mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum II Newton ΣF = m x″ lalu kumpulkan seluruh suku posisi serta kecepatan di ruas kiri guna merampungkan model mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.4: Amplitudo tunak terpaksa A(ω) = F₀ / √((k − mω²)² + c²ω²) mencapai puncak di frekuensi resonansi teredam ω_r = √(ω₀² − c²/(2m²)) bila c² kurang dari 2mk (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan mencatat hasil diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Pendekatan mencatat hasil menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada mencatat hasil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah latihan menyusun gaya pada bahasan pendulum sederhana linearisasi secara tepat dan terukur (unit 7.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip latihan menyusun gaya dalam konteks pendulum sederhana linearisasi, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons latihan menyusun gaya di pendulum sederhana linearisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak latihan menyusun gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.5: Persamaan teredam x″ + 2x′ + 5x = 0 (m = 1, c = 2, k = 5) memiliki akar r = −1 ± 2i sehingga gerak kurang kritis meluruh dengan faktor e⁻ᵗ dan frekuensi kuasi ω_d = 2 rad/s (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan latihan menyusun gaya diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Struktur latihan menyusun gaya melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Pada latihan menyusun gaya, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah memeriksa syarat awal gerak pada bahasan pendulum sederhana linearisasi secara tepat dan terukur (unit 7.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip memeriksa syarat awal gerak dalam konteks pendulum sederhana linearisasi, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase memeriksa syarat awal gerak memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model memeriksa syarat awal gerak berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 7.6: Rasio redaman takberdimensi ζ = c/(2√(mk)) memisahkan gerak kurang kritis (ζ kurang dari 1), kritis (ζ = 1), dan lebih kritis (ζ lebih dari 1) (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan memeriksa syarat awal gerak diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa syarat awal gerak membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada memeriksa syarat awal gerak, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pendulum tak linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempertahankan suku taklinear sin θ dalam persamaan pendulum penuh untuk simpangan besar.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan contoh kasus pada bahasan pendulum tak linear secara tepat dan terukur (unit 8.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip contoh kasus dalam konteks pendulum tak linear, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase contoh kasus memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.1: Untuk m = 1 kg dan k = 9 N/m, konstanta redaman kritis bernilai c_crit = 2√(mk) = 6 N·s/m; nilai c = 6 memberi kembalinya posisi tercepat tanpa osilasi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi contoh kasus menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman contoh kasus memperkuat fondasi Bab 7 dan menyiapkan langkah pemodelan pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa contoh kasus menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan memeriksa hasil pada bahasan pendulum tak linear secara tepat dan terukur (unit 8.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip memeriksa hasil dalam konteks pendulum tak linear, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian memeriksa hasil tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model memeriksa hasil berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.2: Pendulum linear panjang L = 0,98 m dengan g = 9,8 m/s² memiliki ω₀ = √(g/L) = √10 ≈ 3,1623 rad/s dan periode T₀ ≈ 1,9869 s (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Redaman gesekan kering Coulomb dan pegas nonlinier Duffing lanjut berada di luar ruang lingkup dasar memeriksa hasil.</p>
  <h4>Keterkaitan</h4><p>Kajian memeriksa hasil memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada memeriksa hasil.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah menyimpulkan pada bahasan pendulum tak linear secara tepat dan terukur (unit 8.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks pendulum tak linear, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada menyimpulkan terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.3: Energi total osilator E(t) = ½mv² + ½kx² memenuhi dE/dt = −c v² ≤ 0 sehingga energi mekanik selalu menyusut ketika redaman c positif (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Analisis menyimpulkan membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Penguasaan menyimpulkan terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa menyimpulkan menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan mencatat hasil pada bahasan pendulum tak linear secara tepat dan terukur (unit 8.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mencatat hasil dalam konteks pendulum tak linear, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian mencatat hasil tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.4: Resonansi murni x″ + 9x = 6 cos(3t) menghasilkan solusi partikular x_p(t) = t sin(3t) sehingga amplitudo tumbuh linear tanpa batas seiring waktu (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis mencatat hasil membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Penguasaan mencatat hasil terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di mencatat hasil ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis memeriksa syarat awal gerak pada bahasan pendulum tak linear secara tepat dan terukur (unit 8.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa syarat awal gerak dalam konteks pendulum tak linear, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada memeriksa syarat awal gerak terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak memeriksa syarat awal gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 8.5: Pada kasus lebih kritis x″ + 10x′ + 9x = 0, akar karakteristik r₁ = −1 dan r₂ = −9 menghasilkan solusi x(t) = A e⁻ᵗ + B e⁻⁹ᵗ yang tidak pernah berosilasi (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Analisis memeriksa syarat awal gerak membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Kajian memeriksa syarat awal gerak memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Pada memeriksa syarat awal gerak, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Periode pendulum untuk simpangan besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menaksir koreksi periode pendulum terhadap simpangan awal besar melalui pendekatan integral eliptik.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan contoh kasus pada bahasan periode pendulum untuk simpangan besar secara tepat dan terukur (unit 9.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip contoh kasus dalam konteks periode pendulum untuk simpangan besar, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian contoh kasus tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.1: Pendulum taklinear penuh θ″ + (g/L) sin θ = 0 tidak lagi memiliki periode yang bebas dari simpangan awal θ₀ (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan contoh kasus diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Pendekatan contoh kasus menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada contoh kasus, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan memeriksa hasil pada bahasan periode pendulum untuk simpangan besar secara tepat dan terukur (unit 9.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa hasil dalam konteks periode pendulum untuk simpangan besar, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons memeriksa hasil di periode pendulum untuk simpangan besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.2: Aproksimasi sin θ ≈ θ pada θ = 0,2 rad (11,5°) memiliki galat relatif hanya sekitar 0,67%, tetapi pada θ = 1 rad (57,3°) galatnya melebar menjadi 18,8% (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa hasil mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa hasil membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa memeriksa hasil menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan menyimpulkan pada bahasan periode pendulum untuk simpangan besar secara tepat dan terukur (unit 9.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip menyimpulkan dalam konteks periode pendulum untuk simpangan besar, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum menyimpulkan mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.3: Pada getaran terpaksa dengan ω jauh di atas ω₀, amplitudo tunak mendekati F₀/(mω²) dan fasa respons tertinggal hampir π radian dari gaya dorong (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis menyimpulkan membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Konsep menyimpulkan langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum menyimpulkan ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis mencatat hasil pada bahasan periode pendulum untuk simpangan besar secara tepat dan terukur (unit 9.4).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip mencatat hasil dalam konteks periode pendulum untuk simpangan besar, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian mencatat hasil tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal mencatat hasil melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.4: Fenomena pelayangan (beat) muncul saat ω dekat namun tidak sama dengan ω₀ tanpa redaman, membentuk selubung amplitudo berfrekuensi |ω − ω₀|/2 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Analisis mencatat hasil membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Struktur mencatat hasil melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada mencatat hasil: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan latihan menyusun gaya pada bahasan periode pendulum untuk simpangan besar secara tepat dan terukur (unit 9.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip latihan menyusun gaya dalam konteks periode pendulum untuk simpangan besar, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada latihan menyusun gaya terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum II Newton ΣF = m x″ lalu kumpulkan seluruh suku posisi serta kecepatan di ruas kiri guna merampungkan model latihan menyusun gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 9.5: Pada beban pegas yang ditarik diam hingga setimbang statis x_st = mg/k, gaya gravitasi saling meniadakan dengan peregangan awal sehingga persamaan tetap homogen (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Struktur latihan menyusun gaya melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum latihan menyusun gaya ke sistem orde satu dua dimensi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Mengubah model orde dua ke sistem orde satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah persamaan gerak orde dua menjadi sistem orde satu dua dimensi untuk analisis bidang fase.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi contoh kasus pada bahasan mengubah model orde dua ke sistem orde satu secara tepat dan terukur (unit 10.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip contoh kasus dalam konteks mengubah model orde dua ke sistem orde satu, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam contoh kasus meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal contoh kasus melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.1: Resonansi murni x″ + 9x = 6 cos(3t) menghasilkan solusi partikular x_p(t) = t sin(3t) sehingga amplitudo tumbuh linear tanpa batas seiring waktu (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep contoh kasus langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada contoh kasus, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan memeriksa hasil pada bahasan mengubah model orde dua ke sistem orde satu secara tepat dan terukur (unit 10.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip memeriksa hasil dalam konteks mengubah model orde dua ke sistem orde satu, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada memeriksa hasil terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.2: Pada beban pegas yang ditarik diam hingga setimbang statis x_st = mg/k, gaya gravitasi saling meniadakan dengan peregangan awal sehingga persamaan tetap homogen (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa hasil mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa hasil memperkuat fondasi Bab 9 dan menyiapkan langkah pemodelan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di memeriksa hasil ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi menyimpulkan pada bahasan mengubah model orde dua ke sistem orde satu secara tepat dan terukur (unit 10.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip menyimpulkan dalam konteks mengubah model orde dua ke sistem orde satu, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam menyimpulkan meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.3: Sistem massa-pegas tanpa redaman m = 2 kg dan k = 18 N/m memenuhi 2x″ + 18x = 0 dengan ω₀ = 3 rad/s dan periode T = 2π/3 ≈ 2.0944 s (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan menyimpulkan diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Pendekatan menyimpulkan menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di menyimpulkan ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji mencatat hasil pada bahasan mengubah model orde dua ke sistem orde satu secara tepat dan terukur (unit 10.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mencatat hasil dalam konteks mengubah model orde dua ke sistem orde satu, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons mencatat hasil di mengubah model orde dua ke sistem orde satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model mencatat hasil berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.4: Pada kasus lebih kritis x″ + 10x′ + 9x = 0, akar karakteristik r₁ = −1 dan r₂ = −9 menghasilkan solusi x(t) = A e⁻ᵗ + B e⁻⁹ᵗ yang tidak pernah berosilasi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Analisis mencatat hasil membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Konsep mencatat hasil langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum mencatat hasil ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan latihan menyusun gaya pada bahasan mengubah model orde dua ke sistem orde satu secara tepat dan terukur (unit 10.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip latihan menyusun gaya dalam konteks mengubah model orde dua ke sistem orde satu, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan latihan menyusun gaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada latihan menyusun gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.5: Pendulum linear panjang L = 0,98 m dengan g = 9,8 m/s² memiliki ω₀ = √(g/L) = √10 ≈ 3,1623 rad/s dan periode T₀ ≈ 1,9869 s (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan latihan menyusun gaya diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Taksiran latihan menyusun gaya menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada latihan menyusun gaya, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa syarat awal gerak pada bahasan mengubah model orde dua ke sistem orde satu secara tepat dan terukur (unit 10.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip memeriksa syarat awal gerak dalam konteks mengubah model orde dua ke sistem orde satu, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase memeriksa syarat awal gerak memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal memeriksa syarat awal gerak melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 10.6: Pada getaran terpaksa dengan ω jauh di atas ω₀, amplitudo tunak mendekati F₀/(mω²) dan fasa respons tertinggal hampir π radian dari gaya dorong (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa syarat awal gerak mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Taksiran memeriksa syarat awal gerak menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum memeriksa syarat awal gerak ke sistem orde satu dua dimensi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Energi pada osilator</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis kekekalan energi mekanik pada osilator bebas dan laju disipasi daya pada osilator teredam.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji contoh kasus pada bahasan energi pada osilator secara tepat dan terukur (unit 11.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip contoh kasus dalam konteks energi pada osilator, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum contoh kasus mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada contoh kasus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.1: Pada beban pegas yang ditarik diam hingga setimbang statis x_st = mg/k, gaya gravitasi saling meniadakan dengan peregangan awal sehingga persamaan tetap homogen (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi contoh kasus menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Kajian contoh kasus memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada contoh kasus, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan memeriksa hasil pada bahasan energi pada osilator secara tepat dan terukur (unit 11.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip memeriksa hasil dalam konteks energi pada osilator, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons memeriksa hasil di energi pada osilator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum II Newton ΣF = m x″ lalu kumpulkan seluruh suku posisi serta kecepatan di ruas kiri guna merampungkan model memeriksa hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.2: Resonansi murni x″ + 9x = 6 cos(3t) menghasilkan solusi partikular x_p(t) = t sin(3t) sehingga amplitudo tumbuh linear tanpa batas seiring waktu (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa hasil langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di memeriksa hasil ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah menyimpulkan pada bahasan energi pada osilator secara tepat dan terukur (unit 11.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip menyimpulkan dalam konteks energi pada osilator, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan menyimpulkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.3: Menguji simpangan awal x(0) = 0,2 m dan x′(0) = 0 pada x″ + 16x = 0 menghasilkan x(t) = 0,2 cos(4t) dengan energi total konstan (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menyimpulkan berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menyimpulkan memperkuat fondasi Bab 10 dan menyiapkan langkah pemodelan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada menyimpulkan, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan mencatat hasil pada bahasan energi pada osilator secara tepat dan terukur (unit 11.4).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip mencatat hasil dalam konteks energi pada osilator, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons mencatat hasil di energi pada osilator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.4: Pada simpangan awal θ₀ = 60°, koreksi deret periode T/T₀ ≈ 1 + ¼ sin²(30°) + (9/64) sin⁴(30°) ≈ 1.0713 (lebih lambat sekitar 7,1%) (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pendekatan mencatat hasil menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa mencatat hasil menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan memeriksa syarat awal gerak pada bahasan energi pada osilator secara tepat dan terukur (unit 11.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa syarat awal gerak dalam konteks energi pada osilator, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons memeriksa syarat awal gerak di energi pada osilator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak memeriksa syarat awal gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 11.5: Pendulum taklinear penuh θ″ + (g/L) sin θ = 0 tidak lagi memiliki periode yang bebas dari simpangan awal θ₀ (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Taksiran memeriksa syarat awal gerak menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada memeriksa syarat awal gerak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel parameter getaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum parameter massa, redaman, kekakuan, dan rasio redaman dalam tabel referensi getaran.</p>

  <details>
  <summary><h3>A. Kolom parameter</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah kolom parameter pada bahasan tabel parameter getaran secara tepat dan terukur (unit 12.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip kolom parameter dalam konteks tabel parameter getaran, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada kolom parameter selalu bekerja melawan arah simpangan atau kecepatan dalam tabel parameter getaran (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung kolom parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.1: Pendulum taklinear penuh θ″ + (g/L) sin θ = 0 tidak lagi memiliki periode yang bebas dari simpangan awal θ₀ (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian kolom parameter mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Konsep kolom parameter langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Pada kolom parameter, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

  <details>
  <summary><h3>B. Kolom arti fisis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kolom arti fisis pada bahasan tabel parameter getaran secara tepat dan terukur (unit 12.2).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip kolom arti fisis dalam konteks tabel parameter getaran, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada kolom arti fisis terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model kolom arti fisis berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.2: Resonansi murni x″ + 9x = 6 cos(3t) menghasilkan solusi partikular x_p(t) = t sin(3t) sehingga amplitudo tumbuh linear tanpa batas seiring waktu (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi kolom arti fisis menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Penguasaan kolom arti fisis terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada kolom arti fisis: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi contoh pengisian pada bahasan tabel parameter getaran secara tepat dan terukur (unit 12.3).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip contoh pengisian dalam konteks tabel parameter getaran, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase contoh pengisian memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada contoh pengisian.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.3: Persamaan teredam x″ + 2x′ + 5x = 0 (m = 1, c = 2, k = 5) memiliki akar r = −1 ± 2i sehingga gerak kurang kritis meluruh dengan faktor e⁻ᵗ dan frekuensi kuasi ω_d = 2 rad/s (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Konsep contoh pengisian langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum contoh pengisian ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi memeriksa hasil pada bahasan tabel parameter getaran secara tepat dan terukur (unit 12.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip memeriksa hasil dalam konteks tabel parameter getaran, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum memeriksa hasil mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal memeriksa hasil melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.4: Substitusi v = x′ mengubah m x″ + c x′ + k x = 0 menjadi sistem orde satu x′ = v dan v′ = −(k/m)x − (c/m)v (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi memeriksa hasil menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa hasil membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada memeriksa hasil, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan mencatat hasil pada bahasan tabel parameter getaran secara tepat dan terukur (unit 12.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip mencatat hasil dalam konteks tabel parameter getaran, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam mencatat hasil meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 12.5: Resonansi murni x″ + 9x = 6 cos(3t) menghasilkan solusi partikular x_p(t) = t sin(3t) sehingga amplitudo tumbuh linear tanpa batas seiring waktu (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian mencatat hasil mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Hasil mencatat hasil membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada mencatat hasil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan umum model mekanika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kekeliruan umum seperti salah satuan SI, lupa tanda gaya pemulih, atau memakai aproksimasi sudut kecil terlalu jauh.</p>

  <details>
  <summary><h3>A. Salah tanda gaya redam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji salah tanda gaya redam pada bahasan kesalahan umum model mekanika secara tepat dan terukur (unit 13.1).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip salah tanda gaya redam dalam konteks kesalahan umum model mekanika, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum salah tanda gaya redam mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi salah tanda gaya redam.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.1: Pendulum taklinear penuh θ″ + (g/L) sin θ = 0 tidak lagi memiliki periode yang bebas dari simpangan awal θ₀ (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan salah tanda gaya redam diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Penguasaan salah tanda gaya redam terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa salah tanda gaya redam menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>B. Lupa satuan massa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi lupa satuan massa pada bahasan kesalahan umum model mekanika secara tepat dan terukur (unit 13.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengaplikasikan prinsip lupa satuan massa dalam konteks kesalahan umum model mekanika, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons lupa satuan massa di kesalahan umum model mekanika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal lupa satuan massa melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.2: Untuk suspensi mobil m = 400 kg dan k = 16.000 N/m, redaman kritis adalah c_crit = 2√(6.400.000) ≈ 5.059,6 N·s/m (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Analisis lupa satuan massa membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Kajian lupa satuan massa memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di lupa satuan massa ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>C. Menyamakan frekuensi alami dan paksa</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis menyamakan frekuensi alami dan paksa pada bahasan kesalahan umum model mekanika secara tepat dan terukur (unit 13.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip menyamakan frekuensi alami dan paksa dalam konteks kesalahan umum model mekanika, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian menyamakan frekuensi alami dan paksa tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model menyamakan frekuensi alami dan paksa berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.3: Energi total osilator E(t) = ½mv² + ½kx² memenuhi dE/dt = −c v² ≤ 0 sehingga energi mekanik selalu menyusut ketika redaman c positif (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menyamakan frekuensi alami dan paksa memperkuat fondasi Bab 12 dan menyiapkan langkah pemodelan pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di menyamakan frekuensi alami dan paksa ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir cara memperbaiki pada bahasan kesalahan umum model mekanika secara tepat dan terukur (unit 13.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip cara memperbaiki dalam konteks kesalahan umum model mekanika, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan cara memperbaiki.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi cara memperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.4: Pada getaran terpaksa dengan ω jauh di atas ω₀, amplitudo tunak mendekati F₀/(mω²) dan fasa respons tertinggal hampir π radian dari gaya dorong (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep cara memperbaiki langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada cara memperbaiki.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis latihan menyusun gaya pada bahasan kesalahan umum model mekanika secara tepat dan terukur (unit 13.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip latihan menyusun gaya dalam konteks kesalahan umum model mekanika, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada latihan menyusun gaya selalu bekerja melawan arah simpangan atau kecepatan dalam kesalahan umum model mekanika (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi latihan menyusun gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.5: Pendulum linear panjang L = 0,98 m dengan g = 9,8 m/s² memiliki ω₀ = √(g/L) = √10 ≈ 3,1623 rad/s dan periode T₀ ≈ 1,9869 s (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi latihan menyusun gaya menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Hasil latihan menyusun gaya membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada latihan menyusun gaya, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji memeriksa syarat awal gerak pada bahasan kesalahan umum model mekanika secara tepat dan terukur (unit 13.6).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip memeriksa syarat awal gerak dalam konteks kesalahan umum model mekanika, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan memeriksa syarat awal gerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung memeriksa syarat awal gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 13.6: Aproksimasi sin θ ≈ θ pada θ = 0,2 rad (11,5°) memiliki galat relatif hanya sekitar 0,67%, tetapi pada θ = 1 rad (57,3°) galatnya melebar menjadi 18,8% (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Redaman gesekan kering Coulomb dan pegas nonlinier Duffing lanjut berada di luar ruang lingkup dasar memeriksa syarat awal gerak.</p>
  <h4>Keterkaitan</h4><p>Pendekatan memeriksa syarat awal gerak menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di memeriksa syarat awal gerak ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan getaran bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memuat latihan terstruktur bagi sistem massa-pegas getaran bebas tanpa maupun dengan redaman.</p>

  <details>
  <summary><h3>A. Soal tanpa redaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir soal tanpa redaman pada bahasan latihan getaran bebas secara tepat dan terukur (unit 14.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip soal tanpa redaman dalam konteks latihan getaran bebas, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada soal tanpa redaman selalu bekerja melawan arah simpangan atau kecepatan dalam latihan getaran bebas (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model soal tanpa redaman berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.1: Amplitudo tunak terpaksa A(ω) = F₀ / √((k − mω²)² + c²ω²) mencapai puncak di frekuensi resonansi teredam ω_r = √(ω₀² − c²/(2m²)) bila c² kurang dari 2mk (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Analisis soal tanpa redaman membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Taksiran soal tanpa redaman menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di soal tanpa redaman ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

  <details>
  <summary><h3>B. Soal teredam</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis soal teredam pada bahasan latihan getaran bebas secara tepat dan terukur (unit 14.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip soal teredam dalam konteks latihan getaran bebas, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum soal teredam mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model soal teredam berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.2: Untuk suspensi mobil m = 400 kg dan k = 16.000 N/m, redaman kritis adalah c_crit = 2√(6.400.000) ≈ 5.059,6 N·s/m (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Konsep soal teredam langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa soal teredam menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan soal campuran pada bahasan latihan getaran bebas secara tepat dan terukur (unit 14.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip soal campuran dalam konteks latihan getaran bebas, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase soal campuran memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal soal campuran melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.3: Sistem massa-pegas tanpa redaman m = 2 kg dan k = 18 N/m memenuhi 2x″ + 18x = 0 dengan ω₀ = 3 rad/s dan periode T = 2π/3 ≈ 2.0944 s (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi soal campuran menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Pemahaman soal campuran memperkuat fondasi Bab 13 dan menyiapkan langkah pemodelan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada soal campuran.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan pembahasan pada bahasan latihan getaran bebas secara tepat dan terukur (unit 14.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyoroti prinsip pembahasan dalam konteks latihan getaran bebas, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons pembahasan di latihan getaran bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi pembahasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.4: Untuk m = 1 kg dan k = 9 N/m, konstanta redaman kritis bernilai c_crit = 2√(mk) = 6 N·s/m; nilai c = 6 memberi kembalinya posisi tercepat tanpa osilasi (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Penguasaan pembahasan terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada pembahasan, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan memeriksa syarat awal gerak pada bahasan latihan getaran bebas secara tepat dan terukur (unit 14.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip memeriksa syarat awal gerak dalam konteks latihan getaran bebas, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada memeriksa syarat awal gerak terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak memeriksa syarat awal gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 14.5: Menguji simpangan awal x(0) = 0,2 m dan x′(0) = 0 pada x″ + 16x = 0 menghasilkan x(t) = 0,2 cos(4t) dengan energi total konstan (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan memeriksa syarat awal gerak diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Konsep memeriksa syarat awal gerak langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada memeriksa syarat awal gerak: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan getaran terpaksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penentuan amplitudo tunak dan sudut fase pada sistem getaran terpaksa.</p>

  <details>
  <summary><h3>A. Soal tanpa resonansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis soal tanpa resonansi pada bahasan latihan getaran terpaksa secara tepat dan terukur (unit 15.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menelusuri prinsip soal tanpa resonansi dalam konteks latihan getaran terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam soal tanpa resonansi meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan variabel keadaan dengan mendefinisikan x₁ = x dan x₂ = x′ sehingga model soal tanpa resonansi berwujud sistem linear orde satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.1: Pada beban pegas yang ditarik diam hingga setimbang statis x_st = mg/k, gaya gravitasi saling meniadakan dengan peregangan awal sehingga persamaan tetap homogen (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Pemahaman soal tanpa resonansi memperkuat fondasi Bab 14 dan menyiapkan langkah pemodelan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di soal tanpa resonansi ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>B. Soal resonansi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi soal resonansi pada bahasan latihan getaran terpaksa secara tepat dan terukur (unit 15.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip soal resonansi dalam konteks latihan getaran terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan soal resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh besaran massa (kg), kekakuan (N/m), dan redaman (N·s/m) telah berada dalam satuan SI sebelum menghitung soal resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.2: Fenomena pelayangan (beat) muncul saat ω dekat namun tidak sama dengan ω₀ tanpa redaman, membentuk selubung amplitudo berfrekuensi |ω − ω₀|/2 (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Taksiran soal resonansi menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih kritis selalu kembali lebih cepat ke kesetimbangan dibanding redaman kritis keliru pada soal resonansi.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan soal campuran pada bahasan latihan getaran terpaksa secara tepat dan terukur (unit 15.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip soal campuran dalam konteks latihan getaran terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada soal campuran terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum II Newton ΣF = m x″ lalu kumpulkan seluruh suku posisi serta kecepatan di ruas kiri guna merampungkan model soal campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.3: Pendulum taklinear penuh θ″ + (g/L) sin θ = 0 tidak lagi memiliki periode yang bebas dari simpangan awal θ₀ (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan soal campuran diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Hasil soal campuran membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada soal campuran, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi pembahasan pada bahasan latihan getaran terpaksa secara tepat dan terukur (unit 15.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menekankan prinsip pembahasan dalam konteks latihan getaran terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada pembahasan selalu bekerja melawan arah simpangan atau kecepatan dalam latihan getaran terpaksa (Perko, 2001).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada pembahasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.4: Substitusi v = x′ mengubah m x″ + c x′ + k x = 0 menjadi sistem orde satu x′ = v dan v′ = −(k/m)x − (c/m)v (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pembahasan berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Konsep pembahasan langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di pembahasan ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan mencatat hasil pada bahasan latihan getaran terpaksa secara tepat dan terukur (unit 15.5).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip mencatat hasil dalam konteks latihan getaran terpaksa, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada mencatat hasil terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 15.5: Energi total osilator E(t) = ½mv² + ½kx² memenuhi dE/dt = −c v² ≤ 0 sehingga energi mekanik selalu menyusut ketika redaman c positif (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Redaman gesekan kering Coulomb dan pegas nonlinier Duffing lanjut berada di luar ruang lingkup dasar mencatat hasil.</p>
  <h4>Keterkaitan</h4><p>Pendekatan mencatat hasil menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada mencatat hasil, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal cerita ayunan taman</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan ayunan taman sebagai pendulum teredam dan menguji kewajaran periode geraknya.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir membaca data pada bahasan soal cerita ayunan taman secara tepat dan terukur (unit 16.1).</p>
  <h4>Poin bahasan</h4><p>Uraian menautkan prinsip membaca data dalam konteks soal cerita ayunan taman, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada membaca data selalu bekerja melawan arah simpangan atau kecepatan dalam soal cerita ayunan taman (Perko, 2001).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak membaca data.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.1: Rasio redaman takberdimensi ζ = c/(2√(mk)) memisahkan gerak kurang kritis (ζ kurang dari 1), kritis (ζ = 1), dan lebih kritis (ζ lebih dari 1) (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Analisis membaca data membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Taksiran membaca data menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada membaca data, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun model</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi menyusun model pada bahasan soal cerita ayunan taman secara tepat dan terukur (unit 16.2).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip menyusun model dalam konteks soal cerita ayunan taman, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan menyusun model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak menyusun model.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.2: Fenomena pelayangan (beat) muncul saat ω dekat namun tidak sama dengan ω₀ tanpa redaman, membentuk selubung amplitudo berfrekuensi |ω − ω₀|/2 (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan menyusun model diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Hasil menyusun model membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di menyusun model ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>C. Menyelesaikan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan menyelesaikan pada bahasan soal cerita ayunan taman secara tepat dan terukur (unit 16.3).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip menyelesaikan dalam konteks soal cerita ayunan taman, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian menyelesaikan tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi menyelesaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.3: Untuk suspensi mobil m = 400 kg dan k = 16.000 N/m, redaman kritis adalah c_crit = 2√(6.400.000) ≈ 5.059,6 N·s/m (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Kajian menyelesaikan mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menyelesaikan memperkuat fondasi Bab 15 dan menyiapkan langkah pemodelan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada menyelesaikan, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

  <details>
  <summary><h3>D. Menafsirkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan menafsirkan pada bahasan soal cerita ayunan taman secara tepat dan terukur (unit 16.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengurai prinsip menafsirkan dalam konteks soal cerita ayunan taman, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ruang fase menafsirkan memasangkan posisi dan kecepatan (x, v) sebagai vektor keadaan sistem orde satu ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan karakteristik m r² + c r + k = 0 dan periksa tanda diskriminan Δ = c² − 4mk untuk menentukan bentuk solusi menafsirkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.4: Substitusi v = x′ mengubah m x″ + c x′ + k x = 0 menjadi sistem orde satu x′ = v dan v′ = −(k/m)x − (c/m)v (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi menafsirkan menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Taksiran menafsirkan menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum menafsirkan ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun gaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi latihan menyusun gaya pada bahasan soal cerita ayunan taman secara tepat dan terukur (unit 16.5).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip latihan menyusun gaya dalam konteks soal cerita ayunan taman, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi mekanis pada latihan menyusun gaya terjadi ketika frekuensi gaya luar berimpit atau mendekati frekuensi alami sehingga amplitudo melonjak tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode koefisien tak tentu A cos ωt + B sin ωt atau bentuk amplitudo-fase R cos(ωt − δ) saat mencari respons tunak latihan menyusun gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.5: Pendulum linear panjang L = 0,98 m dengan g = 9,8 m/s² memiliki ω₀ = √(g/L) = √10 ≈ 3,1623 rad/s dan periode T₀ ≈ 1,9869 s (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Kajian latihan menyusun gaya mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Pendekatan latihan menyusun gaya menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan perubahan tanda percepatan saat mengonversi pendulum latihan menyusun gaya ke sistem orde satu dua dimensi.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir memeriksa syarat awal gerak pada bahasan soal cerita ayunan taman secara tepat dan terukur (unit 16.6).</p>
  <h4>Poin bahasan</h4><p>Uraian mengkritisi prinsip memeriksa syarat awal gerak dalam konteks soal cerita ayunan taman, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum memeriksa syarat awal gerak mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak memeriksa syarat awal gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 16.6: Resonansi murni x″ + 9x = 6 cos(3t) menghasilkan solusi partikular x_p(t) = t sin(3t) sehingga amplitudo tumbuh linear tanpa batas seiring waktu (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Redaman gesekan kering Coulomb dan pegas nonlinier Duffing lanjut berada di luar ruang lingkup dasar memeriksa syarat awal gerak.</p>
  <h4>Keterkaitan</h4><p>Pemahaman memeriksa syarat awal gerak memperkuat fondasi Bab 15 dan menyiapkan langkah pemodelan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada memeriksa syarat awal gerak, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir amplitudo dan periode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menaksir amplitudo puncak dan periode nyata dari data kekakuan, massa, serta redaman terukur.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis contoh pembanding pada bahasan menaksir amplitudo dan periode secara tepat dan terukur (unit 17.1).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip contoh pembanding dalam konteks menaksir amplitudo dan periode, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons contoh pembanding di menaksir amplitudo dan periode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak contoh pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.1: Rasio redaman takberdimensi ζ = c/(2√(mk)) memisahkan gerak kurang kritis (ζ kurang dari 1), kritis (ζ = 1), dan lebih kritis (ζ lebih dari 1) (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan contoh pembanding diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Pendekatan contoh pembanding menjembatani model orde dua mekanika dengan visualisasi bidang fase pada rumpun 06.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di contoh pembanding ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah memeriksa kewajaran pada bahasan menaksir amplitudo dan periode secara tepat dan terukur (unit 17.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengukur prinsip memeriksa kewajaran dalam konteks menaksir amplitudo dan periode, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada memeriksa kewajaran selalu bekerja melawan arah simpangan atau kecepatan dalam menaksir amplitudo dan periode (Strogatz, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum II Newton ΣF = m x″ lalu kumpulkan seluruh suku posisi serta kecepatan di ruas kiri guna merampungkan model memeriksa kewajaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.2: Persamaan teredam x″ + 2x′ + 5x = 0 (m = 1, c = 2, k = 5) memiliki akar r = −1 ± 2i sehingga gerak kurang kritis meluruh dengan faktor e⁻ᵗ dan frekuensi kuasi ω_d = 2 rad/s (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Kajian memeriksa kewajaran mengasumsikan pegas mematuhi hukum Hooke linear tanpa kelelahan material maupun tumbukan kering.</p>
  <h4>Keterkaitan</h4><p>Taksiran memeriksa kewajaran menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hati-hati pada memeriksa kewajaran, menyamakan frekuensi resonansi teredam ω_r dengan frekuensi alami ω₀ tanpa mengurangi suku redaman.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji menyimpulkan pada bahasan menaksir amplitudo dan periode secara tepat dan terukur (unit 17.3).</p>
  <h4>Poin bahasan</h4><p>Uraian merangkai prinsip menyimpulkan dalam konteks menaksir amplitudo dan periode, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Respons transien dalam menyimpulkan meluruh secara eksponensial akibat redaman, sedangkan respons tunak bertahan mengikuti frekuensi gaya dorong.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal menyimpulkan melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.3: Pada beban pegas yang ditarik diam hingga setimbang statis x_st = mg/k, gaya gravitasi saling meniadakan dengan peregangan awal sehingga persamaan tetap homogen (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Koreksi udara apung dan peregangan tali pada ayunan menyimpulkan diabaikan agar struktur matematis tetap transparan.</p>
  <h4>Keterkaitan</h4><p>Taksiran menyimpulkan menjadi tolok ukur cepat sebelum melakukan perhitungan amplitudo serta periode di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Pada menyimpulkan, lupa mengalikan tebakan solusi partikular dengan faktor t saat terjadi resonansi murni membuat metode gagal.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan mencatat hasil pada bahasan menaksir amplitudo dan periode secara tepat dan terukur (unit 17.4).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip mencatat hasil dalam konteks menaksir amplitudo dan periode, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada mencatat hasil selalu bekerja melawan arah simpangan atau kecepatan dalam menaksir amplitudo dan periode (Teschl, 2009).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan dE/dt di sepanjang lintasan gerak guna membuktikan kekekalan atau laju disipasi energi mekanik pada mencatat hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.4: Pada kasus lebih kritis x″ + 10x′ + 9x = 0, akar karakteristik r₁ = −1 dan r₂ = −9 menghasilkan solusi x(t) = A e⁻ᵗ + B e⁻⁹ᵗ yang tidak pernah berosilasi (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Simulasi numerik integrasi waktu pendulum taklinear menggunakan metode Runge–Kutta dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Penguasaan mencatat hasil terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada mencatat hasil: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa syarat awal gerak</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan memeriksa syarat awal gerak pada bahasan menaksir amplitudo dan periode secara tepat dan terukur (unit 17.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip memeriksa syarat awal gerak dalam konteks menaksir amplitudo dan periode, menautkan intuisi fisis dengan ketepatan matematis (Perko, 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada memeriksa syarat awal gerak selalu bekerja melawan arah simpangan atau kecepatan dalam menaksir amplitudo dan periode (Perko, 2001).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak memeriksa syarat awal gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 17.5: Sistem massa-pegas tanpa redaman m = 2 kg dan k = 18 N/m memenuhi 2x″ + 18x = 0 dengan ω₀ = 3 rad/s dan periode T = 2π/3 ≈ 2.0944 s (Perko, 2001).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan memeriksa syarat awal gerak berfokus pada pemodelan mekanika klasik orde dua; teori bifurkasi dan kekacauan berada di rumpun 06.</p>
  <h4>Keterkaitan</h4><p>Hasil memeriksa syarat awal gerak membantu membedakan kesalahan satuan maupun tanda gaya pemulih yang diulas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di memeriksa syarat awal gerak ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus suspensi kendaraan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan kajian kasus perancangan sistem suspensi kendaraan bermotor terhadap guncangan jalan.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi membaca data pada bahasan kajian kasus suspensi kendaraan secara tepat dan terukur (unit 18.1).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip membaca data dalam konteks kajian kasus suspensi kendaraan, menautkan intuisi fisis dengan ketepatan matematis (Teschl, 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut alami ω₀ = √(k/m) menyatakan laju osilasi murni tanpa redaman maupun gaya luar pada pembahasan membaca data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal membaca data melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.1: Energi total osilator E(t) = ½mv² + ½kx² memenuhi dE/dt = −c v² ≤ 0 sehingga energi mekanik selalu menyusut ketika redaman c positif (Teschl, 2009).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi membaca data menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Penguasaan membaca data terpakai nyata dalam soal cerita ayunan taman (Bab 16) dan kajian suspensi kendaraan (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Jebakan umum pada membaca data: menghilangkan tanda minus pada gaya pemulih −kx sehingga solusi menjadi tumbuh eksponensial.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan menyelesaikan pada bahasan kajian kasus suspensi kendaraan secara tepat dan terukur (unit 18.2).</p>
  <h4>Poin bahasan</h4><p>Uraian mengupas prinsip menyelesaikan dalam konteks kajian kasus suspensi kendaraan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pemulih Hooke F_s = −kx dan gaya redam viskos F_d = −cx′ pada menyelesaikan selalu bekerja melawan arah simpangan atau kecepatan dalam kajian kasus suspensi kendaraan (Boyce et al., 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak menyelesaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.2: Pendulum linear panjang L = 0,98 m dengan g = 9,8 m/s² memiliki ω₀ = √(g/L) = √10 ≈ 3,1623 rad/s dan periode T₀ ≈ 1,9869 s (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Sistem getaran banyak derajat kebebasan berbasis matriks modal hanya dibahas pada buku lanjutan terpisah.</p>
  <h4>Keterkaitan</h4><p>Pemahaman menyelesaikan memperkuat fondasi Bab 17 dan menyiapkan langkah pemodelan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan sering terjadi di menyelesaikan ketika memakai rumus T = 2π√(L/g) untuk simpangan awal besar 60° atau 90°.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelaah menyimpulkan pada bahasan kajian kasus suspensi kendaraan secara tepat dan terukur (unit 18.3).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip menyimpulkan dalam konteks kajian kasus suspensi kendaraan, menautkan intuisi fisis dengan ketepatan matematis (Strogatz, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi mekanik total E pada kajian menyimpulkan tersusun dari energi kinetik ½mv² dan energi potensial pegas ½kx² atau gravitasi mgL(1 − cos θ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.3: Amplitudo tunak terpaksa A(ω) = F₀ / √((k − mω²)² + c²ω²) mencapai puncak di frekuensi resonansi teredam ω_r = √(ω₀² − c²/(2m²)) bila c² kurang dari 2mk (Strogatz, 2018).</p>
  <h4>Batas Cakupan</h4><p>Redaman gesekan kering Coulomb dan pegas nonlinier Duffing lanjut berada di luar ruang lingkup dasar menyimpulkan.</p>
  <h4>Keterkaitan</h4><p>Konsep menyimpulkan langsung dimanfaatkan dalam pengisian tabel parameter getaran (Bab 12) dan latihan Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa menyimpulkan menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir menyusun laporan pada bahasan kajian kasus suspensi kendaraan secara tepat dan terukur (unit 18.4).</p>
  <h4>Poin bahasan</h4><p>Uraian menyelidiki prinsip menyusun laporan dalam konteks kajian kasus suspensi kendaraan, menautkan intuisi fisis dengan ketepatan matematis (Simmons, 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ = c/c_crit menjadi parameter takberdimensi kunci untuk mengelompokkan jenis respons menyusun laporan di kajian kasus suspensi kendaraan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai maksimum fungsi transfer amplitudo dengan menurunkan penyebut terhadap ω² saat menyelidiki puncak menyusun laporan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.4: Substitusi v = x′ mengubah m x″ + c x′ + k x = 0 menjadi sistem orde satu x′ = v dan v′ = −(k/m)x − (c/m)v (Simmons, 2017).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan suspensi menyusun laporan menyederhanakan bodi kendaraan menjadi model seperempat mobil satu derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Struktur menyusun laporan melanjutkan penerapan metode karakteristik orde dua yang telah dipelajari pada rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim di menyusun laporan ialah mencampur satuan berat (newton) dengan massa (kilogram) saat menghitung ω₀ = √(k/m).</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi mencatat hasil pada bahasan kajian kasus suspensi kendaraan secara tepat dan terukur (unit 18.5).</p>
  <h4>Poin bahasan</h4><p>Uraian membandingkan prinsip mencatat hasil dalam konteks kajian kasus suspensi kendaraan, menautkan intuisi fisis dengan ketepatan matematis (Boyce et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi pendulum mencatat hasil mengganti fungsi nonlinier sin θ dengan suku pertama deret Taylor θ untuk menjaga keabsahan simpangan kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi deret periode T = T₀ (1 + ¼ sin²(θ₀/2) + (9/64) sin⁴(θ₀/2) + ...) bila simpangan awal mencatat hasil melampaui batas sudut kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus uji 18.5: Menguji simpangan awal x(0) = 0,2 m dan x′(0) = 0 pada x″ + 16x = 0 menghasilkan x(t) = 0,2 cos(4t) dengan energi total konstan (Boyce et al., 2017).</p>
  <h4>Batas Cakupan</h4><p>Analisis mencatat hasil membatasi gaya luar pada bentuk harmonik tunggal atau superposisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Kajian mencatat hasil memperjelas hubungan antara energi mekanik (Bab 11) dan laju peluruhan respons teredam (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Melupakan sudut fasa awal δ pada respons getaran terpaksa mencatat hasil menyebabkan nilai simpangan awal tidak cocok.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Perko, L. (2001). <em>Differential Equations and Dynamical Systems</em> (Edisi ke-3). New York: Springer.</li>
<li>Simmons, G. F. (2017). <em>Differential Equations with Applications and Historical Notes</em> (Edisi ke-3). Boca Raton, FL: CRC Press.</li>
<li>Strogatz, S. H. (2018). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
<li>Teschl, G. (2009). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society.</li>
</ul>
