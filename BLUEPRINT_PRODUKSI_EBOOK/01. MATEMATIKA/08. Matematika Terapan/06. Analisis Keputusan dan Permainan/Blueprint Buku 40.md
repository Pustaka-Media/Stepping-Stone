<h1>Strategi Campuran: Maximin dan Minimax</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Buku 40 membahas strategi campuran beserta prinsip maximin-minimax, reduksi dominasi, solusi aljabar 2×2, metode grafik 2×n dan m×2, formulasi Program Linear (LP) serta dualitasnya, Teorema Minimax von Neumann, analisis sensitivitas, dan permainan fiktif pada permainan dua orang nol-jumlah atau jumlah-konstan. Konsep dasar permainan dan titik pelana strategi murni menjadi milik Buku 39; keputusan di bawah risiko menjadi milik Buku 37; pohon keputusan menjadi milik Buku 38.</p>

<h3>Daftar Pustaka Utama</h3>
<ul>
  <li><strong>Hillier, F. S., &amp; Lieberman, G. J. (2021).</strong> <em>Introduction to Operations Research</em> (Ed. 11). McGraw-Hill Education. ISBN 978-1-259-87299-0. (Bab 14: Teori Permainan, §14.3–§14.6: strategi campuran, solusi grafik, formulasi LP, dan perluasan).</li>
  <li><strong>Osborne, M. J. (2004).</strong> <em>An Introduction to Game Theory</em>. Oxford University Press. ISBN 978-0-19-512895-6. (Bab 1 §1.1; Bab 2 §2.4, §2.9; Bab 4 §4.1–§4.12: ekuilibrium strategi campuran, teorema dukungan, permainan fiktif, dan sifat minimax).</li>
  <li><strong>Tadelis, S. (2013).</strong> <em>Game Theory: An Introduction</em>. Princeton University Press. ISBN 978-0-691-12908-2. (Bab 2 §2.2; Bab 3 §3.1–§3.3; Bab 4 §4.1–§4.3: bentuk normal, dominasi ketat berulang, dan respons terbaik).</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan strategi campuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun alasan mengapa pemain dalam permainan dua orang nol-jumlah tanpa titik pelana harus mengacak tindakan. Pembahasan bergerak dari batas strategi murni, contoh Matching Pennies, konsep distribusi peluang pada strategi, hingga syarat independensi acakan.</p>

  <details>
  <summary><h3>A. Keterbatasan strategi murni tanpa titik pelana</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan suatu matriks bayaran tidak memiliki titik pelana dan menjelaskan mengapa keputusan deterministik menjadi rentan dieksploitasi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan nilai maximin dan minimax; kesenjangan antara batas bawah baris dan batas atas kolom; mengapa informasi niat pemain merugikan jika aksi dipilih pasti.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik pelana ada jika max_i min_j a_{ij} = min_j max_i a_{ij}. Jika max_i min_j a_{ij} lebih kecil dari min_j max_i a_{ij}, tidak ada ekuilibrium strategi murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung minimum tiap baris (nilai keamanan baris) dan maksimum tiap kolom (batas kerugian kolom). Jika maximin tidak sama dengan minimax, permainan memerlukan strategi campuran. Rujukan: Tadelis (2013) Bab 3 §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks A1 = [[3, -1], [-2, 4]], minimum baris adalah [-1, -2] sehingga maximin = -1; maksimum kolom adalah [3, 4] sehingga minimax = 3. Karena -1 lebih kecil dari 3, tidak ada titik pelana. Latihan: cek titik pelana pada [[2, 4], [1, 3]].</p>
  <h4>Batas Cakupan</h4><p>Pengenalan matriks bayaran dan ekuilibrium strategi murni dibahas rinci di Buku 39; subbab ini hanya mendiagnosis kebutuhan strategi campuran.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk langsung menuju definisi distribusi peluang strategi pada Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengira sel terkecil pada matriks selalu merupakan titik pelana tanpa membandingkan maximin dengan minimax.</p>
  </details>

  <details>
  <summary><h3>B. Memilih acak dengan peluang</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan strategi campuran sebagai vektor distribusi peluang atas himpunan strategi murni tiap pemain.</p>
  <h4>Poin bahasan</h4><p>Definisi simpleks peluang Δ(S_i); interpretasi frekuensi jangka panjang dan kepercayaan lawan; syarat non-negatif serta jumlah peluang sama dengan satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pemain baris dengan m strategi murni, p = (p_1, ..., p_m) dengan p_i ≥ 0 dan Σ p_i = 1. Untuk pemain kolom dengan n strategi murni, q = (q_1, ..., q_n) dengan q_j ≥ 0 dan Σ q_j = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan dukungan strategi (<em>support</em>) sebagai supp(p) = {i : p_i ≥ 0 dan p_i tidak nol}. Pastikan setiap komponen p dan q berada di interval [0, 1] dan dijumlahkan tepat 1. Rujukan: Osborne (2004) Bab 4 §4.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam dua aksi {Atas, Bawah}, vektor p = (0,6, 0,4) adalah strategi campuran valid (0,6 + 0,4 = 1), sedangkan p = (0,7, 0,5) tidak valid. Latihan: periksa apakah q = (0,2, 0,5, 0,3) berada di simpleks Δ_3.</p>
  <h4>Batas Cakupan</h4><p>Teori probabilitas dan distribusi diskrit diasumsikan telah dipahami dari cabang Probabilitas; fokus di sini adalah pemodelan keputusan strategis.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1A dan menjadi fondasi penghitungan nilai harapan bayaran pada Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Menulis komponen peluang negatif atau lupa membatasi jumlah seluruh komponen agar tepat sama dengan 1.</p>
  </details>

  <details>
  <summary><h3>C. Contoh klasik Matching Pennies</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis permainan dua orang nol-jumlah simetris paling sederhana dan melihat mengapa p* = q* = (0,5, 0,5) merupakan satu-satunya keseimbangan.</p>
  <h4>Poin bahasan</h4><p>Struktur bayaran Matching Pennies; ketidakstabilan pemilihan deterministik; konsep ketidakpedulian (<em>indifference</em>) melalui pengacakan adil.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks bayaran MP = [[1, -1], [-1, 1]], di mana pemain baris menang +1 jika sisi koin cocok dan kalah -1 jika berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji semua empat pasangan strategi murni: tidak satu pun pasangan stabil karena salah satu pemain selalu dapat membalik pilihan untuk menaikkan bayaran dari -1 ke +1. Rujukan: Osborne (2004) Bab 2 §2.4 & Bab 4 §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pemain baris memakai p = (0,5, 0,5), nilai harapan pemain kolom untuk Kepala adalah 0,5(1) + 0,5(-1) = 0 dan untuk Ekor adalah 0,5(-1) + 0,5(1) = 0, sehingga nilai permainan v = 0. Latihan: ubah MP menjadi 2×2 dengan taruhan +2 jika Kepala cocok.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas permainan kerja sama seperti Dilema Tahanan yang berada di luar cakupan permainan nol-jumlah Buku 40.</p>
  <h4>Keterkaitan</h4><p>Contoh referensi paling ringkas yang kelak diperluas ke 3×3 (Rock-Paper-Scissors) pada Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pemain boleh menebak pola acakan lawan hanya dari dua putaran pertama yang sama.</p>
  </details>

  <details>
  <summary><h3>D. Perluasan ke Rock-Paper-Scissors</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa keseimbangan strategi campuran pada permainan simetris tiga aksi.</p>
  <h4>Poin bahasan</h4><p>Matriks 3×3 siklis nol-jumlah; simetri penuh antar aksi; verifikasi bahwa distribusi seragam membuat lawan tak acuh terhadap ketiga aksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks RPS = [[0, -1, 1], [1, 0, -1], [-1, 1, 0]], dengan baris Batu, Kertas, Gunting dan nilai harapan seragam v = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi p* = (1/3, 1/3, 1/3) ke dalam p*^T · RPS dan periksa apakah setiap komponen bernilai identik 0. Rujukan: Tadelis (2013) Bab 3 §3.2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p* = (1/3, 1/3, 1/3), bayaran harapan terhadap Batu adalah (0 + 1 - 1)/3 = 0, Kertas = 0, Gunting = 0. Jika pemain baris melenceng ke (0,5, 0,5, 0), pemain kolom dapat memilih Kertas untuk menang +0,5 - 0 = +0,5 per putaran. Latihan: hitung respons terbaik terhadap p = (0,6, 0,2, 0,2).</p>
  <h4>Batas Cakupan</h4><p>Permainan berulang lintas waktu dan hukuman historis bukan bagian buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1C dan menyiapkan intuisi keseimbangan non-simetris pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua permainan 3×3 memiliki keseimbangan campuran seragam (1/3, 1/3, 1/3).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan independensi pengacakan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa mekanisme pengacakan kedua pemain harus independen dan tidak dapat diprediksi.</p>
  <h4>Poin bahasan</h4><p>Pelanggaran independensi (bocornya niat acakan); perbedaan korelasi acakan dengan strategi campuran independen; pemeriksaan kewajaran bayaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang gabungan sel (i, j) dalam strategi campuran independen adalah P(i, j) = p_i · q_j, bukan distribusi bersama berkorelasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa Σ_i Σ_j p_i q_j = 1 dan tidak ada ketergantungan urutan dari putaran sebelumnya. Rujukan: Osborne (2004) Bab 4 §4.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Matching Pennies, bila kedua pemain memakai (0,5, 0,5) secara independen, setiap sel memiliki peluang 0,25 sehingga E[u] = 0,25(1 - 1 - 1 + 1) = 0. Jika lawan tahu pemain baris menyalin putaran sebelumnya, pemain baris bisa dieksploitasi dengan bayaran -1. Latihan: hitung peluang gabungan p = (0,6, 0,4) dan q = (0,5, 0,5).</p>
  <h4>Batas Cakupan</h4><p>Ekuilibrium berkorelasi (<em>correlated equilibrium</em>) tidak dibahas dalam cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep strategi campuran dengan fungsi nilai harapan bimatriks pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pola bergantian deterministik (Atas, Bawah, Atas, Bawah) dan menganggapnya setara dengan p = (0,5, 0,5).</p>
  </details>

  <details>
  <summary><h3>F. Menyimpulkan kerangka kerja Buku 40</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan empat metode solusi strategi campuran yang akan dipelajari di sepanjang buku.</p>
  <h4>Poin bahasan</h4><p>Peta jalan solusi: aljabar 2×2, reduksi dominasi, grafik 2×n atau m×2, dan program linear (LP) untuk matriks umum m×n.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi nilai permainan v, strategi optimal baris p*, dan strategi optimal kolom q* untuk permainan matriks A ∈ R^{m×n}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode paling ringkas sesuai dimensi matriks: dominasi terlebih dahulu, lalu rumus 2×2, grafik bila satu dimensi sama dengan 2, atau LP untuk m, n ≥ 3. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.3–§14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemetaan: A1 (2×2) cukup diselesaikan dengan aljabar eksak (v = 1), B (2×3) cocok dengan grafik (v = 1), C (3×3) tereduksi dominasi menjadi 2×2 (v = 10/3), sedangkan M (3×3) tak tereduksi memerlukan LP (v = 0,5435). Latihan: tentukan metode tercepat untuk matriks 4×2 tanpa titik pelana.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas cakupan terhadap Buku 37 (keputusan di bawah risiko), Buku 38 (pohon keputusan), dan Buku 39 (strategi murni).</p>
  <h4>Keterkaitan</h4><p>Menjadi kompas utama bagi Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung memformulasikan LP besar sebelum mencoba reduksi dominasi sederhana.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Nilai harapan bayaran dan prinsip maximin-minimax</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan fungsi bayaran harapan E(p, q) = p^T A q dan merumuskan prinsip keamanan maximin serta minimax pada ruang strategi campuran.</p>

  <details>
  <summary><h3>A. Fungsi bayaran harapan E(p, q)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai harapan bayaran pemain baris untuk sebarang pasangan strategi campuran (p, q).</p>
  <h4>Poin bahasan</h4><p>Bentuk bilinear E(p, q) = p^T A q; penjumlahan ganda berbobot peluang sel; interpretasi rata-rata jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>E(p, q) = Σ_{i=1}^m Σ_{j=1}^n p_i a_{ij} q_j = p^T A q, dengan p ∈ Δ_m dan q ∈ Δ_n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung lebih dulu vektor bayaran kolom p^T A, lalu kalikan titik dengan q (atau hitung A q lebih dulu lalu kalikan dengan p^T). Rujukan: Osborne (2004) Bab 4 §4.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]], untuk p = (0,6, 0,4) dan q = (0,5, 0,5): p^T A = [1,0, 1,0], sehingga E(p, q) = 1,0(0,5) + 1,0(0,5) = 1,0. Latihan: hitung E(p, q) bila p = (0,5, 0,5) dan q = (0,2, 0,8).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas utilitas nonlinier von Neumann-Morgenstern terhadap risiko; fokus pada bayaran ekspektasi linear.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengukuran keamanan baris (Bab 2B) dan batas kerugian kolom (Bab 2C).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan perkalian matriks A q dengan q^T A pada permainan yang tidak simetris.</p>
  </details>

  <details>
  <summary><h3>B. Nilai keamanan baris (maximin campuran)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan tingkat keamanan pemain baris sebagai nilai minimum terhadap seluruh respons murni kolom.</p>
  <h4>Poin bahasan</h4><p>Fungsi keamanan v_baris(p) = min_j (p^T A)_j; mengapa minimisasi atas strategi campuran kolom sama dengan atas strategi murni kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>v_L = max_{p ∈ Δ_m} min_{j ∈ {1..n}} Σ_i p_i a_{ij}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiap komponen vektor p^T A; ambil nilai terkecilnya sebagai jaminan terendah pemain baris untuk strategi p tersebut. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]], jika p = (0,5, 0,5), maka p^T A = [0,5, 1,5] sehingga jaminan terendahnya 0,5. Jika p = (0,6, 0,4), jaminannya naik ke 1,0. Latihan: hitung jaminan terendah untuk p = (0,8, 0,2).</p>
  <h4>Batas Cakupan</h4><p>Maksimisasi keamanan dalam strategi murni sudah dibahas di Buku 39.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan batas kerugian kolom pada Bab 2C untuk membuktikan ketaksamaan minimax lemah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jaminan terendah pemain baris adalah rata-rata dari kolom-kolom p^T A, bukan nilai minimumnya.</p>
  </details>

  <details>
  <summary><h3>C. Batas kerugian kolom (minimax campuran)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan batas atas kerugian maksimum pemain kolom pada ruang strategi campuran.</p>
  <h4>Poin bahasan</h4><p>Fungsi kerugian v_kolom(q) = max_i (A q)_i; interpretasi pemain kolom sebagai peminimum kerugian.</p>
  <h4>Definisi &amp; notasi</h4><p>v_U = min_{q ∈ Δ_n} max_{i ∈ {1..m}} Σ_j a_{ij} q_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung vektor A q untuk q tertentu; nilai komponen terbesar adalah kerugian terburuk yang mungkin dihadapi pemain kolom. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]], untuk q = (0,2, 0,8), A q = [-0,2, 2,8]^T sehingga kerugian maksimumnya 2,8. Untuk q* = (0,5, 0,5), A q* = [1,0, 1,0]^T sehingga kerugian maksimum turun menjadi 1,0. Latihan: hitung batas kerugian untuk q = (0,7, 0,3).</p>
  <h4>Batas Cakupan</h4><p>Persamaan dual LP untuk mencari q* secara umum akan diturunkan pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan dual dari Bab 2B dalam perumusan ketaksamaan minimax lemah (Bab 2D).</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai minimum dari A q untuk pemain kolom padahal pemain kolom berupaya meminimalkan maksimum kerugian.</p>
  </details>

  <details>
  <summary><h3>D. Ketaksamaan minimax lemah</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa nilai maximin campuran tidak pernah melebihi nilai minimax campuran pada sebarang matriks berhingga.</p>
  <h4>Poin bahasan</h4><p>Hubungan v_L ≤ v_U untuk semua matriks A; bukti dua baris melalui E(p, q); implikasi praktis batas atas dan bawah nilai permainan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap p ∈ Δ_m dan q ∈ Δ_n: min_j (p^T A)_j ≤ p^T A q ≤ max_i (A q)_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil maksimum atas p di ruas kiri dan minimum atas q di ruas kanan untuk memperoleh max_p min_q E(p, q) ≤ min_q max_p E(p, q). Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]], strategi murni memberi -1 ≤ v ≤ 3. Strategi campuran percobaan p = (0,5, 0,5) dan q = (0,2, 0,8) mempersempit batas menjadi 0,5 ≤ v ≤ 2,8, sebelum bertemu tepat di v = 1,0. Latihan: persempit batas B = [[1, 3, -1], [4, 0, 2]] dengan p = (0,5, 0,5) dan q = (0, 0,5, 0,5).</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh teorema minimax kuat (kesamaan v_L = v_U) ditempatkan terpisah pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memverifikasi keoptimalan solusi kandidat pada metode aljabar, grafik, dan LP.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan v_L = v_U hanya berlaku apabila kedua pemain menggunakan strategi murni.</p>
  </details>

  <details>
  <summary><h3>E. Varians bayaran di sekitar nilai permainan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan nilai harapan v dengan volatilitas bayaran aktual dalam satu putaran tunggal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan rata-rata jangka panjang dan simpangan baku per putaran; mengapa strategi optimal masih mungkin kalah di satu ronde.</p>
  <h4>Definisi &amp; notasi</h4><p>Var(u) = Σ_i Σ_j p_i q_j (a_{ij} - v)^2 dan SD(u) = √Var(u).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi seluruh empat atau lebih nilai sel, kurangi v, kuadratkan, lalu bobotkan dengan p_i q_j. Rujukan: Tadelis (2013) Bab 2 §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 di keseimbangan p* = (0,6, 0,4), q* = (0,5, 0,5), v = 1: peluang sel masing-masing [0,3, 0,3, 0,2, 0,2] untuk bayaran [3, -1, -2, 4]. Var(u) = 0,3(4) + 0,3(4) + 0,2(9) + 0,2(9) = 6,0000 dan SD(u) = 2,4495. Latihan: hitung simpangan baku pada Matching Pennies.</p>
  <h4>Batas Cakupan</h4><p>Kriteria pemilihan berbasis utilitas risiko-aversi bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca menafsirkan risiko praktis pada studi kasus tendangan penalti (Bab 16) dan bisnis (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai permainan v = 1 berarti pemain baris menerima tepat 1 pada setiap putaran tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Reduksi matriks dengan dominasi strategi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penghapusan strategi yang jelas lebih buruk (dominasi ketat, lemah, dan dominasi oleh strategi campuran) untuk menyederhanakan dimensi matriks sebelum solusi dihitung.</p>

  <details>
  <summary><h3>A. Dominasi ketat strategi murni</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi dan menghapus baris atau kolom yang didominasi ketat tanpa mengubah himpunan ekuilibrium.</p>
  <h4>Poin bahasan</h4><p>Definisi dominasi ketat untuk pemain baris dan kolom; urutan penghapusan; pelestarian nilai permainan.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris r didominasi ketat oleh baris s jika a_{rj} lebih kecil dari a_{sj} untuk semua j. Kolom c didominasi ketat oleh kolom d jika a_{ic} lebih besar dari a_{id} untuk semua i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap pasang baris (hapus baris lebih kecil) dan setiap pasang kolom (hapus kolom lebih besar). Ulangi hingga tidak ada lagi dominasi ketat. Rujukan: Tadelis (2013) Bab 4 §4.1–§4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C = [[6, 0, 2], [2, 5, 3], [1, 3, 2]], baris 3 = [1, 3, 2] lebih kecil dari baris 2 = [2, 5, 3] di semua kolom sehingga baris 3 dihapus. Matriks menyusut menjadi 2×3: [[6, 0, 2], [2, 5, 3]]. Latihan: cek apakah ada dominasi ketat pada B = [[1, 3, -1], [4, 0, 2]].</p>
  <h4>Batas Cakupan</h4><p>Teorema eliminasi berulang umum pada permainan bukan nol-jumlah dibahas di buku teori permainan lanjut.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi dominasi oleh strategi campuran pada Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kolom yang lebih kecil padahal pemain kolom meminimalkan nilai matriks.</p>
  </details>

  <details>
  <summary><h3>B. Dominasi lemah dan kehati-hatian solusi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan dominasi lemah dari dominasi ketat serta memahami dampaknya terhadap keunikan solusi.</p>
  <h4>Poin bahasan</h4><p>Definisi ketidaksamaan non-ketat (≤ atau ≥); mengapa eliminasi dominasi lemah tidak mengubah nilai permainan nol-jumlah tetapi dapat menghilangkan sebagian ekuilibrium alternatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris r didominasi lemah oleh s jika a_{rj} ≤ a_{sj} untuk semua j dan ketaksamaan ketat berlaku pada sedikitnya satu kolom.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat lebih dulu jika sebuah strategi hanya didominasi lemah; lakukan eliminasi dengan catatan eksplisit bahwa solusi optimal alternatif mungkin tidak ditampilkan. Rujukan: Osborne (2004) Bab 2 §2.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks [[2, 4], [2, 1]], baris 2 didominasi lemah oleh baris 1 (2 = 2 dan 1 lebih kecil dari 4). Keduanya tetap aman jika pemain kolom hanya memilih kolom 1, sehingga perlu hati-hati bila ada titik pelana ganda. Latihan: beri contoh matriks 2×3 di mana urutan eliminasi dominasi lemah memengaruhi dukungan solusi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyempurnaan ekuilibrium (<em>trembling-hand perfection</em>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3A sebelum melangkah ke dominasi campuran yang lebih kuat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap eliminasi berulang dominasi lemah selalu menghasilkan himpunan ekuilibrium yang identik persis.</p>
  </details>

  <details>
  <summary><h3>C. Dominasi oleh kombinasi cembung (strategi campuran)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi strategi murni yang didominasi oleh rata-rata berbobot dua strategi murni lainnya.</p>
  <h4>Poin bahasan</h4><p>Mengapa strategi yang tidak kalah terhadap satu strategi murni tunggal masih bisa kalah terhadap campuran λ·s_1 + (1-λ)·s_2.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom c didominasi ketat oleh campuran kolom d dan e jika terdapat λ ∈ (0, 1) sehingga a_{ic} lebih besar dari λ a_{id} + (1 - λ) a_{ie} untuk semua baris i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk ketaksamaan linear untuk λ ∈ (0, 1) dari setiap baris; jika irisan interval λ tidak kosong, kolom c boleh dihapus. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Lanjutan matriks C tereduksi [[6, 0, 2], [2, 5, 3]]: uji λ = 0,5 pada kolom 1 dan 2: 0,5[6, 2] + 0,5[0, 5] = [3,0, 3,5]^T. Karena 3,0 lebih besar dari 2 dan 3,5 lebih besar dari 3, kolom 3 didominasi ketat dan dihapus! Latihan: cari rentang λ yang membuktikan dominasi kolom 3 tersebut.</p>
  <h4>Batas Cakupan</h4><p>Deteksi dominasi campuran umum pada m, n besar ditangani secara otomatis oleh program linear pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan reduksi Bab 3A dengan penyederhanaan grafik 2×n pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa dominasi antar satu baris melawan satu baris lain dan melewatkan rata-rata berbobot.</p>
  </details>

  <details>
  <summary><h3>D. Alur reduksi iteratif matriks 3×3 ke 2×2</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan eliminasi ketat dan dominasi campuran untuk menyelesaikan matriks 3×3 hingga tuntas.</p>
  <h4>Poin bahasan</h4><p>Langkah bolak-balik baris-kolom; pemulihan probabilitas 0 untuk strategi terhapus pada vektor solusi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika baris r atau kolom c terhapus karena dominasi ketat, maka dalam setiap keseimbangan berlaku p*_r = 0 atau q*_c = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan eliminasi berulang, selesaikan submatriks 2×2 sisa, lalu sisipkan kembali angka nol di indeks strategi yang terhapus dan verifikasi seluruh ketaksamaan pada matriks asal. Rujukan: Tadelis (2013) Bab 4 §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Bab 3A dan 3C, matriks C menyusut ke [[6, 0], [2, 5]]. Solusi 2×2 memberi p_1 = 1/3, p_2 = 2/3, q_1 = 5/9, q_2 = 4/9, v = 10/3. Vektor penuh pada C adalah p* = (1/3, 2/3, 0), q* = (5/9, 4/9, 0). Cek C q* = [3,3333, 3,3333, 1,8889]^T (tidak ada baris melampaui 3,3333!). Latihan: cek p*^T C.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma pemangkasan simpul permainan berurutan (<em>backward induction</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan praktis dari Bab 3 ke rumus aljabar 2×2 pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi vektor solusi pada baris atau kolom yang sudah dihapus di matriks awal.</p>
  </details>

  <details>
  <summary><h3>E. Kapan matriks tidak dapat direduksi lagi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali matriks inti yang bebas dari semua dominasi sehingga wajib diselesaikan dengan grafik atau LP.</p>
  <h4>Poin bahasan</h4><p>Ciri matriks tak tereduksi; contoh M = [[3, -2, 1], [-1, 4, -2], [0, -1, 3]]; strategi transisi ke metode LP.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks A disebut tereduksi minimal jika tidak ada baris atau kolom yang didominasi oleh strategi murni maupun campuran strategi lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika setelah uji dominasi baris-kolom matriks masih berukuran 2×n atau m×2, pindah ke metode grafik (Bab 6–7). Jika kedua dimensi ≥ 3, pindah ke LP (Bab 9). Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M = [[3, -2, 1], [-1, 4, -2], [0, -1, 3]], tiap baris memiliki nilai tertinggi atau kompetitif di kolom berbeda, dan tidak ada dominasi campuran sederhana. Solusi penuhnya memerlukan LP (dibahas di Bab 9–10) dengan v = 0,5435. Latihan: buktikan tidak ada baris pada M yang didominasi ketat.</p>
  <h4>Batas Cakupan</h4><p>Matriks 4×4 ke atas tidak diselesaikan secara manual di sini.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca secara sadar menuju Bab 4 (2×2), Bab 6 (grafik), dan Bab 9 (LP).</p>
  <h4>Kesalahan umum</h4><p>Membuang waktu mencari dominasi yang tidak ada ketika metode LP langsung menyelesaikan masalah secara sistematis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Metode aljabar dan ketidakpedulian untuk permainan 2×2</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus tertutup strategi campuran optimal dan nilai permainan untuk setiap matriks 2×2 tanpa titik pelana melalui prinsip ketidakpedulian (indifference).</p>

  <details>
  <summary><h3>A. Prinsip ketidakpedulian pemain lawan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami mengapa strategi optimal pemain baris dipilih justru untuk membuat pemain kolom tidak peduli antara kolom 1 dan kolom 2.</p>
  <h4>Poin bahasan</h4><p>Persamaan kesetaraan bayaran harapan; paradoks intuisi (memilih peluang sendiri berdasarkan angka milik lawan); syarat dukungan penuh pada 2×2 tanpa pelana.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk A = [[a, b], [c, d]], p* menyamakan a p + c (1 - p) = b p + d (1 - p); q* menyamakan a q + b (1 - q) = c q + d (1 - q).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan lebih dahulu tidak ada titik pelana sehingga p, q ∈ (0, 1) interior. Selesaikan kedua persamaan linear satu peubah secara terpisah. Rujukan: Osborne (2004) Bab 4 §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]], pemain baris menyamakan kolom 1 dan 2: 3p - 2(1 - p) = -p + 4(1 - p), yakni 5p - 2 = 4 - 5p sehingga 10p = 6 dan p = 0,6. Latihan: tuliskan persamaan untuk q* pada A1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup permainan bimatriks non-nol-jumlah (di mana pemain menyamakan bayaran lawan yang berasal dari matriks B berbeda).</p>
  <h4>Keterkaitan</h4><p>Dasar penurunan rumus tertutup pada Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan bayaran baris 1 dan baris 2 untuk mencari p alih-alih untuk mencari q.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan rumus tertutup 2×2</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memakai rumus eksplisit p*, q*, dan v untuk sebarang matriks 2×2 tanpa titik pelana.</p>
  <h4>Poin bahasan</h4><p>Penyebut bersama D = a - b - c + d; bukti D tidak sama dengan 0 ketika tidak ada titik pelana; verifikasi v = E(p*, q*).</p>
  <h4>Definisi &amp; notasi</h4><p>p* = (d - c) / (a - b - c + d), q* = (d - b) / (a - b - c + d), dan v = (ad - bc) / (a - b - c + d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung D = a - b - c + d lebih dahulu, lalu substitusi ke rumus p*, q*, dan v. Pastikan 0 lebih kecil dari p* lebih kecil dari 1 dan 0 lebih kecil dari q* lebih kecil dari 1. Rujukan: Osborne (2004) Bab 4 §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]]: D = 3 - (-1) - (-2) + 4 = 10. Maka p* = (4 - (-2))/10 = 6/10 = 0,6; q* = (4 - (-1))/10 = 5/10 = 0,5; v = (12 - 2)/10 = 1,0. Latihan: gunakan rumus tertutup untuk C_red = [[6, 0], [2, 5]].</p>
  <h4>Batas Cakupan</h4><p>Rumus ini tidak sah apabila terdapat titik pelana (mis. p* atau q* keluar dari interval [0, 1]).</p>
  <h4>Keterkaitan</h4><p>Diperiksa keselarasan dengan metode selisih mutlak (oddment) pada Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada pembilang (d - c) atau keliru menukar b dan c antara rumus p* dan q*.</p>
  </details>

  <details>
  <summary><h3>C. Metode pintas selisih baris dan kolom (oddment)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung p*, q*, dan v dengan cepat memakai metode selisih mutlak baris dan kolom.</p>
  <h4>Poin bahasan</h4><p>Kaitan selisih |a - b|, |c - d| dengan peluang p*; pengecekan wajib keberadaan titik pelana sebelum memakai metode pintas.</p>
  <h4>Definisi &amp; notasi</h4><p>o_1 = |c - d|, o_2 = |a - b| sehingga p* = (o_1, o_2) / (o_1 + o_2). Serupa untuk kolom: k_1 = |b - d|, k_2 = |a - c| sehingga q* = (k_1, k_2) / (k_1 + k_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih baris lalu tukar posisinya sebagai bobot peluang baris; hitung selisih kolom lalu tukar posisinya sebagai bobot peluang kolom. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]]: |c - d| = |-2 - 4| = 6 dan |a - b| = |3 - (-1)| = 4, sehingga p* = (6/10, 4/10) = (0,6, 0,4). Untuk kolom: |b - d| = |-1 - 4| = 5 dan |a - c| = |3 - (-2)| = 5, sehingga q* = (0,5, 0,5). Latihan: terapkan metode oddment pada C_red = [[6, 0], [2, 5]].</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku sah pada matriks 2×2 tanpa titik pelana; tidak berlaku pada 3×3.</p>
  <h4>Keterkaitan</h4><p>Alternatif cepat bagi Bab 4B untuk ujian atau perhitungan lapangan tanpa kalkulator matriks.</p>
  <h4>Kesalahan umum</h4><p>Lupa menukar posisi selisih (oddment) antara baris 1 dan baris 2 sehingga nilai permainan meleset.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi wajib silang pada p*^T A dan A q*</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi solusi 2×2 tanpa bergantung pada hafalan rumus.</p>
  <h4>Poin bahasan</h4><p>Pengujian p*^T A = [v, v] dan A q* = [v, v]^T; deteksi cepat bila salah tanda atau salah bagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan (p*, q*) adalah ekuilibrium strategi campuran optimal 2×2 jika dan hanya jika p*^T A = [v, v] dan A q* = [v, v]^T dengan v sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan vektor baris p* dengan tiap kolom A, lalu kalikan A dengan vektor kolom q*. Semua empat angka harus tepat sama dengan v. Rujukan: Tadelis (2013) Bab 4 §4.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 dengan p* = (0,6, 0,4), q* = (0,5, 0,5): p*^T A = [0,6(3)+0,4(-2), 0,6(-1)+0,4(4)] = [1,0, 1,0]; A q* = [3(0,5)-1(0,5), -2(0,5)+4(0,5)]^T = [1,0, 1,0]^T. Semua sama dengan v = 1,0! Latihan: verifikasi C_red = [[6, 0], [2, 5]] dengan p* = (1/3, 2/3) dan q* = (5/9, 4/9).</p>
  <h4>Batas Cakupan</h4><p>Untuk matriks umum m×n, syarat kesamaan berubah menjadi ketaksamaan (≤ dan ≥) terhadap v.</p>
  <h4>Keterkaitan</h4><p>Menjamin tidak ada galat aritmetika pada Bab 4B dan 4C sebelum melangkah ke Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada jawaban rumus tertutup tanpa menguji ulang perkalian matriks.</p>
  </details>

  <details>
  <summary><h3>E. Bahaya memakai rumus 2×2 pada permainan bertitik pelana</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala numerik saat rumus 2×2 dipaksakan pada matriks yang sebenarnya memiliki titik pelana.</p>
  <h4>Poin bahasan</h4><p>Gejala peluang negatif atau lebih besar dari 1; gejala penyebut D = 0; kewajiban uji maximin-minimax di langkah pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p* di luar [0, 1] atau q* di luar [0, 1], maka permainan pasti memiliki titik pelana strategi murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu mulai dari uji maximin vs minimax. Jika muncul titik pelana, segera pilih pasangan strategi murni tersebut dan batalkan rumus 2×2. Rujukan: Osborne (2004) Bab 4 §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [[4, 2], [1, 3]], maximin = 2 (baris 1) dan minimax = 2 (kolom 1)? Tunggu, cek kolom: max kolom 1 = 4, max kolom 2 = 3, sehingga minimax = 3; tidak ada titik pelana, D = 4-2-1+3 = 4, p* = 0,5, q* = 0,25. Namun pada [[5, 3], [2, 1]], maximin = 3 = minimax = 3; rumus 2×2 memberi D = 5-3-2+1 = 1 dan p* = (1-2)/1 = -1 (tidak valid!). Latihan: cari pasangan titik pelana pada [[5, 3], [2, 1]].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus batas khusus permainan degenerasi tak terhitung.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi 2×2 dan membuka bahasan permainan jumlah-konstan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada p* dan melaporkannya sebagai solusi probabilitas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Invariansi transformasi dan permainan jumlah-konstan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana permainan jumlah-konstan (constant-sum) diubah menjadi nol-jumlah dan sifat invariansi strategi optimal terhadap geseran serta penskalaan positif matriks.</p>

  <details>
  <summary><h3>A. Konversi permainan jumlah-konstan ke nol-jumlah</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi matriks jumlah-konstan (jumlah bayaran dua pemain selalu c) menjadi masalah nol-jumlah baku.</p>
  <h4>Poin bahasan</h4><p>Definisi u_1 + u_2 = c; pengurangan konstanta c atau c/2; hubungan nilai permainan jumlah-konstan dengan versi nol-jumlahnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika u_1(i, j) + u_2(i, j) = c untuk semua (i, j), maka u_1 dan u_2 berbagi kepentingan yang berlawanan persis dengan pergeseran konstanta c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks A berdasarkan bayaran pemain 1 saja (atau bayaran dikurangi c/2 agar simetris terhadap 0). Setelah menemukan v_0, nilai akhir pemain 1 adalah v_0 + c/2 dan pemain 2 adalah c/2 - v_0. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Perebutan pangsa pasar 100% antara dua merek menghasilkan jumlah-konstan c = 100. Jika matriks selisih A1 = [[3, -1], [-2, 4]] berasal dari pangsa 50 + A1, nilai v = 1 berarti pemain 1 mengamankan rata-rata 51% pangsa pasar dan pemain 2 menerima 49%. Latihan: konversi matriks pangsa [[55, 48], [46, 54]] ke bentuk nol-jumlah berpusat di 0.</p>
  <h4>Batas Cakupan</h4><p>Permainan jumlah-variabel (non-konstan) berada di luar cakupan Buku 40.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan seluruh teknik Bab 4–10 diterapkan langsung pada kasus kompetisi pangsa pasar.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan bayaran kedua pemain sebagai fungsi objektif saat sebenarnya keduanya saling bersaing ketat.</p>
  </details>

  <details>
  <summary><h3>B. Invariansi pergeseran aditif (A + k)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan penambahan konstanta k pada seluruh elemen matriks tanpa mengubah strategi optimal.</p>
  <h4>Poin bahasan</h4><p>Alasan matematis mengapa E(p, q) bertambah tepat k; kegunaan utama pergeseran k agar seluruh elemen positif untuk metode LP (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A' = A + k·1·1^T, maka p*' = p*, q*' = q*, dan v' = v + k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih k lebih besar dari -min_{i,j} a_{ij} sehingga semua elemen A' positif ketat; selesaikan A' untuk memperoleh (p*, q*, v'), lalu kembalikan v = v' - k. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Tambahkan k = 5 pada A1 = [[3, -1], [-2, 4]] menjadi D = [[8, 4], [3, 9]]. Solusi optimal tetap p* = (0,6, 0,4) dan q* = (0,5, 0,5), sedangkan nilai permainan bergeser menjadi v_D = 1 + 5 = 6,0. Latihan: pilih konstanta k terkecil berbentuk bilangan bulat agar matriks M = [[3, -2, 1], [-1, 4, -2], [0, -1, 3]] seluruhnya positif ketat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi nonlinier seperti logaritma pada matriks bayaran.</p>
  <h4>Keterkaitan</h4><p>Prasyarat teknis langsung bagi perumusan LP standar pada Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan konstanta k saat melaporkan nilai permainan akhir v.</p>
  </details>

  <details>
  <summary><h3>C. Invariansi penskalaan positif (αA, α lebih besar dari 0)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti satuan mata uang atau menghapus pecahan pada matriks bayaran dengan perkalian skalar positif.</p>
  <h4>Poin bahasan</h4><p>Mengapa α positif menjaga urutan preferensi dan keseimbangan; bahaya perkalian α negatif yang membalik pemain maksimum menjadi minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk α lebih besar dari 0, matriks αA memiliki strategi optimal yang sama persis dengan A dan nilai permainan αv.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan seluruh sel dengan kelipatan persekutuan terkecil (KPK) untuk menghilangkan pecahan sebelum berhitung manual, lalu bagi hasil nilai permainan dengan α. Rujukan: Osborne (2004) Bab 4 §4.12.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seluruh sel A1 dalam jutaan rupiah dikalikan α = 10 menjadi [[30, -10], [-20, 40]], strategi optimal tetap p* = (0,6, 0,4), q* = (0,5, 0,5) dan v menjadi 10 (juta rupiah). Latihan: selesaikan matriks [[0,3, -0,1], [-0,2, 0,4]] dengan terlebih dulu mengalikan 10.</p>
  <h4>Batas Cakupan</h4><p>Skala utilitas non-linear pada masalah risiko tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Membantu menjaga presisi perhitungan tangan dan numerik pada Bab 6–10.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan matriks dengan -1 lalu lupa bahwa pemain baris dan kolom bertukar peran.</p>
  </details>

  <details>
  <summary><h3>D. Penukaran peran pemain (transpose negatif -A^T)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan permainan dari sudut pandang pemain kolom dengan mengambil negatif transpos matriks.</p>
  <h4>Poin bahasan</h4><p>Hubungan simetri primal-dual; mengapa v(-A^T) = -v(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika permainan A memiliki solusi (p*, q*, v), maka permainan B = -A^T memiliki solusi (q*, p*, -v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat ini untuk mengubah matriks m×2 menjadi 2×m apabila pembaca lebih terbiasa menggambar grafik pemain baris. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A1 = [[3, -1], [-2, 4]], maka -A1^T = [[-3, 2], [1, -4]]. Pemain baris di sini adalah mantan pemain kolom, dengan p_baru* = (0,5, 0,5), q_baru* = (0,6, 0,4), dan nilai permainan -1,0. Latihan: bentuk -B^T untuk matriks B = [[1, 3, -1], [4, 0, 2]].</p>
  <h4>Batas Cakupan</h4><p>Tidak dipakai untuk permainan asimetris bukan nol-jumlah.</p>
  <h4>Keterkaitan</h4><p>Mempermudah Bab 7 (grafik m×2) dengan mengurangi kasus menjadi prosedur Bab 6 (2×n).</p>
  <h4>Kesalahan umum</h4><p>Melakukan transpos A^T tanpa membalik tanda negatif seluruh elemennya.</p>
  </details>

  <details>
  <summary><h3>E. Permainan simetris dan nilai permainan nol</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali matriks antisimetris (A^T = -A) dan langsung mengetahui bahwa nilai permainan wajib 0.</p>
  <h4>Poin bahasan</h4><p>Definisi permainan adil (<em>fair game</em>); mengapa diagonal utama selalu 0; simetri strategi optimal p* = q*.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A^T = -A (antisimetris), maka v(A) = 0 dan apabila p* optimal untuk baris maka q* = p* juga optimal untuk kolom.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah a_{ii} = 0 dan a_{ji} = -a_{ij} untuk semua pasangan (i, j); manfaatkan v = 0 untuk langsung mencari p*. Rujukan: Tadelis (2013) Bab 3 §3.2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Baik Matching Pennies (untuk label serupa jika diorientasikan) maupun RPS memenuhi A^T = -A sehingga v = 0 dan strategi optimal keduanya identik (1/3, 1/3, 1/3). Latihan: uji apakah [[0, 2, -1], [-2, 0, 3], [1, -3, 0]] antisimetris.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi lengkap permainan simetris non-nol-jumlah berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup sifat struktural dasar sebelum masuk ke metode grafik pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap matriks bujur sangkar 2×2 atau 3×3 otomatis bernilai permainan v = 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Solusi grafik untuk permainan 2×n</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan prosedur geometris untuk menyelesaikan sebarang permainan 2×n (pemain baris hanya memiliki 2 strategi) dengan mencari titik tertinggi dari selubung bawah (lower envelope).</p>

  <details>
  <summary><h3>A. Memetakan garis bayaran pemain kolom</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah setiap kolom matriks 2×n menjadi garis lurus terhadap peubah p ∈ [0, 1].</p>
  <h4>Poin bahasan</h4><p>Parameterisasi p = p_1 dan 1 - p = p_2; persamaan garis L_j(p) = a_{1j} p + a_{2j} (1 - p); nilai di ujung kiri p = 0 dan ujung kanan p = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>L_j(p) = a_{2j} + (a_{1j} - a_{2j}) p, dengan L_j(0) = a_{2j} dan L_j(1) = a_{1j}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat sumbu mendatar p ∈ [0, 1], tandai nilai baris 2 di garis tegak p = 0 dan baris 1 di garis tegak p = 1, lalu tarik garis lurus untuk tiap kolom j. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = [[1, 3, -1], [4, 0, 2]]: Kolom 1 adalah L_1(p) = 4 - 3p; Kolom 2 adalah L_2(p) = 3p; Kolom 3 adalah L_3(p) = 2 - 3p. Latihan: tuliskan ketiga garis untuk matriks [[2, 5, 0], [3, -1, 4]].</p>
  <h4>Batas Cakupan</h4><p>Untuk pemain kolom yang hanya punya 2 strategi (m×2), gunakan selubung atas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan gambar garis untuk menentukan selubung bawah pada Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menukar nilai baris 1 di p = 0 dan baris 2 di p = 1 sehingga kemiringan semua garis terbalik.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan selubung bawah (lower envelope)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengarsir segmen terbawah dari seluruh garis kolom sebagai representasi fungsi keamanan baris v_baris(p).</p>
  <h4>Poin bahasan</h4><p>Definisi f(p) = min_j L_j(p); mengapa fungsi ini cekung (<em>concave</em>) dan berbentuk poligonal patah.</p>
  <h4>Definisi &amp; notasi</h4><p>v_baris(p) = min_{j=1..n} L_j(p) untuk p ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap irisan sub-interval di sumbu p, pilih garis yang berada paling bawah (nilai terkecil). Batas antar segmen adalah titik potong dua garis aktif. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = [[1, 3, -1], [4, 0, 2]]: di p = 0 nilai garis adalah [4, 0, 2] sehingga L_2 terbawah; di p = 1/3 garis L_2 dan L_3 berpotongan di 1 (sementara L_1 = 3 di atasnya); di p = 1 nilai garis adalah [1, 3, -1] sehingga L_3 terbawah. Selubung bawah adalah L_2 untuk p ∈ [0, 1/3] dan L_3 untuk p ∈ [1/3, 1]. Latihan: tentukan nilai L_1, L_2, L_3 di p = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Optimasi fungsi cekung umum dengan kalkulus tidak diperlukan karena f(p) linear sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Menuju pencarian titik puncak global pada Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Memilih selubung atas (nilai maksimum) alih-alih selubung bawah bagi pemain baris.</p>
  </details>

  <details>
  <summary><h3>C. Menemukan titik puncak dan nilai permainan v*</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat puncak selubung bawah sebagai solusi optimal p* dan nilai permainan v*.</p>
  <h4>Poin bahasan</h4><p>Prinsip bahwa maksimum fungsi cekung patah terjadi di salah satu titik sudut (perpotongan dua garis aktif) atau ujung interval.</p>
  <h4>Definisi &amp; notasi</h4><p>p* = argmax_{p ∈ [0, 1]} min_j L_j(p) dan v* = max_{p ∈ [0, 1]} min_j L_j(p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai f(p) di semua titik sudut selubung bawah serta kedua ujung p = 0 dan p = 1; titik tertinggi adalah (p*, v*). Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B, perpotongan L_2 dan L_3 memberi 3p = 2 - 3p, yakni 6p = 2 sehingga p* = 1/3 dan v* = 1,0. Di p = 0 nilainya 0; di p = 1 nilainya -1. Jadi puncak global adalah (p*, v*) = (1/3, 1,0) dengan p* = (1/3, 2/3). Latihan: periksa mengapa perpotongan L_1 dan L_2 di p = 2/3 bukan titik optimal.</p>
  <h4>Batas Cakupan</h4><p>Jika puncak berada di p = 0 atau p = 1, itu menandakan permainan sebenarnya memiliki titik pelana strategi murni.</p>
  <h4>Keterkaitan</h4><p>Mengidentifikasi dua kolom aktif yang dibutuhkan untuk menghitung q* pada Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil perpotongan garis yang berada di atas selubung bawah (seperti L_1 ∩ L_2) sebagai solusi.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan q* dari dua kolom aktif</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk subpermainan 2×2 dari dua kolom pembentuk puncak selubung bawah untuk memperoleh strategi optimal kolom q*.</p>
  <h4>Poin bahasan</h4><p>Prinsip bahwa kolom yang berada ketat di atas puncak v* harus mendapat peluang 0 (<em>complementary slackness</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kolom j dengan (p*^T A)_j lebih besar dari v*, maka q*_j = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak dua kolom aktif dari matriks 2×n, selesaikan submatriks 2×2 menggunakan rumus Bab 4B, lalu pasang peluang 0 pada seluruh kolom non-aktif lainnya. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B, kolom aktif adalah Kolom 2 dan 3: submatriks [[3, -1], [0, 2]]. Rumus 2×2 memberi D = 3 - (-1) - 0 + 2 = 6, q_2 = (2 - (-1))/6 = 0,5, q_3 = 0,5, dan q_1 = 0. Vektor lengkap q* = (0, 0,5, 0,5). Verifikasi B q* = [1,0, 1,0]^T! Latihan: verifikasi p*^T B = [3,0, 1,0, 1,0].</p>
  <h4>Batas Cakupan</h4><p>Kasus puncak degenerasi dengan tiga garis berpotongan di satu titik dibahas khusus pada Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri Bab 6 dengan teorema <em>complementary slackness</em> LP pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kolom non-aktif ke dalam hitungan q* sehingga total peluang tidak konsisten.</p>
  </details>

  <details>
  <summary><h3>E. Kasus khusus puncak datar dan tiga garis berpotongan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan solusi tak tunggal ketika tiga atau lebih kolom bertemu di satu titik puncak atau segmen puncak mendatar.</p>
  <h4>Poin bahasan</h4><p>Multiple optimal strategies untuk pemain kolom (tiga garis bertemu di satu titik) atau pemain baris (segmen garis horizontal).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tiga kolom aktif bertemu di (p*, v*), setiap kombinasi cembung dari solusi pasangan kolom aktif yang valid tetap menghasilkan q* optimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi pasangan kolom dengan kemiringan berlawanan tanda (satu naik, satu turun) agar q* valid dan non-negatif. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada B ditambahkan Kolom 4 = [1, 1]^T, garis L_4(p) = 1 mendatar tepat melalui titik (1/3, 1,0). Maka q_A = (0, 0,5, 0,5, 0) maupun q_B = (0, 0, 0, 1) keduanya optimal dengan v* = 1,0! Latihan: tuliskan semua kombinasi cembung q_A dan q_B.</p>
  <h4>Batas Cakupan</h4><p>Analisis geometri politop ekuilibrium dimensi tinggi bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan intuisi solusi alternatif pada LP Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap permainan hanya memiliki satu vektor q* saat tiga garis berpotongan di satu titik puncak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Solusi grafik untuk permainan m×2</h2></summary>

<p><strong>Catatan:</strong> Bab ini merupakan cerminan dual dari Bab 6: pemain kolom hanya memiliki 2 strategi sehingga solusi ditemukan dengan meminimalkan selubung atas (upper envelope).</p>

  <details>
  <summary><h3>A. Memetakan garis bayaran pemain baris</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan setiap baris matriks m×2 sebagai fungsi linear terhadap peluang q = q_1 ∈ [0, 1].</p>
  <h4>Poin bahasan</h4><p>Parameterisasi q_1 = q dan q_2 = 1 - q; sumbu tegak di q = 0 (kolom 2) dan q = 1 (kolom 1); persamaan R_i(q).</p>
  <h4>Definisi &amp; notasi</h4><p>R_i(q) = a_{i2} + (a_{i1} - a_{i2}) q, dengan R_i(0) = a_{i2} dan R_i(1) = a_{i1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar seluruh m garis baris pada rentang q ∈ [0, 1] secara presisi. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil transpos negatif dari B yaitu G = [[-1, -4], [-3, 0], [1, -2]]. Garis barisnya: R_1(q) = -4 + 3q, R_2(q) = -3q, R_3(q) = -2 + 3q. Latihan: gambar ketiga garis pada q = 0, 0,5, dan 1.</p>
  <h4>Batas Cakupan</h4><p>Prosedur 2×n sudah diselesaikan pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan diagram untuk mengarsir selubung atas pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan selubung bawah padahal pemain kolom berupaya menekan kerugian maksimum.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan selubung atas (upper envelope)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas kerugian maksimum pemain kolom g(q) = max_i R_i(q) di sepanjang [0, 1].</p>
  <h4>Poin bahasan</h4><p>Sifat cembung (<em>convex</em>) dan poligonal dari fungsi selubung atas; identifikasi baris teratas di tiap sub-interval.</p>
  <h4>Definisi &amp; notasi</h4><p>v_kolom(q) = max_{i=1..m} R_i(q) untuk q ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih garis tertinggi di setiap titik q. Titik patah terjadi di perpotongan dua garis aktif paling atas. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada G = [[-1, -4], [-3, 0], [1, -2]]: di q = 0 nilai [ -4, 0, -2] sehingga R_2 teratas; di q = 1 nilai [-1, -3, 1] sehingga R_3 teratas. Perpotongan R_2 dan R_3: -3q = -2 + 3q memberi q = 1/3 dan nilai -1 (di atas R_1 = -3). Latihan: periksa nilai R_1, R_2, R_3 di q = 2/3.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode minimisasi fungsi cembung tak terdeferensialisasi umum.</p>
  <h4>Keterkaitan</h4><p>Menuju titik lembah minimum global pada Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menyingkirkan garis baris tertinggi di titik tengah dan memilih garis perpotongan yang lebih rendah.</p>
  </details>

  <details>
  <summary><h3>C. Menemukan titik lembah minimum dan v*</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat lembah selubung atas untuk memperoleh strategi optimal kolom q* dan nilai v*.</p>
  <h4>Poin bahasan</h4><p>Mengapa minimum fungsi cembung sepotong-sepotong berada di titik perpotongan dua garis aktif atau ujung q = 0, q = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>q* = argmin_{q ∈ [0, 1]} max_i R_i(q) dan v* = min_{q ∈ [0, 1]} max_i R_i(q).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi seluruh titik sudut selubung atas serta ujung q = 0 dan q = 1; pilih nilai paling rendah. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada G, lembah minimum tercapai di perpotongan R_2 dan R_3 pada q* = 1/3 dengan v* = -1,0 (bandingkan ujung q = 0 yang bernilai 0 dan q = 1 yang bernilai +1). Maka q* = (1/3, 2/3). Latihan: bandingkan hasil ini dengan v(B) = +1 dari Bab 6C dan sifat v(-B^T) = -v(B).</p>
  <h4>Batas Cakupan</h4><p>Bila lembah jatuh di q = 0 atau q = 1, strategi kolom murni mendominasi sehingga tidak diperlukan pengacakan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan nilai v* dengan pencarian p* dari dua baris aktif pada Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Keliru menyimpulkan titik perpotongan R_1 dan R_2 sebagai minimum sebelum memeriksa apakah R_3 berada di atasnya.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan p* dari dua baris aktif</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun subpermainan 2×2 dari dua baris aktif untuk menemukan strategi optimal baris p*.</p>
  <h4>Poin bahasan</h4><p>Baris yang berada ketat di bawah lembah v* harus diberi peluang 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk baris i dengan (A q*)_i lebih kecil dari v*, maka p*_i = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak dua baris aktif, terapkan rumus 2×2 Bab 4B, lalu tempatkan 0 pada baris non-aktif. Verifikasi seluruh baris terhadap v*. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada G, baris aktif adalah Baris 2 dan 3: submatriks [[-3, 0], [1, -2]]. Rumus 2×2 memberi D = -3 - 0 - 1 + (-2) = -6, p_2 = (-2 - 1)/(-6) = 0,5, p_3 = 0,5, dan p_1 = 0. Vektor lengkap p* = (0, 0,5, 0,5) dengan p*^T G = [-1,0, -1,0]. Latihan: cek G q* = [-3,0, -1,0, -1,0]^T.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma pemrograman kuadratik untuk banyak pemain.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan Bab 6–7 untuk seluruh permainan berdimensi satu sisi sama dengan 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan baris 1 yang tidak aktif ke dalam sistem persamaan p*.</p>
  </details>

  <details>
  <summary><h3>E. Memilih antara grafik langsung vs transformasi -A^T</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan lebih efisien menggambar selubung atas langsung dibanding membalik matriks ke 2×n.</p>
  <h4>Poin bahasan</h4><p>Perbandingan risiko galat tanda pada transformasi -A^T versus galat pembacaan selubung atas; daftar periksa verifikasi cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua pendekatan wajib menghasilkan pasangan (p*, q*) identik dan nilai permainan tepat berlawanan tanda saat memakai -A^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode yang paling familiar, namun selalu akhiri dengan uji perkalian p*^T A dan A q* pada matriks asli A. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks 3×2 tanpa dominasi, langsung menggambar 3 garis selubung atas menghemat satu langkah pembalikan tanda. Namun jika pembaca telah mahir selubung bawah, -A^T selalu aman asal tanda akhir dikembalikan (seperti v(B) = -v(G) = -(-1) = +1). Latihan: selesaikan [[4, 1], [2, 3], [0, 5]] dengan kedua cara.</p>
  <h4>Batas Cakupan</h4><p>Matriks 3×3 tak tereduksi harus beralih ke Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjembatani metode geometris ke metode aljabar dimensi umum (LP).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengembalikan tanda negatif nilai permainan setelah memakai transformasi -A^T.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Properti ekuilibrium strategi campuran (dukungan dan ketakacuhan)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas teorema pendukung yang berlaku pada seluruh matriks m×n: teorema ketidakpedulian, ukuran dukungan, dan sifat ketunggalan nilai permainan.</p>

  <details>
  <summary><h3>A. Teorema dukungan dan ketidakpedulian (Indifference Theorem)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat perlu dan cukup ekuilibrium strategi campuran dalam bentuk ketaksamaan dan kesamaan bayaran harapan.</p>
  <h4>Poin bahasan</h4><p>Setiap strategi murni di dalam dukungan harus memberi bayaran harapan tepat sama dengan v; strategi di luar dukungan tidak boleh melampaui v.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ekuilibrium (p*, q*) dengan nilai v: jika p*_i lebih besar dari 0 maka (A q*)_i = v, dan untuk semua i berlaku (A q*)_i ≤ v. Serupa untuk kolom: jika q*_j lebih besar dari 0 maka (p*^T A)_j = v, dan untuk semua j berlaku (p*^T A)_j ≥ v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan teorema ini untuk memverifikasi keoptimalan kandidat solusi dari metode apa pun (aljabar, grafik, maupun perangkat lunak LP). Rujukan: Osborne (2004) Bab 4 §4.3 & §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh B (2×3) dengan p* = (1/3, 2/3), q* = (0, 0,5, 0,5), v = 1: p*^T B = [3, 1, 1] (kolom 2 dan 3 aktif = 1, kolom 1 non-aktif = 3 ≥ 1). B q* = [1, 1]^T (kedua baris aktif = 1). Latihan: cek apakah p = (0,5, 0,5) memenuhi syarat ketidakpedulian pada B.</p>
  <h4>Batas Cakupan</h4><p>Pada permainan bukan nol-jumlah, nilai harapan strategi aktif tidak harus sama dengan nilai keamanan.</p>
  <h4>Keterkaitan</h4><p>Landasan pembuktian <em>complementary slackness</em> pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh strategi di luar dukungan memiliki bayaran harapan tepat sama dengan v.</p>
  </details>

  <details>
  <summary><h3>B. Ketunggalan nilai permainan nol-jumlah</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa sekalipun strategi optimal tidak tunggal, nilai permainan v* selalu unik.</p>
  <h4>Poin bahasan</h4><p>Alasan mengapa dua ekuilibrium berbeda (p_1*, q_1*) dan (p_2*, q_2*) tidak mungkin memberi nilai permainan berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (p_1*, q_1*) bernilai v_1 dan (p_2*, q_2*) bernilai v_2, maka v_1 ≤ E(p_1*, q_2*) ≤ v_2 dan v_2 ≤ E(p_2*, q_1*) ≤ v_1 sehingga v_1 = v_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menemukan dua solusi berbeda pada matriks yang sama, gunakan kesamaan nilai v sebagai uji konsistensi wajib. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada permainan B yang ditambah kolom 4 = [1, 1]^T (Bab 6E), baik q_A = (0, 0,5, 0,5, 0) maupun q_B = (0, 0, 0, 1) menghasilkan tepat v* = 1,0. Latihan: tunjukkan nilai v tidak berubah bila kedua pemain memadukan q_A dan q_B dengan bobot 50:50.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku pada permainan koordinasi bukan nol-jumlah yang dapat memiliki banyak nilai ekuilibrium berbeda.</p>
  <h4>Keterkaitan</h4><p>Memberi kepastian teoretis sebelum mencari solusi numerik melalui metode iteratif atau LP.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua vektor solusi berbeda berarti salah satu hitungan pasti salah meski nilai v keduanya sama.</p>
  </details>

  <details>
  <summary><h3>C. Sifat pertukaran (interchangeability) strategi optimal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasangkan sembarang strategi optimal baris dengan sembarang strategi optimal kolom tanpa kehilangan sifat ekuilibrium.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tajam antara permainan nol-jumlah dan bukan nol-jumlah (seperti <em>Battle of the Sexes</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (p_1*, q_1*) dan (p_2*, q_2*) adalah ekuilibrium permainan nol-jumlah, maka (p_1*, q_2*) dan (p_2*, q_1*) juga ekuilibrium dengan nilai v* sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan solusi optimal dari dua sumber berbeda dan pastikan keduanya tetap saling menjadi respons terbaik dengan nilai v*. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 6E, memasangkan p* = (1/3, 2/3) dengan q_A maupun q_B tetap memberi E = 1,0, tidak seperti koordinasi bukan nol-jumlah di mana salah pasang bisa menjatuhkan bayaran ke 0. Latihan: buktikan sifat pertukaran untuk matriks [[1, 1], [1, 1]].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konsep ekuilibrium berurutan atau koordinasi.</p>
  <h4>Keterkaitan</h4><p>Menjamin tidak ada masalah koordinasi pemilihan ekuilibrium dalam kompetisi nol-jumlah murni.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sifat pertukaran juga berlaku pada permainan bukan nol-jumlah.</p>
  </details>

  <details>
  <summary><h3>D. Strategi campuran optimal membentuk himpunan cembung</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk solusi optimal baru melalui kombinasi cembung dua solusi optimal yang ada.</p>
  <h4>Poin bahasan</h4><p>Kaitan langsung dengan sifat politop solusi optimal pada program linear (LP).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p_1* dan p_2* keduanya optimal untuk baris, maka λ p_1* + (1 - λ) p_2* juga optimal untuk setiap λ ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa kombinasi cembung tetap berada di Δ_m dan memenuhi ((λ p_1* + (1 - λ) p_2*)^T A)_j ≥ v* untuk semua j. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika p_1* = (1, 0) dan p_2* = (0, 1) keduanya memberi v* = 2 pada matriks [[2, 3], [2, 5]], maka p = (0,4, 0,6) juga optimal dengan v* = 2 dan bayaran kolom [2,0, 4,2]. Latihan: cek apakah q = (0,3, 0,7) optimal pada matriks tersebut.</p>
  <h4>Batas Cakupan</h4><p>Ekstremal vertex politop LP dibahas dari sudut komputasi pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa solver LP dapat mengembalikan titik sudut yang tampak berbeda dari metode grafik.</p>
  <h4>Kesalahan umum</h4><p>Melakukan kombinasi dengan λ negatif atau lebih besar dari 1 sehingga peluang keluar dari [0, 1].</p>
  </details>

  <details>
  <summary><h3>E. Ukuran dukungan (support) dan non-degenerasi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami batasan praktis jumlah strategi aktif pada permainan generik non-degenerasi.</p>
  <h4>Poin bahasan</h4><p>Mengapa pada permainan 2×n dukungan optimal maksimal 2; pencarian dukungan sebagai alternatif manual untuk matriks 3×3.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks non-degenerasi, ukuran dukungan strategi optimal pemain baris dan pemain kolom umumnya sama (|supp(p*)| = |supp(q*)|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk matriks kecil 3×3 tanpa dominasi, periksa dulu apakah ada dukungan berukuran 2×2 sebelum memecahkan sistem persamaan penuh 3×3. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M = [[3, -2, 1], [-1, 4, -2], [0, -1, 3]], dukungan penuhnya berukuran 3×3 (semua p_i, q_j positif ketat). Sebaliknya pada C = [[6, 0, 2], [2, 5, 3], [1, 3, 2]], dukungannya hanya 2×2. Latihan: sebutkan syarat yang harus dicek bila menguji hipotesis dukungan 2×2 pada matriks 3×3.</p>
  <h4>Batas Cakupan</h4><p>Algoritma enumerasi dukungan Lemke-Howson untuk permainan umum berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup landasan teori dan membuka metode komputasi utama buku ini (LP) pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dukungan penuh 3×3 pasti selalu ada hanya karena tidak ada dominasi ketat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Formulasi Program Linear (LP) untuk pemain baris</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah masalah maximin campuran m×n menjadi model Program Linear (LP) baku yang dapat diselesaikan secara sistematis oleh metode simpleks atau solver komputasi.</p>

  <details>
  <summary><h3>A. Formulasi awal dengan peubah nilai permainan v</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan masalah max_p min_j (p^T A)_j ke dalam model optimasi linear berpeubah (p_1, ..., p_m, v).</p>
  <h4>Poin bahasan</h4><p>Pengenalan peubah batas bawah v; kendala linear per kolom; kendala normalisasi jumlah peluang; mengapa v boleh tidak dibatasi tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Maksimumkan v dengan kendala Σ_i a_{ij} p_i ≥ v (j = 1..n), Σ_i p_i = 1, p_i ≥ 0, dan v bebas tanda (<em>free variable</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis satu kendala ketaksamaan untuk setiap kolom matriks A, tambahkan satu persamaan jumlah peluang = 1, lalu nyatakan v tanpa kendala non-negatif. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M = [[3, -2, 1], [-1, 4, -2], [0, -1, 3]]: maks v; 3p_1 - p_2 ≥ v; -2p_1 + 4p_2 - p_3 ≥ v; p_1 - 2p_2 + 3p_3 ≥ v; p_1 + p_2 + p_3 = 1; p_i ≥ 0. Latihan: tulis formulasi LP awal untuk matriks 3×3 dengan kolom kedua [1, 2, 0].</p>
  <h4>Batas Cakupan</h4><p>Algoritma internal metode simpleks telah dibahas pada rumpun Program Linear (Buku 15–18).</p>
  <h4>Keterkaitan</h4><p>Versi normalisasi agar seluruh peubah non-negatif diturunkan pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Memberi kendala v ≥ 0 pada matriks yang memiliki elemen negatif dan berpotensi bernilai permainan negatif.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi substitusi x_i = p_i / v' (perluasan ke bentuk baku)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggeser matriks dengan konstanta k agar v' positif ketat lalu mengubah model menjadi LP baku tanpa kendala persamaan.</p>
  <h4>Poin bahasan</h4><p>Mengapa v' lebih besar dari 0 wajib sebelum membagi dengan v'; transformasi x_i = p_i / v'; perubahan objektif maksimumkan v' menjadi minimumkan Σ x_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih k sehingga semua a'_{ij} = a_{ij} + k lebih besar dari 0. Dengan x_i = p_i / v' ≥ 0: minimumkan Z = Σ_{i=1}^m x_i dengan kendala Σ_i a'_{ij} x_i ≥ 1 (j = 1..n) dan x_i ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah solver menemukan x* dan Z*, hitung v' = 1 / Z*, pulihkan p*_i = x*_i · v', lalu kembalikan nilai permainan asli v = v' - k. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M = [[3, -2, 1], [-1, 4, -2], [0, -1, 3]], pilih k = 3 sehingga M' = [[6, 1, 4], [2, 7, 1], [3, 2, 6]] (semua positif ketat). Model: min x_1 + x_2 + x_3 s.t. 6x_1 + 2x_2 + 3x_3 ≥ 1, x_1 + 7x_2 + 2x_3 ≥ 1, 4x_1 + x_2 + 6x_3 ≥ 1, x_i ≥ 0. Latihan: cek bahwa Z* = Σ x_i = 1 / v'.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode titik interior untuk matriks jutaan baris.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan format kanonik primal yang pasangan dualnya tepat menjadi model pemain kolom (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan v tanpa memastikan v positif ketat sehingga arah ketaksamaan berbalik secara diam-diam.</p>
  </details>

  <details>
  <summary><h3>C. Penyelesaian numerik dan pemulihan (p*, v*)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan keluaran solver LP dan memulihkan strategi optimal serta nilai permainan asli.</p>
  <h4>Poin bahasan</h4><p>Tahap pemulihan v', p*, dan v; pemeriksaan konsistensi Σ p*_i = 1 serta p*_i ≥ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>v' = 1 / Σ x*_i, p*_i = v' · x*_i, dan v = v' - k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin nilai x* dari solver hingga minimal 4 desimal agar galat pembulatan kecil saat mengalikan kembali dengan v'. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M' (k = 3), solusi LP menghasilkan Z* = 0,2822, sehingga v' = 1 / 0,2822 = 3,5435 dan v = 3,5435 - 3 = 0,5435. Vektor peluang pulihan: p* = [0,3043, 0,3696, 0,3261] (jumlah = 1,0000). Latihan: kalikan p* dengan kolom pertama M = [3, -1, 0]^T untuk memastikan hasilnya 0,5435.</p>
  <h4>Batas Cakupan</h4><p>Rincian kode perangkat lunak Python/Excel hanya diringkas secara konseptual pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Diperiksa kesesuaiannya dengan solusi dual pemain kolom pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan v' = 3,5435 sebagai nilai permainan akhir tanpa mengurangkan pergeseran k = 3.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi seluruh kendala kolom pada matriks asal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan solusi pulihan LP benar-benar sah dan tidak menyalahi satu pun batas kolom.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan p*^T M dibandingkan terhadap v*; tafsir perbedaan bila ada kolom bernilai lebih besar dari v*.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat sah: (p*^T A)_j ≥ v* untuk semua j ∈ {1..n}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung vektor p*^T A dengan presisi minimal empat desimal; jika ada komponen di bawah v* lebih jauh dari toleransi pembulatan (mis. 0,001), periksa kembali koefisien LP. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M dengan p* = [0,3043, 0,3696, 0,3261], diperoleh p*^T M = [0,5435, 0,5435, 0,5435]. Semua tepat sama dengan v = 0,5435 sehingga ketiga kolom berpotensi aktif! Latihan: hitung p*^T M apabila p dibulatkan kasar ke [0,3, 0,4, 0,3].</p>
  <h4>Batas Cakupan</h4><p>Analisis kepekaan ketika koefisien a_{ij} berubah dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup langkah komputasi primal dan menyiapkan jembatan menuju dualitas Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil solver LP tanpa mengembalikan verifikasi ke matriks asal sebelum pergeseran k.</p>
  </details>

  <details>
  <summary><h3>E. Keuntungan dan batas pemakaian model LP</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan formulasi LP lebih unggul dibanding metode grafik atau eliminasi dominasi.</p>
  <h4>Poin bahasan</h4><p>Skalabilitas polinomial/praktis LP untuk m, n besar; ketiadaan kebutuhan menebak dukungan; pentingnya tetap mereduksi dominasi jika matriks kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Model LP standar memiliki m peubah keputusan dan n kendala utama (tidak termasuk syarat non-negatif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan LP sebagai metode utama ketika kedua dimensi ≥ 3 dan uji dominasi tidak menyederhanakan matriks ke 2×n atau m×2. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks 5×5 tanpa dominasi, jumlah kandidat dukungan 2×2 hingga 5×5 sangat besar jika dicoba manual, namun LP hanya memiliki 5 peubah dan 5 kendala yang selesai dalam milidetik. Latihan: bandingkan jumlah peubah dan kendala LP antara matriks 4×6 dan 6×4.</p>
  <h4>Batas Cakupan</h4><p>Algoritma komputasi paralel skala masif berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan formulasi baris pada Bab 9 dengan formulasi dual kolom pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis matriks koefisien A alih-alih transpos A^T saat menyusun kendala kolom pemain baris.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Dualitas LP dan strategi pemain kolom</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa model LP pemain kolom adalah dual tepat dari model LP pemain baris, sehingga satu kali penyelesaian LP sudah menghasilkan p*, q*, dan v* sekaligus.</p>

  <details>
  <summary><h3>A. Formulasi LP primal pemain kolom</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun model LP minimisasi batas kerugian maksimum untuk pemain kolom dari matriks yang digeser A'.</p>
  <h4>Poin bahasan</h4><p>Substitusi y_j = q_j / v'; fungsi objektif maksimumkan W = Σ y_j; kendala baris Σ_j a'_{ij} y_j ≤ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Maksimumkan W = Σ_{j=1}^n y_j dengan kendala Σ_j a'_{ij} y_j ≤ 1 (i = 1..m) dan y_j ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis satu kendala kurang-dari-sama-dengan untuk setiap baris matriks A' positif, lalu maksimumkan jumlah peubah y_j. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M' = [[6, 1, 4], [2, 7, 1], [3, 2, 6]] (k = 3): maks y_1 + y_2 + y_3 s.t. 6y_1 + y_2 + 4y_3 ≤ 1, 2y_1 + 7y_2 + y_3 ≤ 1, 3y_1 + 2y_2 + 6y_3 ≤ 1, y_j ≥ 0. Latihan: periksa apakah matriks koefisien kendala ini tepat transpos dari model Bab 9B.</p>
  <h4>Batas Cakupan</h4><p>Teori dualitas LP umum telah dibahas pada Buku 16; fokus di sini adalah tafsir teori permainan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan Bab 9B dalam teorema dualitas kuat pada Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda ≥ pada kendala baris pemain kolom padahal ia meminimalkan kerugian.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan dual tepat antara model baris dan kolom</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa model Bab 9B dan Bab 10A adalah pasangan primal-dual eksak dalam Program Linear.</p>
  <h4>Poin bahasan</h4><p>Pencocokan matriks A'^T, vektor sisi kanan 1, dan koefisien objektif 1; sifat dualitas kuat Z* = W*.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena kedua masalah layak (<em>feasible</em>) dan terbatas (<em>bounded</em>), berlaku Z* = W* = 1 / v'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kesamaan Z* = W* sebagai jaminan bahwa nilai permainan dari sisi baris dan kolom tepat bertemu. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M' (k = 3), solusi pemain kolom menghasilkan W* = 0,2822 = Z*, sehingga v' = 3,5435 dan v = 0,5435, dengan q* = [0,3261, 0,3696, 0,3043]. Cek M q* = [0,5435, 0,5435, 0,5435]^T! Latihan: periksa selisih |p*^T M q* - v|.</p>
  <h4>Batas Cakupan</h4><p>Penurunan sifat primal-dual dari sudut pandang teori permainan klasik diperdalam di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Memberikan dasar pembuktian langsung teorema minimax von Neumann melalui dualitas LP.</p>
  <h4>Kesalahan umum</h4><p>Mengira model baris dan kolom wajib diselesaikan secara terpisah tanpa memanfaatkan harga bayangan (<em>shadow prices</em>).</p>
  </details>

  <details>
  <summary><h3>C. Membaca q* langsung dari harga bayangan (dual variables)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak strategi optimal pemain kolom langsung dari keluaran dual solver milik pemain baris.</p>
  <h4>Poin bahasan</h4><p>Makna ekonomi dan strategis harga bayangan kendala kolom; konversi y*_j ke q*_j = v' · y*_j.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika solver menyelesaikan model pemain baris Bab 9B dan menghasilkan variabel dual y*_j ≥ 0 untuk setiap kendala kolom j, maka q*_j = y*_j / Σ_k y*_k = v' · y*_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tanda konvensi dual solver yang dipakai (positif untuk kendala ≥ pada masalah minimisasi); normalisasi vektor y* agar berjumlah 1. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada M', bila laporan sensitivitas solver menunjukkan nilai dual kendala kolom = [0,0920, 0,1043, 0,0859] (jumlah 0,2822), maka membagi dengan 0,2822 langsung memberi q* = [0,3261, 0,3696, 0,3043]. Latihan: interpretasikan arti bila satu harga bayangan bernilai tepat 0.</p>
  <h4>Batas Cakupan</h4><p>Konvensi tanda pada solver komersial tertentu bisa berbeda (periksa dokumentasi solver masing-masing).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan harga bayangan LP dengan <em>complementary slackness</em> pada Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai harga bayangan mentah sebagai peluang tanpa membaginya dengan jumlah total W*.</p>
  </details>

  <details>
  <summary><h3>D. Complementary slackness sebagai syarat ketidakpedulian</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan kondisi kelonggaran komplementer LP dengan teorema ketidakpedulian teori permainan.</p>
  <h4>Poin bahasan</h4><p>Mengapa kendala yang longgar (<em>slack</em> lebih besar dari 0) memaksa peluang strategi lawan bernilai tepat 0.</p>
  <h4>Definisi &amp; notasi</h4><p>x*_i · (1 - (A' y*)_i) = 0 untuk semua i, dan y*_j · ((A'^T x*)_j - 1) = 0 untuk semua j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa produk antara nilai peluang pemain dan selisih bayaran harapan terhadap v*; setiap pasangan harus memiliki minimal satu faktor bernilai nol. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh B (2×3) dengan p* = (1/3, 2/3) dan v = 1, kendala kolom 1 memiliki kelonggaran (p*^T B)_1 - v = 3 - 1 = 2 lebih besar dari 0, sehingga complementary slackness langsung memaksa q*_1 = 0. Latihan: cek seluruh lima persamaan complementary slackness pada B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus degenerasi ekstrem di mana keduanya bernilai nol sekaligus.</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang teori permainan (Bab 8A) dengan optimasi linear (Bab 9–10).</p>
  <h4>Kesalahan umum</h4><p>Mengira kelonggaran positif pada kolom j berarti pemain kolom harus menaikkan peluang kolom j.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kelayakan ganda dan toleransi numerik</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit akhir lengkap terhadap pasangan (p*, q*, v*) keluaran LP.</p>
  <h4>Poin bahasan</h4><p>Lima uji wajib: non-negativitas, jumlah peluang = 1, ketaksamaan baris, ketaksamaan kolom, dan selisih dualitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi wajar pembulatan manual 4 desimal adalah |Σ p_i - 1| ≤ 0,0005 dan |p^T A q - v| ≤ 0,001.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa lima langkah setelah setiap solusi LP sebelum dipakai pada pengambilan keputusan nyata. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M: (1) p*, q* ≥ 0; (2) Σ p* = 1,0000 dan Σ q* = 1,0000; (3) min(p*^T M) = 0,5435; (4) max(M q*) = 0,5435; (5) p*^T M q* = 0,5435. Kelima uji terpenuhi! Latihan: rancang templat tabel audit singkat 5 baris untuk permainan 4×4.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan ketidakstabilan numerik skala jutaan baris dibahas pada pustaka komputasi lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian komputasi LP dan menyiapkan bukti konseptual Teorema Minimax pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa p*^T A q = v tanpa menguji batas terburuk tiap baris dan kolom.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Teorema Minimax von Neumann</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas makna, pembuktian melalui dualitas LP, serta implikasi filosofis dan praktis dari Teorema Minimax John von Neumann (1928) sebagai pilar utama teori permainan.</p>

  <details>
  <summary><h3>A. Pernyataan formal Teorema Minimax</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan Teorema Minimax von Neumann secara lengkap beserta syarat berlakunya.</p>
  <h4>Poin bahasan</h4><p>Syarat himpunan strategi berhingga; permainan dua orang nol-jumlah; kesamaan nilai maximin dan minimax pada ruang strategi campuran.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap matriks riil berhingga A ∈ R^{m×n}, berlaku max_{p ∈ Δ_m} min_{q ∈ Δ_n} p^T A q = min_{q ∈ Δ_n} max_{p ∈ Δ_m} p^T A q = v*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kedua hipotesis (dua pemain nol-jumlah dan ruang aksi berhingga atau kompak-cembung) terpenuhi sebelum mengutip jaminan keberadaan v*. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1, B, C, MP, RPS, dan M yang seluruhnya berdimensi berhingga, kesenjangan strategi murni (mis. -1 vs 3 pada A1) selalu tertutup sempurna di satu angka v* (v* = 1 pada A1). Latihan: beri contoh permainan dengan himpunan strategi tak berhingga terbuka di mana max tidak tercapai.</p>
  <h4>Batas Cakupan</h4><p>Teorema titik tetap Brouwer/Kakutani untuk ekuilibrium Nash umum (n pemain) tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan ketaksamaan minimax lemah dari Bab 2D menjadi kesamaan eksak.</p>
  <h4>Kesalahan umum</h4><p>Mengutip Teorema Minimax untuk menjamin kesamaan maximin-minimax pada permainan bukan nol-jumlah.</p>
  </details>

  <details>
  <summary><h3>B. Sketsa pembuktian melalui dualitas LP</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri alur pembuktian Teorema Minimax menggunakan dualitas kuat Program Linear.</p>
  <h4>Poin bahasan</h4><p>Tiga langkah utama: pergeseran A' positif ketat, kelayakan serta keterbatasan primal-dual (Bab 9B & 10A), dan pemulihan Z* = W* = 1 / v'.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena terdapat x = (1/m,...,1/m)/min(A') yang layak untuk primal dan y = 0 yang layak untuk dual, maka solusi optimal keduanya ada dan memenuhi Z* = W*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkai langkah pembuktian secara berurutan dari eksistensi titik layak awal, teorema dualitas kuat LP, hingga penarikan kembali v = 1/Z* - k. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M' = M + 3, semua elemen minimal 1, sehingga x = (1, 1, 1) jelas layak (tiap kolom berjumlah ≥ 3 ≥ 1) dan y = (0, 0, 0) jelas layak (0 ≤ 1). Ini menjamin kedua LP terbatas dan pasti bertemu di Z* = W* = 0,2822. Latihan: tunjukkan bahwa Z* ≥ 0 dan W* ≤ 1/min(A').</p>
  <h4>Batas Cakupan</h4><p>Bukti alternatif melalui teorema pemisahan hiperbidang (<em>separating hyperplane</em>) tidak wajib dihafal di sini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9, Bab 10, dan Bab 11 menjadi satu kesatuan logis.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagian dengan v' tanpa terlebih dahulu membuktikan v' positif ketat dari pergeseran A'.</p>
  </details>

  <details>
  <summary><h3>C. Arti strategis kesamaan maximin dan minimax</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa dalam permainan nol-jumlah, mengungkapkan strategi campuran p* terlebih dulu tidak merugikan pemain baris.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ekstrem dengan strategi murni (di mana bocornya pilihan sangat fatal); konsep ketahanan penuh terhadap lawan rasional yang mengetahui distribusi peluang kita.</p>
  <h4>Definisi &amp; notasi</h4><p>v* = min_q E(p*, q) berarti bahkan jika lawan mengetahui vektor p* secara pasti, ia tetap tidak dapat menekan bayaran kita di bawah v*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan dengan tajam antara membocorkan <em>distribusi peluang</em> p* (aman!) dan membocorkan <em>hasil undian putaran ini</em> (fatal!). Rujukan: Tadelis (2013) Bab 3 §3.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Matching Pennies, bila pemain baris mengumumkan akan melempar koin adil (0,5, 0,5), lawan tetap hanya mendapat nilai harapan 0. Namun jika ia membocorkan hasil lemparan sebelum lawan memilih, lawan selalu menang +1. Latihan: terapkan pembedaan ini pada tendangan penalti sepak bola.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup komitmen berurutan Stackelberg pada permainan bukan nol-jumlah.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung bagi keamanan siber dan pertahanan pada Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan transparansi strategi campuran p* dengan keterbukaan hasil realisasi acakan.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan maximin-minimax dan ekuilibrium Nash pada permainan umum</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari kesalahpahaman umum saat berpindah dari permainan nol-jumlah ke permainan bukan nol-jumlah.</p>
  <h4>Poin bahasan</h4><p>Mengapa pada nol-jumlah, strategi maximin identik dengan ekuilibrium Nash, tetapi pada bukan nol-jumlah keduanya dapat terpisah jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada permainan nol-jumlah: (p*, q*) adalah ekuilibrium Nash jika dan hanya jika p* strategi maximin dan q* strategi minimax.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek apakah jumlah bayaran u_1 + u_2 konstan sebelum menyamakan konsep pengamanan maximin dengan prediksi ekuilibrium Nash. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Dilema Tahanan, strategi maximin sekaligus Nash kebetulan sama-sama mengaku/khianat. Namun pada banyak permainan lain (mis. koordinasi atau <em>Battle of the Sexes</em>), strategi maximin memberi keamanan lebih rendah dibanding ekuilibrium Nash. Latihan: beri satu alasan praktis mengapa asumsi nol-jumlah harus diverifikasi di awal pemodelan.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi lengkap permainan bukan nol-jumlah dibahas terpisah di literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas teori agar pembaca tidak salah menerapkan metode Buku 40 ke situasi menang-menang.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus maximin-minimax untuk mencari ekuilibrium pada permainan negosiasi kooperatif.</p>
  </details>

  <details>
  <summary><h3>E. Sejarah singkat dan konteks aplikasi modern</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan Teorema Minimax dalam evolusi sains keputusan dari 1928 hingga kecerdasan buatan modern.</p>
  <h4>Poin bahasan</h4><p>Tonggak von Neumann (1928), von Neumann & Morgenstern (1944), kaitan dengan dualitas LP Dantzig (1947), hingga pemakaian pada algoritma <em>adversarial</em> modern.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur nilai permainan minimax tetap menjadi kerangka evaluasi kinerja terburuk (<em>worst-case optimality</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk sejarah ini untuk membangun narasi pengantar yang mengaitkan matematika klasik dengan masalah kompetitif masa kini. Rujukan: Osborne (2004) Bab 1 §1.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Prinsip mengacak untuk mencegah eksploitasi kini dipakai dalam penjadwalan pemeriksaan keamanan bandara, pertahanan jaringan komputer, hingga pelatihan model <em>adversarial</em>. Latihan: sebutkan dua situasi sehari-hari yang mengikuti logika maximin-minimax.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur teknis jaringan saraf tiruan.</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks luas sebelum memasuki pendalaman teknis Bab 12–15.</p>
  <h4>Kesalahan umum</h4><p>Mengira teori permainan hanya berlaku untuk permainan papan dan judi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Permainan tidak seimbang dan pemecahan dengan reduksi lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani matriks persegi panjang (m tidak sama dengan n) seperti 3×4 atau 4×3, menunjukkan kombinasi eliminasi dominasi, perumusan LP, dan interpretasi strategi tidak terpakai.</p>

  <details>
  <summary><h3>A. Ciri struktural permainan persegi panjang m×n</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca asimetri jumlah aksi kedua pemain dan dampaknya pada jumlah strategi aktif.</p>
  <h4>Poin bahasan</h4><p>Batas dukungan |supp| ≤ min(m, n) pada kasus non-degenerasi; mengapa pemain dengan banyak strategi umumnya meninggalkan sebagian aksi bernilai peluang 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika A ∈ R^{m×n} dengan m lebih kecil dari n, pemain kolom umumnya menggunakan paling banyak m strategi aktif pada solusi dasar LP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung min(m, n) di awal analisis untuk memperkirakan banyaknya strategi aktif maksimal. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks 2×5 (seperti ekspansi B dengan 2 kolom tambahan), meskipun pemain kolom memiliki 5 opsi, pada solusi dasar ia cukup mengacak paling banyak 2 opsi aktif. Latihan: tentukan batas dukungan tipikal untuk permainan 3×7.</p>
  <h4>Batas Cakupan</h4><p>Kasus degenerasi dengan banyak dukungan berbeda sudah diulas pada Bab 6E dan 8E.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pemilihan strategi reduksi pada Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mengira memiliki lebih banyak opsi strategi selalu membuat semua opsi tersebut harus dimainkan secara acak.</p>
  </details>

  <details>
  <summary><h3>B. Strategi campuran mendominasi beberapa kolom sekaligus</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi satu kolom buruk terhadap rata-rata berbobot dua atau tiga kolom lain pada matriks 3×4.</p>
  <h4>Poin bahasan</h4><p>Sistem ketaksamaan convex hull sederhana; uji bobot merata 1/2 atau 1/3 sebagai tebakan awal cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom c terdominasi campuran jika ada λ_j ≥ 0 (Σ λ_j = 1, λ_c = 0) dengan a_{ic} lebih besar dari Σ_{j≠c} λ_j a_{ij} untuk semua i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari tebakan rata-rata merata dua kolom ekstrem; jika hampir terdominasi, geser bobot λ sedikit ke kolom yang paling menutupi selisih baris. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks 3×4 di mana kolom 1=[5,1,2], kolom 2=[1,5,2], dan kolom 4=[4,4,3]: rata-rata 0,5·kolom1 + 0,5·kolom2 = [3, 3, 2], yang semuanya ketat lebih kecil dari [4, 4, 3]. Jadi kolom 4 langsung dapat dihapus! Latihan: periksa apakah kolom [3,5, 3,5, 2,5] juga terdominasi oleh kolom 1 dan 2.</p>
  <h4>Batas Cakupan</h4><p>Untuk matriks besar, pengecekan otomatis lewat dualitas LP lebih cepat daripada menebak λ.</p>
  <h4>Keterkaitan</h4><p>Mengurangi 3×4 menjadi 3×3 atau 3×2 sebelum memanggil rumus Bab 7 atau Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji pasangan kolom bersebelahan dan melewatkan kombinasi kolom ujung.</p>
  </details>

  <details>
  <summary><h3>C. Menangani nilai negatif pada seluruh baris atau kolom</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelola matriks yang semua elemennya negatif tanpa kebingungan tanda saat mencari maximin atau membentuk LP.</p>
  <h4>Poin bahasan</h4><p>Mengapa prinsip maximin tetap memilih nilai yang paling dekat dengan nol (mis. -1 lebih baik dari -3); besarnya konstanta geser k.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran k = |min_{i,j} a_{ij}| + 1 menjamin seluruh elemen A' ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser matriks lebih awal agar seluruh elemen positif sebelum menyusun model LP, namun jaga ketelitian tanda saat mengembalikan v = v' - k. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada matriks seluruhnya negatif [[-1, -5], [-4, -2]], maximin baris adalah -4 (baris 2) dan minimax kolom adalah -2 (kolom 2). Dengan k = 6 menjadi [[5, 1], [2, 4]], D = 6, p* = (2/6, 4/6) = (1/3, 2/3), q* = (0,5, 0,5), v' = 3, sehingga v = 3 - 6 = -3,0. Latihan: verifikasi p*^T A = [-3,0, -3,0].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penskalaan nonlinier.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan umum pada Bab 9B ketika seluruh bayaran berformat biaya (negatif).</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai -5 sebagai lebih besar dari -1 akibat mengabaikan tanda negatif.</p>
  </details>

  <details>
  <summary><h3>D. Strategi yang selalu tidak aktif (strictly suboptimal)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar perbaikan bayaran yang dibutuhkan agar suatu strategi non-aktif mulai layak dimainkan.</p>
  <h4>Poin bahasan</h4><p>Konsep celah kelayakan (<em>reduced cost</em> / selisih terhadap v*); interpretasi manajerial untuk inovasi strategi baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pada keseimbangan (p*^T A)_j - v* = δ lebih besar dari 0, maka seluruh elemen kolom j dapat diturunkan hingga δ sebelum kolom j mulai menjadi respons terbaik lawan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selisih δ = (p*^T A)_j - v* untuk baris/kolom non-aktif sebagai ambang evaluasi kelayakan strategi. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada B = [[1, 3, -1], [4, 0, 2]] dengan p* = (1/3, 2/3) dan v* = 1: p*^T B = [3, 1, 1]. Kolom 1 punya selisih δ = 2, sehingga selama bayaran kolom 1 tidak diturunkan lebih dari 2 unit rata-rata, pemain kolom tetap tidak akan memainkannya. Latihan: hitung selisih δ untuk baris 3 yang non-aktif pada matriks C.</p>
  <h4>Batas Cakupan</h4><p>Perubahan simultan beberapa sel sekaligus diuji lebih rinci pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil LP dengan analisis sensitivitas strategis pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan strategi non-aktif tidak akan pernah relevan bahkan ketika lingkungan atau bayaran berubah drastis.</p>
  </details>

  <details>
  <summary><h3>E. Studi kerja penuh matriks persegi panjang 3×4</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuntaskan satu contoh kerja utuh matriks 3×4 dari uji titik pelana hingga verifikasi lima langkah.</p>
  <h4>Poin bahasan</h4><p>Urutan kerja standar: cek titik pelana, eliminasi dominasi, selesaikan submatriks, pulihkan vektor penuh, dan verifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap vektor solusi akhir harus berdimensi penuh (p* ∈ Δ_m, q* ∈ Δ_n) dengan angka 0 di posisi strategi terhapus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti lima langkah baku secara tertib untuk menghindari satu pun strategi terlewat saat memulihkan hasil. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4–§14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal C' adalah matriks C yang ditambah kolom 4 = [4, 4, 3]^T. Cek maximin-minimax (tidak ada titik pelana); hapus baris 3 (didominasi baris 2); hapus kolom 3 dan 4 (didominasi campuran kolom 1 dan 2); selesaikan [[6, 0], [2, 5]] sehingga v* = 10/3, p* = (1/3, 2/3, 0), q* = (5/9, 4/9, 0, 0). Latihan: uji p*^T C' terhadap v* = 10/3 pada kolom 4.</p>
  <h4>Batas Cakupan</h4><p>Kasus tanpa dominasi sama sekali diselesaikan langsung melalui Bab 9–10.</p>
  <h4>Keterkaitan</h4><p>Menutup metode komputasi matriks dan membuka analisis sensitivitas pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan vektor q* berdimensi 2 tanpa menyisipkan kembali angka 0 untuk dua kolom yang dihapus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Analisis sensitivitas dan ketahanan strategi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji seberapa peka p*, q*, dan v* terhadap perubahan nilai pada matriks bayaran A, serta menjelaskan fenomena kontra-intuitif saat menaikkan satu sel bayaran justru mengubah peluang lawan.</p>

  <details>
  <summary><h3>A. Efek perubahan satu sel matriks 2×2 pada p*, q*, dan v*</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung turunan parsial v*, p*, dan q* terhadap salah satu elemen a_{ij} matriks 2×2.</p>
  <h4>Poin bahasan</h4><p>Paradoks teori permainan: menaikkan a_{11} meningkatkan v*, tetapi justru mendorong p_1* berubah berbeda dari intuisi naif dan mengubah q_1*.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk A = [[a, b], [c, d]] dengan D = a - b - c + d: ∂v/∂a = p_1* q_1* ≥ 0 (teorema selubung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi perubahan Δa ke rumus Bab 4B untuk membandingkan perubahan v*, p*, dan q* secara eksak. Rujukan: Osborne (2004) Bab 4 §4.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]] (p*=(0,6, 0,4), q*=(0,5, 0,5), v=1), jika a_{11} naik tipis dari 3 menjadi 3,1: D menjadi 10,1; p* = 6/10,1 = 0,5941 (turun sedikit!), q* = 5/10,1 = 0,4950 (kolom 1 lebih jarang dipilih lawan!), dan v* = (12,4 - 2)/10,1 = 1,0297 (naik sekitar 0,6×0,5×0,1 = 0,0300). Latihan: hitung perubahan jika d naik dari 4 menjadi 4,5.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku lokal selama dukungan tetap tidak berubah (belum muncul titik pelana).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus analitis 2×2 dengan fenomena nyata di tendangan penalti (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan bayaran baris 1 pasti membuat pemain baris menaikkan peluang p_1* (padahal p_1* bisa turun agar lawan tetap tak acuh!).</p>
  </details>

  <details>
  <summary><h3>B. Batas perubahan sebelum titik pelana muncul</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rentang perubahan satu elemen a_{ij} sebelum permainan beralih dari strategi campuran ke strategi murni.</p>
  <h4>Poin bahasan</h4><p>Kondisi ambang beralihnya p* atau q* menjadi 0 atau 1; interpretasi batas kestabilan struktur permainan.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi ke titik pelana terjadi tepat ketika max_i min_j a_{ij} menyentuh min_j max_i a_{ij}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi syarat a ≥ b, c ≥ d, atau kebalikannya sambil memantau tanda pembilang p* dan q*. Rujukan: Tadelis (2013) Bab 4 §4.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[a, -1], [-2, 4]], bila a turun terus dari 3 ke -2: di a = -1, baris 1 adalah [-1, -1] dengan min -1 dan kolom 1 adalah [-1, -2] dengan max -1! Tepat di a ≤ -1 muncul titik pelana pada (-1, -1) dan permainan tidak lagi butuh strategi campuran. Latihan: cari ambang nilai b di mana titik pelana muncul pada [[3, b], [-2, 4]].</p>
  <h4>Batas Cakupan</h4><p>Perubahan serentak banyak sel diuji menggunakan simulasi rentang pada Bab 13D.</p>
  <h4>Keterkaitan</h4><p>Membantu pengambil keputusan memantau indikator kunci di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Terus memakai strategi campuran setelah perubahan pasar sudah memunculkan titik pelana dominan.</p>
  </details>

  <details>
  <summary><h3>C. Biaya kesalahan estimasi peluang (melenceng dari p*)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur seberapa besar kerugian nilai keamanan jika pemain memakai strategi aproksimasi yang meleset δ dari p*.</p>
  <h4>Poin bahasan</h4><p>Fungsi kerugian keamanan Δv(δ) = v* - min_j (p^T A)_j; mengapa kesalahan kecil δ berdampak linear terhadap keamanan jika lawan bereaksi optimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk A1 dengan p = p* + (δ, -δ), p^T A = [1 + 5δ, 1 - 5δ] sehingga jaminan terendah turun menjadi 1 - 5|δ|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung min_j (p^T A)_j untuk beberapa tingkat deviasi δ (mis. 0,05 dan 0,10) guna menilai urgensi presisi eksekusi. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada A1 pemain baris membulatkan p* = (0,6, 0,4) menjadi (0,5, 0,5) (δ = -0,10), jaminan terendahnya jatuh dari 1,0 menjadi 0,5 (turun 50%!). Lawan yang cerdas cukup selalu memilih kolom 1. Latihan: hitung penurunan jaminan bila pemain baris memakai p = (0,65, 0,35).</p>
  <h4>Batas Cakupan</h4><p>Biaya menghadapi lawan tidak rasional (<em>non-equilibrium play</em>) diuraikan pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menegaskan mengapa verifikasi presisi pembulatan sangat penting pada aplikasi bisnis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembulatan peluang sebesar 0,10 selalu aman dan berdampak sepele.</p>
  </details>

  <details>
  <summary><h3>D. Ketidakpastian parameter matriks (robustness check)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kestabilan rekomendasi strategi ketika estimasi elemen matriks bayaran memiliki rentang galat ±ε.</p>
  <h4>Poin bahasan</h4><p>Skenario pesimis (seluruh sel minus ε) vs skenario campuran; uji apakah peringkat dan dukungan strategi tetap bertahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji ketahanan dengan mengevaluasi A_{skenario} di titik ekstrem rentang estimasi dan membandingkan Δp* serta Δv*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel tiga skenario (dasar, pesimis, optimis) untuk dua parameter yang paling tidak pasti pada matriks. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model tendangan penalti PK = [[0,58, 0,95], [0,93, 0,70]], jika peluang gol tendangan Kiri-Kanan meleset turun dari 0,95 menjadi 0,90, hitung ulang: D = 0,58 - 0,90 - 0,93 + 0,70 = -0,55, p_L = -0,23 / -0,55 = 0,4182 (hanya bergeser 0,035 dari 0,3833) dan v = 0,7836. Rekomendasi campuran tetap kokoh! Latihan: uji bila a_{22} naik dari 0,70 menjadi 0,75.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan ketidakpastian probabilistik formal (permainan Bayesian) berada di luar cakupan Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menjembatani model buku teks ke pengambilan keputusan di dunia nyata (Bab 16–17).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan probabilitas optimal hingga enam angka desimal padahal data matriks hanya akurat satu desimal.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan dampak perubahan pada v* melalui teorema selubung</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir cepat perubahan Δv* tanpa menyelesaikan ulang seluruh LP saat satu sel kecil berubah.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi orde pertama Δv* ≈ p_i* q_j* Δa_{ij}; kapan aproksimasi ini akurat dan kapan dukungan berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika perubahan Δa_{ij} cukup kecil sehingga basis optimal LP tidak berubah, ∂v*/∂a_{ij} = p_i* q_j*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan peluang baris i dan kolom j saat ini dengan besaran perubahan sel Δa_{ij} untuk mendapat taksiran cepat Δv*. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 (p*=(0,6, 0,4), q*=(0,5, 0,5)), bila a_{11} naik +0,10, taksiran orde pertama memberi Δv* ≈ 0,6 × 0,5 × 0,10 = +0,0300, sangat dekat dengan hasil eksak +0,0297 pada Bab 13A! Latihan: taksir Δv* bila a_{22} naik +0,20.</p>
  <h4>Batas Cakupan</h4><p>Untuk perubahan besar atau matriks degenerasi, selesaikan ulang model LP secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis sensitivitas dengan alat diagnostik praktis bagi eksekutif.</p>
  <h4>Kesalahan umum</h4><p>Memakai taksiran orde pertama untuk perubahan besar yang memicu titik pelana baru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Mengeksploitasi lawan yang tidak optimal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas dua tujuan berbeda dalam teori permainan: mengamankan nilai v* (maximin) versus memaksimalkan bayaran terhadap lawan yang memiliki bias atau pola tetap (best response).</p>

  <details>
  <summary><h3>A. Strategi keamanan vs respons terbaik (best response)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kapan harus bertahan dengan strategi campuran maximin dan kapan dapat beralih ke strategi murni eksploitasi.</p>
  <h4>Poin bahasan</h4><p>Risiko terbesar eksploitasi: jika lawan menyadari kita beralih, kita kehilangan jaminan keamanan v*.</p>
  <h4>Definisi &amp; notasi</h4><p>BR_1(q) = argmax_i (A q)_i adalah himpunan respons terbaik terhadap distribusi empiris lawan q.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung vektor A q untuk q lawan teramati; bandingkan nilai maksimumnya dengan v* untuk mengukur potensi keuntungan ekstra (<em>exploitation gain</em>). Rujukan: Tadelis (2013) Bab 4 §4.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]] (v* = 1,0), bila lawan terbiasa memilih q = (0,8, 0,2), maka A q = [2,2, -0,8]^T. Memakai p* tetap memberi 0,6(2,2) + 0,4(-0,8) = 1,0, sedangkan beralih ke strategi murni Baris 1 menaikkan harapan menjadi 2,2 (+1,2 poin ekstra!). Latihan: hitung potensi keuntungan bila q = (0,3, 0,7).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan pembelajaran adaptif lawan lintas banyak ronde berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperjelas dilema klasik keamanan vs eksploitasi pada Bab 14B–14C.</p>
  <h4>Kesalahan umum</h4><p>Mengira strategi campuran optimal p* otomatis memaksimalkan bayaran melawan lawan yang bermain buruk.</p>
  </details>

  <details>
  <summary><h3>B. Risiko balik jika lawan beradaptasi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kerugian terburuk jika strategi eksploitasi yang kaku berhasil dibaca lawan.</p>
  <h4>Poin bahasan</h4><p>Perbandingan nilai keamanan p* (v*) terhadap nilai keamanan strategi murni eksploitasi (min baris).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerugian paparan risiko (<em>vulnerability gap</em>) = v* - min_j a_{ij} saat pemain mengunci baris i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bandingkan bonus eksploitasi terhadap kerentanan maksimum sebelum meninggalkan strategi campuran optimal. Rujukan: Osborne (2004) Bab 4 §4.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1, bila pemain baris beralih ke Baris 1 demi mengeksploitasi q = (0,8, 0,2) (potensi +1,2), lalu lawan membaca perubahan itu dan memilih Kolom 2, bayaran jatuh ke -1,0 (rugi 2,0 di bawah v*!). Latihan: hitung kerentanan jika mengunci Baris 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma regret-minimization dinamis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14A dengan perspektif manajemen risiko.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan keuntungan +1,2 terhadap lawan naif diperoleh tanpa risiko sama sekali.</p>
  </details>

  <details>
  <summary><h3>C. Membaca bias empiris lawan dengan uji kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan frekuensi pilihan historis lawan untuk menyusun vektor peluang empiris q_emp.</p>
  <h4>Poin bahasan</h4><p>Hitung frekuensi relatif q_j = n_j / N; waspadai ukuran sampel N kecil yang rawan derau acak.</p>
  <h4>Definisi &amp; notasi</h4><p>q_emp = (n_1 / N, ..., n_n / N) dengan N = Σ n_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menyimpulkan lawan bias hanya dari sedikit putaran; pastikan penyimpangan dari q* cukup besar secara praktis sebelum mengubah strategi. Rujukan: Osborne (2004) Bab 4 §4.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 100 tendangan penalti, bila seorang kiper menyelam ke Kiri 60 kali dan Kanan 40 kali (q_emp = (0,6, 0,4)), pada PK = [[0,58, 0,95], [0,93, 0,70]], menendang ke Kanan memberi 0,93(0,6) + 0,70(0,4) = 0,838 dibanding Kiri 0,728. Latihan: evaluasi kedua aksi bila q_emp = (0,45, 0,55).</p>
  <h4>Batas Cakupan</h4><p>Uji hipotesis statistik formal (chi-kuadrat atau uji z) dibahas di cabang Statistika (Buku 19–23).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju metode permainan fiktif pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengubah strategi secara tergesa-gesa hanya berdasarkan dua kejadian berturut-turut.</p>
  </details>

  <details>
  <summary><h3>D. Strategi campuran parsial (defensive blending)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memadukan strategi keamanan p* dengan respons terbaik untuk menyeimbangkan keuntungan ekstra dan risiko paparan.</p>
  <h4>Poin bahasan</h4><p>Kombinasi cembung p_mix = (1 - α) p* + α BR_1(q_emp) dengan parameter kewaspadaan α ∈ [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi dua metrik untuk setiap α: bayaran melawan q_emp dan nilai keamanan min_j (p_mix^T A)_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih α kecil (mis. 0,2) ketika lawan kemungkinan cepat beradaptasi, atau α besar ketika perilaku lawan kaku dan terikat prosedur. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 dengan q_emp = (0,8, 0,2), jika α = 0,25 maka p_mix = 0,75(0,6, 0,4) + 0,25(1, 0) = (0,7, 0,3). Bayaran melawan q_emp naik dari 1,0 ke 1,30 sementara jaminan terendah hanya turun dari 1,0 ke 0,50. Latihan: hitung kedua metrik untuk α = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Optimasi portofolio utilitas umum bukan bagian buku ini.</p>
  <h4>Keterkaitan</h4><p>Solusi praktis bagi perusahaan atau tim olahraga menghadapi pesaing lambat beradaptasi.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan α ke 1 tanpa memantau reaksi penyesuaian lawan.</p>
  </details>

  <details>
  <summary><h3>E. Kapan harus kembali penuh ke strategi campuran optimal</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan kriteria berhenti eksploitasi apabila lawan mulai menyesuaikan pola pilihannya.</p>
  <h4>Poin bahasan</h4><p>Pemicu kembali ke p*: penurunan rata-rata bayaran aktual mendekati atau di bawah v*, atau pergeseran frekuensi lawan mendekati q*.</p>
  <h4>Definisi &amp; notasi</h4><p>Kembali ke p* ketika kinerja aktual jatuh di bawah v* selama jendela evaluasi yang telah ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan ambang pemicu secara eksplisit sebelum permainan berlangsung untuk menghindari bias emosi saat kalah sesaat. Rujukan: Osborne (2004) Bab 4 §4.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dalam A1 lawan mulai menekan bayaran kita rata-rata turun dari 1,8 menjadi 0,8 di bawah v* = 1,0, segera kembalikan distribusi ke p* = (0,6, 0,4) untuk memulihkan perlindungan maximin. Latihan: buat aturan pemicu 2 kalimat untuk kasus tendangan penalti.</p>
  <h4>Batas Cakupan</h4><p>Analisis bandit multi-lengan berada di luar cakupan Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan dinamika adaptasi dan membuka metode pendekatan numerik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Bertahan di strategi eksploitasi dengan alasan tidak mau mengubah keputusan meski lawan sudah menyesuaikan diri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Aproksimasi iteratif: metode permainan fiktif (Fictitious Play)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan algoritma klasik Brown (1951) yang mengaproksimasi strategi campuran optimal dan nilai permainan secara iteratif hanya dengan menghitung frekuensi kumulatif dan respons terbaik.</p>

  <details>
  <summary><h3>A. Intuisi dan aturan iterasi permainan fiktif</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan aturan iterasi di mana tiap pemain memilih respons terbaik terhadap frekuensi historis pilihan lawan.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi ronde 1; pembaruan cacah pilihan baris dan kolom; penentuan batas bawah dan batas atas nilai permainan di setiap putaran t.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada iterasi t, q^(t) adalah distribusi kumulatif lawan; baris memilih i_t ∈ argmax_i (A q^(t))_i dan kolom memilih j_t ∈ argmin_j (p^(t)^T A)_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel lima kolom (t, pilihan baris, total skor kolom, pilihan kolom, total skor baris) agar perhitungan manual rapi dan mudah diaudit. Rujukan: Osborne (2004) Bab 4 §4.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1 = [[3, -1], [-2, 4]], mulai dari baris memilih i_1 = 1 (skor kolom [3, -1]); kolom merespons nilai terkecil j_1 = 2 (skor baris [-1, 4]). Lanjut ke ronde 2: baris memilih skor terbesar i_2 = 2 (skor kolom akumulatif [1, 3]). Latihan: lanjutkan iterasi hingga t = 4.</p>
  <h4>Batas Cakupan</h4><p>Teorema konvergensi Robinson (1951) dikutip sebagai fakta teoretis tanpa pembuktian teknis panjang.</p>
  <h4>Keterkaitan</h4><p>Alternatif konseptual dari LP ketika pembaca ingin memahami dinamika penemuan ekuilibrium.</p>
  <h4>Kesalahan umum</h4><p>Menghapus riwayat ronde sebelumnya (<em>memoryless</em>) padahal permainan fiktif memakai akumulasi frekuensi penuh.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung batas bawah dan batas atas v* per iterasi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengapit nilai permainan sebenarnya v* di setiap langkah t menggunakan skor rata-rata kumulatif.</p>
  <h4>Poin bahasan</h4><p>Batas bawah v_L^(t) = min_j (akumulasi kolom_j) / t; batas atas v_U^(t) = max_i (akumulasi baris_i) / t.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu berlaku v_L^(t) ≤ v* ≤ v_U^(t) dan lebar selang galat e_t = v_U^(t) - v_L^(t) menyusut menuju nol seiring t membesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau lebar selang e_t untuk menentukan kapan iterasi sudah cukup dekat dengan solusi sesungguhnya. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan A1 pada t = 2: akumulasi kolom [1, 3] memberi v_L^(2) = 1/2 = 0,5; akumulasi baris setelah kolom memilih j_2 = 1 adalah [2, 2] memberi v_U^(2) = 2/2 = 1,0. Jadi 0,5 ≤ v* ≤ 1,0 dengan celah 0,5! Latihan: hitung batas pada t = 3 dan t = 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak dipakai untuk menggantikan presisi penuh solver LP pada aplikasi kritis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode ketaksamaan minimax lemah dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata skor satu ronde terakhir alih-alih membagi akumulasi skor dengan t.</p>
  </details>

  <details>
  <summary><h3>C. Kecepatan konvergensi dan syarat berhenti</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai mengapa permainan fiktif cocok untuk intuisi dan taksiran cepat tetapi lambat untuk presisi tinggi.</p>
  <h4>Poin bahasan</h4><p>Laju konvergensi sublinear tipikal O(1/√t) atau lebih lambat; kapan harus berhenti dan beralih ke LP.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria berhenti standar: hentikan saat v_U^(t) - v_L^(t) ≤ ε (mis. ε = 0,05).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan batas maksimum iterasi t_max sejak awal supaya komputasi tidak berjalan terlalu lama. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A1, mencapai celah 0,5 hanya butuh beberapa langkah, tetapi menekan celah hingga di bawah 0,01 dapat membutuhkan ratusan putaran, jauh lebih lambat dibanding rumus Bab 4B yang selesai dalam satu langkah. Latihan: bandingkan jumlah langkah metode fiktif vs LP untuk matriks 3×3.</p>
  <h4>Batas Cakupan</h4><p>Modifikasi algoritma CFR modern untuk permainan pohon besar di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca memilih alat yang tepat pada kerangka keputusan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan lima iterasi pertama sudah menghasilkan vektor peluang tepat hingga 4 desimal.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan konvergensi rata-rata vs putaran terakhir</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa yang mendekati ekuilibrium (p*, q*) adalah frekuensi rata-rata kumulatif, bukan aksi putaran terakhir.</p>
  <h4>Poin bahasan</h4><p>Mengapa pilihan ronde demi ronde terus berosilasi tanpa pernah berhenti pada satu aksi murni.</p>
  <h4>Definisi &amp; notasi</h4><p>p_est^(t) = (jumlah pilihan tiap baris selama 1..t) / t; q_est^(t) = (jumlah pilihan tiap kolom selama 1..t) / t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung proporsi kumulatif di akhir iterasi untuk membaca taksiran strategi campuran. Rujukan: Osborne (2004) Bab 4 §4.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam A1, aksi baris terus melompat antara 1 dan 2, namun proporsi kumulatifnya perlahan mendekati 60% baris 1 dan 40% baris 2 (p* = (0,6, 0,4)). Latihan: hitung p_est^(4) dari hasil latihan Bab 15A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dinamika replikator biologi evolusioner.</p>
  <h4>Keterkaitan</h4><p>Menegaskan hubungan antara permainan fiktif dan tafsir frekuensi jangka panjang pada Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil pilihan terakhir pada putaran ke-t sebagai solusi optimal.</p>
  </details>

  <details>
  <summary><h3>E. Kaitan permainan fiktif dengan simulasi komputer sederhana</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan prosedur tabel manual ke dalam logika perulangan (<em>loop</em>) komputer yang sangat ringkas.</p>
  <h4>Poin bahasan</h4><p>Alur pseudokode 6 baris: inisialisasi vektor nol, pilih argmax, tambah vektor kolom, pilih argmin, tambah vektor baris, perbarui selang v.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas satu iterasi hanya O(m + n) operasi penjumlahan vektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan keluaran terbaik (v_L terbesar dan v_U terkecil sepanjang 1..t) sebagai batas paling ketat yang pernah dicapai. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 1.000 iterasi yang hanya memakan waktu milidetik, simulasi permainan fiktif pada M (Bab 9) langsung memverifikasi bahwa v* berada di sekitar 0,54. Latihan: tuliskan 5 baris pseudokode permainan fiktif untuk matriks m×n.</p>
  <h4>Batas Cakupan</h4><p>Implementasi kode produksi lengkap dibahas ringkas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup metode komputasi dan mengantar pembaca ke tiga bab studi kasus nyata (Bab 16–18).</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui batas terbaik v_L_max dan v_U_min sehingga batas akhir justru sedikit lebih longgar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus olahraga dan keamanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan seluruh perangkat strategi campuran ke dua domain nyata berisiko tinggi: tendangan penalti sepak bola dan patroli inspeksi keamanan.</p>

  <details>
  <summary><h3>A. Tendangan penalti sepak bola (matriks 2×2)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan interaksi penendang dan penjaga gawang sebagai permainan nol-jumlah 2×2 dan menghitung distribusi optimalnya.</p>
  <h4>Poin bahasan</h4><p>Asumsi data peluang gol P(gol | arah tendang, arah selam); interpretasi strategi campuran alami dalam olahraga profesional.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks peluang gol PK = [[0,58, 0,95], [0,93, 0,70]] dengan baris {Kiri, Kanan} (penendang) dan kolom {Kiri, Kanan} (kiper).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Bab 4B untuk menghitung peluang tendang optimal p*, peluang selam kiper q*, dan peluang gol ekuilibrium v*. Rujukan: Osborne (2004) Bab 4 §4.3.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 0,58 - 0,95 - 0,93 + 0,70 = -0,60. Maka p_L = (0,70 - 0,93) / (-0,60) = 0,3833, p_R = 0,6167; q_L = (0,70 - 0,95) / (-0,60) = 0,4167, q_R = 0,5833; peluang gol v* = (0,58×0,70 - 0,95×0,93) / (-0,60) = 0,7958 (79,58%). Latihan: verifikasi peluang gol jika penendang memilih Kiri atau Kanan melawan q*.</p>
  <h4>Batas Cakupan</h4><p>Aksi tendangan ke tengah (<em>chip/center</em>) yang membentuk 3×3 dibahas sebagai latihan perluasan pada Bab 16B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 4B dan Bab 13A dalam konteks nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira penendang harus selalu menendang ke arah yang memberi angka tertinggi pada salah satu sel.</p>
  </details>

  <details>
  <summary><h3>B. Perluasan ke tiga arah (Kiri, Tengah, Kanan)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dan menguji matriks 3×3 untuk tendangan penalti dengan menambahkan opsi Tengah.</p>
  <h4>Poin bahasan</h4><p>Mengapa penambahan opsi ketiga mengubah frekuensi sisi kuat; pemeriksaan dominasi sebelum memanggil LP.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks 3×3 dengan baris dan kolom {Kiri, Tengah, Kanan}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji lebih dulu apakah Tengah didominasi campuran Kiri dan Kanan; jika tidak, formulasikan LP Bab 9–10. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika opsi Tengah menghasilkan peluang gol [0,85, 0,20, 0,85] saat kiper menyelam Kiri, Diam, atau Kanan, opsi Tengah memaksa kiper sesekali tetap diam di tengah (menurunkan tekanan di sudut). Latihan: uji apakah baris Tengah [0,85, 0,20, 0,85] didominasi campuran Kiri dan Kanan dari PK.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran psikologis tekanan stadion tidak dimodelkan dalam matriks dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 16A dengan metode dominasi (Bab 3) dan LP (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menghapus opsi Tengah secara naif hanya karena peluang gol saat kiper diam sangat kecil (0,20).</p>
  </details>

  <details>
  <summary><h3>C. Permainan inspeksi keamanan dan patroli terbatas</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan alokasi petugas inspeksi pada dua atau tiga gerbang rawan sebagai permainan penyerang-pembela.</p>
  <h4>Poin bahasan</h4><p>Struktur bayaran pembela (nilai aset terselamatkan atau kerugian dicegah); keterbatasan anggaran satu tim patroli.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ada n lokasi dengan nilai kerugian L_j saat lolos dan peluang tangkap 100% saat dijaga, strategi acak optimal menjaga lokasi penting lebih sering.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks kerugian bagi penyerang, cari nilai keamanan maksimum melalui aljabar 2×2 atau LP. Rujukan: Tadelis (2013) Bab 3 §3.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua gerbang (A bernilai 6, B bernilai 4). Jika dijaga dan diserang = 0; lolos di A = -6; lolos di B = -4. Matriks pembela = [[0, -4], [-6, 0]]. D = 10, p_A = 6/10 = 0,6, p_B = 0,4, q_A = 0,4, q_B = 0,6, v = -2,4. Hebatnya, peluang lolos penyerang tepat menyamakan kerugian harapan di kedua gerbang! Latihan: ubah nilai gerbang A menjadi 8 dan hitung ulang p_A, p_B, dan v.</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan keamanan multi-agen kompleks (<em>Stackelberg Security Games</em>) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa pengacakan berimbang penting pada operasi publik.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan patroli 100% di gerbang bernilai 6 sehingga gerbang bernilai 4 dieksploitasi tanpa batas (kerugian -4 alih-alih -2,4).</p>
  </details>

  <details>
  <summary><h3>D. Pelajaran tentang prediktabilitas dan disiplin eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan hambatan psikologis manusia dalam menjalankan strategi acak sejati di lapangan.</p>
  <h4>Poin bahasan</h4><p>Bias anti-pengulangan manusia (enggan memilih dua kali sama berturut-turut); solusi alat bantu pengacak objektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan strategi campuran menuntut realisasi independen tanpa ketergantungan pada pilihan putaran sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasikan penggunaan generator angka acak sederhana (dadu, aplikasi, atau tabel urutan acak) agar pelaksana terbebas dari bias kognitif. Rujukan: Osborne (2004) Bab 4 §4.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang penendang penalti dengan p_L = 0,38 cenderung mengurangi tendangan Kiri setelah gagal sekali, sehingga membuat kiper mudah menebak arah berikutnya. Dengan prosedur acakan terstruktur, frekuensi jangka panjang terjaga mendekati 38%:62%. Latihan: rancang mekanisme acak sederhana memakai jam detik untuk p = (0,6, 0,4).</p>
  <h4>Batas Cakupan</h4><p>Analisis psikologi perilaku permainan bukan fokus teknis buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori independensi (Bab 1E) dengan implementasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan intuisi bebas manusia untuk bertindak acak padahal manusia cenderung terlalu sering berganti pilihan.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi risiko hasil tunggal pada studi kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kepada pemangku kepentingan mengapa keputusan optimal tetap dapat menghasilkan kegagalan dalam satu kejadian tunggal.</p>
  <h4>Poin bahasan</h4><p>Distingsi mutu proses keputusan (ekspektasi v*) vs keberuntungan hasil tunggal (varians).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada PK dengan v* = 0,7958, simpangan baku per tendangan adalah √(0,7958 × 0,2042) = 0,4031.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan selalu peluang sukses bersama varians atau rentang wajar hasil ketika mempresentasikan rekomendasi acak. Rujukan: Tadelis (2013) Bab 2 §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Kegagalan 1 penalti tidak membuktikan strategi campuran 38%:62% salah, sebab sekitar 20,42% penalti memang gagal meski kedua pihak bermain optimal. Latihan: hitung peluang gagal tepat 2 kali dari 5 penalti independen pada v* = 0,7958.</p>
  <h4>Batas Cakupan</h4><p>Statistika inferensial penuh tidak diperluas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjaga komunikasi analitis yang jujur antara analis dan pengambil keputusan.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan model optimal setelah satu kejadian buruk yang memang masih dalam rentang probabilitas wajar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi kasus bisnis, promosi, dan harga</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep permainan jumlah-konstan dan strategi campuran pada persaingan promosi dua perusahaan, peluncuran iklan, serta penetapan harga berkala.</p>

  <details>
  <summary><h3>A. Perebutan pangsa pasar 100% antara dua merek</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan kampanye promosi dua pesaing langsung sebagai permainan jumlah-konstan dan menerjemahkannya ke nol-jumlah.</p>
  <h4>Poin bahasan</h4><p>Pilihan strategi {Diskon, Iklan}; pergeseran pusat pangsa 50%; interpretasi keunggulan struktural v*.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika total pangsa = 100%, selisih pangsa A terhadap 50% membentuk matriks nol-jumlah A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konversi Bab 5A, selesaikan dengan Bab 4B, lalu kembalikan ke satuan pangsa pasar persentase. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika matriks pangsa Merek 1 adalah [[53, 49], [48, 54]], pengurangan 50 menghasilkan tepat A1 = [[3, -1], [-2, 4]]. Solusi optimal: p* = (0,6 Diskon, 0,4 Iklan), q* = (0,5 Diskon, 0,5 Iklan), sehingga Merek 1 mengamankan rata-rata 51% pangsa pasar dan Merek 2 mendapat 49%. Latihan: tafsirkan makna bila v = -1%.</p>
  <h4>Batas Cakupan</h4><p>Model oligopoli harga kontinu (Bertrand/Cournot) bukan cakupan Buku 40.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 4B dan Bab 5A dalam bisnis ritel.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan respons pesaing dengan hanya memilih strategi berangka tertinggi pada satu kolom saja.</p>
  </details>

  <details>
  <summary><h3>B. Alokasi waktu iklan televisi (media buying 2×3)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan pemilihan jadwal slot iklan bersaing menggunakan metode grafik 2×n.</p>
  <h4>Poin bahasan</h4><p>Skenario dua pilihan produk/kampanye melawan tiga pilihan jam tayang pesaing.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks 2×3 menggambarkan tambahan pangsa pemirsa dibandingkan slot standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dominasi lebih dulu; bila tidak tereduksi, terapkan selubung bawah Bab 6 untuk menentukan proporsi penayangan p*. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Memakai angka B = [[1, 3, -1], [4, 0, 2]] (dalam poin persentase rating), pengiklan baris membagi anggaran 1/3 di Kampanye 1 dan 2/3 di Kampanye 2 untuk menjamin minimal +1 poin rating terhadap ketiga jadwal pesaing. Pesaing cukup mengacak jadwal 2 dan 3 dengan porsi 50:50. Latihan: cek dampak bila pengiklan baris hanya menayangkan Kampanye 1.</p>
  <h4>Batas Cakupan</h4><p>Efek kumulatif kesadaran merek jangka panjang tidak dimasukkan ke model statis ini.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6A–6D ke masalah pemasaran.</p>
  <h4>Kesalahan umum</h4><p>Membagi rata anggaran 50:50 pada kedua kampanye padahal 1/3:2/3 jauh lebih aman.</p>
  </details>

  <details>
  <summary><h3>C. Diskon acak periodik (strategic price randomization)</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami alasan ekonomi mengapa ritel sering memberikan promosi kilat dengan jadwal yang sulit ditebak.</p>
  <h4>Poin bahasan</h4><p>Mencegah pesaing melakukan pencocokan harga otomatis secara prediktif; stabilitas margin jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai harapan margin = E(p*, q*) lebih tinggi daripada harga statis yang mudah dipotong tipis pesaing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan kalender promosi dengan proporsi acak p* yang dikunci bulanan dan evaluasi margin rata-rata kuartalan. Rujukan: Osborne (2004) Bab 4 §4.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika margin bersih perang diskon mengikuti matriks nol-jumlah [[2, 8], [6, 1]] (jutaan rupiah per pekan), D = 2-8-6+1 = -11, p* = (5/11, 6/11) ≈ (0,455, 0,545), q* = (7/11, 4/11), dan v* = (2 - 48) / (-11) = 4,18 juta/pekan (jauh lebih tinggi daripada batas keamanan murni maximin = 2 juta!). Latihan: bandingkan hasil ini dengan mengunci diskon setiap minggu.</p>
  <h4>Batas Cakupan</h4><p>Elastisitas permintaan konsumen akhir tidak dimodelkan secara kontinu di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 16D (disiplin acakan) dengan strategi penetapan harga.</p>
  <h4>Kesalahan umum</h4><p>Mengumumkan jadwal tanggal diskon tetap berulang setiap bulan sehingga pesaing selalu memotong harga sehari sebelumnya.</p>
  </details>

  <details>
  <summary><h3>D. Memasukkan batasan operasional dan minimal pemesanan</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan rekomendasi peluang p* agar tetap realistis terhadap kontrak dan kapasitas fisik.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan eksekusi strategi campuran kontinu; pembulatan bertahap dan pengawasan celah keamanan (Bab 13C).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika kontrak membatasi p_i ≥ p_{min}, tambahkan kendala tersebut langsung ke model LP Bab 9A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji apakah batasan operasional menurunkan nilai keamanan v* secara signifikan (nilai biaya kendala operasional). Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kontrak produksi pada Merek 1 (Bab 17A) memaksa p_1 ≤ 0,5 alih-alih 0,6, pangsa keamanan turun dari 51% menjadi 50,5% (biaya kontrak = 0,5 poin pangsa pasar!). Latihan: hitung ulang nilai keamanan bila kontrak memaksa p_1 = 0,4.</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan logistik rinci berada di rumpun optimasi terapan lain.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9A dengan kendala nyata bisnis.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kendala kontrak saat mempresentasikan angka p* ke tim operasional.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan umum mengasumsikan persaingan selalu nol-jumlah</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali situasi bisnis di mana kedua pesaing dapat sama-sama untung atau sama-sama rugi sehingga model nol-jumlah tidak tepat.</p>
  <h4>Poin bahasan</h4><p>Uji jumlah u_1 + u_2 di setiap sel; contoh perang harga destruktif yang menurunkan total laba industri.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika u_1(i, j) + u_2(i, j) berubah drastis antar sel, model nol-jumlah tidak sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan pemeriksaan jumlah bayaran kedua pihak sebelum menerapkan metode maximin-minimax Buku 40. Rujukan: Tadelis (2013) Bab 3 §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Perang harga ekstrem bisa menurunkan laba kedua merek dari (50, 50) menjadi (10, 10). Karena total laba turun dari 100 ke 20, ini bukan permainan jumlah-konstan dan tidak boleh dimodelkan dengan rumus Buku 40. Latihan: sebutkan dua contoh kompetisi bisnis yang benar-benar mendekati jumlah-konstan.</p>
  <h4>Batas Cakupan</h4><p>Teori oligopoli non-nol-jumlah dibahas di buku ekonomi mikro lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan disiplin batas cakupan agar model tidak disalahgunakan.</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh kasus bisnis menjadi nol-jumlah semata demi kemudahan rumus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Alur kerja terpadu, komputasi, dan penutup buku</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh prosedur pemilihan metode menjadi satu diagram keputusan operasional, ringkasan logika komputasi, daftar periksa verifikasi akhir, dan transisi menuju materi keputusan lanjutan.</p>

  <details>
  <summary><h3>A. Diagram alir pemilihan metode solusi</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan metode tercepat dan paling akurat untuk sebarang matriks permainan baru dalam waktu singkat.</p>
  <h4>Poin bahasan</h4><p>Urutan 5 gerbang: (1) uji nol-jumlah, (2) uji titik pelana, (3) eliminasi dominasi, (4) cek ukuran 2×2 / 2×n / m×2, (5) LP & dualitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan pasti setiap kasus berhingga A ∈ R^{m×n} ke tepat satu metode solusi eksak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan melompat langsung ke langkah 5 sebelum menyelesaikan uji cepat langkah 1 sampai 4. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.3–§14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji alur pada tiga matriks: (a) [[5, 3], [2, 1]] berhenti di langkah 2 (titik pelana = 3); (b) C (3×3) tereduksi di langkah 3 ke 2×2 dan selesai di langkah 4 (v = 10/3); (c) M (3×3) lolos sampai langkah 5 dan diselesaikan LP (v = 0,5435). Latihan: tentukan gerbang berhenti bagi matriks B (2×3).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup permainan n pemain (n ≥ 3) atau permainan informasi tak lengkap.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh alur kerja Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan gerbang 2 (uji titik pelana) sehingga rumus 2×2 mengeluarkan peluang negatif.</p>
  </details>

  <details>
  <summary><h3>B. Sketsa logika solver LP di spreadsheet dan Python</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi masukan LP yang bersih untuk dijalankan di lembar kerja atau pustaka komputasi.</p>
  <h4>Poin bahasan</h4><p>Struktur sel keputusan x_i, vektor jumlah Σ x_i, matriks perkalian A'^T x ≥ 1, dan pemulihan nilai v = 1/Z* - k.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan presisi numerik penuh tanpa pembulatan dini di langkah antara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan metode simpleks (atau HiGHS pada pustaka modern) untuk menjamin solusi optimal global dan mengekstrak variabel dual y* secara bersamaan. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M (k = 3), masukan Python berupa fungsi linprog dengan objektif [1, 1, 1], batas -M'^T x ≤ -1, dan x ≥ 0 langsung memberi Z* = 0,2822, v = 0,5435, p* = [0,3043, 0,3696, 0,3261], serta q* = [0,3261, 0,3696, 0,3043]. Latihan: petakan variabel dan kendala yang sama ke lima baris spreadsheet.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan pustaka pemrograman tertentu secara ekstensif agar blueprint tetap agnostik alat.</p>
  <h4>Keterkaitan</h4><p>Mendukung otomasi perhitungan untuk Bab 9, 10, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan tanda negatif saat mengubah kendala ≥ menjadi format ≤ pada fungsi solver.</p>
  </details>

  <details>
  <summary><h3>C. Daftar periksa verifikasi 6 poin sebelum dipakai</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan pemeriksaan kualitas menyeluruh atas setiap solusi strategi campuran sebelum dilaporkan.</p>
  <h4>Poin bahasan</h4><p>Enam poin: (1) p_i, q_j ≥ 0; (2) Σ p_i = Σ q_j = 1; (3) min(p^T A) = v; (4) max(A q) = v; (5) p^T A q = v; (6) complementary slackness terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi pembulatan numerik standar adalah ≤ 0,001 untuk v dan ≤ 0,0005 untuk jumlah peluang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap poin lulus atau gagal; satu saja poin gagal menandakan ada galat tanda, pergeseran k, atau kendala yang terlewat. Rujukan: Osborne (2004) Bab 4 §4.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh contoh utama buku ini (A1, B, C, MP, RPS, M, PK) telah melewati enam poin ini tanpa satu pun selisih melebihi 0,0005. Latihan: rancang templat audit 6 baris untuk tugas akhir mahasiswa.</p>
  <h4>Batas Cakupan</h4><p>Uji ketahanan data ±ε dilakukan terpisah melalui Bab 13D.</p>
  <h4>Keterkaitan</h4><p>Standar mutu akhir yang menyatukan Bab 4D, Bab 8A, dan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan solusi benar hanya karena Σ p_i = 1 tanpa mengecek batas keamanan baris dan kolom.</p>
  </details>

  <details>
  <summary><h3>D. Ringkasan kesalahan paling sering lintas bab</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan menghindari sepuluh jebakan teknis tersering dalam penyelesaian strategi campuran.</p>
  <h4>Poin bahasan</h4><p>Jebakan tanda negatif, lupa mengurangkan pergeseran k, salah menukar baris-kolom pada metode oddment, memakai grafik selubung terbalik, dan salah memaknai nilai harapan v sebagai hasil pasti tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kumpulan aturan pencegahan cepat berbasis pengalaman komputasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ringkasan ini sebagai panduan koreksi cepat sebelum ujian atau peninjauan laporan teknis. Rujukan: Hillier & Lieberman (2021) Bab 14 §14.3–§14.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga kesalahan teratas yang paling sering mengacaukan jawaban: (1) memakai rumus 2×2 pada permainan bertitik pelana (mis. [[5, 3], [2, 1]]); (2) lupa mengurangi k saat mengembalikan v dari LP (mis. melaporkan 3,5435 alih-alih 0,5435 pada M); (3) mengambil selubung atas untuk pemain baris pada grafik 2×n. Latihan: sebutkan dua kesalahan yang paling sering terjadi saat memodelkan matriks 3×4.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kesalahan statistik atau inferensi sampel.</p>
  <h4>Keterkaitan</h4><p>Menegaskan konsistensi pedagogis seluruh 18 bab.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hafalan rumus tanpa memahami alasan geometris dan dualitasnya.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan ke cabang keputusan dan teori permainan lanjut</h3></summary>

  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan langkah belajar berikutnya setelah menuntaskan strategi campuran nol-jumlah.</p>
  <h4>Poin bahasan</h4><p>Hubungan Buku 40 dengan konsep dasar permainan (Buku 39), keputusan berisiko (Buku 37), pohon keputusan (Buku 38), dan perluasan ke permainan bukan nol-jumlah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga arah pengembangan utama: permainan bimatriks (Nash umum), permainan berurutan (<em>extensive form</em>), dan permainan informasi tak lengkap (Bayesian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih arah lanjutan sesuai domain terapan pembaca (ekonomi, keamanan siber, optimasi jaringan, atau kecerdasan buatan). Rujukan: Tadelis (2013) Bab 3–4; Osborne (2004) Bab 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca yang ingin mendalami tendangan penalti atau perang harga asimetris dapat melanjutkan ke permainan bukan nol-jumlah; pembaca operasi industri dapat memperdalam formulasi LP stokastik. Latihan: rumuskan satu masalah nyata di bidang kerja Anda yang melampaui asumsi nol-jumlah Buku 40.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian rumpun 06. Analisis Keputusan dan Permainan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 40 secara utuh kembali ke peta seri Matematika Terapan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus maximin-minimax secara otomatis pada masalah koordinasi menang-menang yang memerlukan ekuilibrium Nash umum.</p>
  </details>

</details>
