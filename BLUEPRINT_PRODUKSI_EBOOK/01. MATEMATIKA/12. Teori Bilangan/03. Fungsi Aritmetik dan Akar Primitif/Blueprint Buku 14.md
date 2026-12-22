<h1>Pecahan Desimal Periodik dan Periode Primitif</h1>

<p>Cetak biru ini merancang buku <strong>Pecahan Desimal Periodik dan Periode Primitif</strong> (Buku 14, Cabang 12. Teori Bilangan, Rumpun 03. Fungsi Aritmetik dan Akar Primitif). Buku ini menguraikan secara sistematis mekanisme pengulangan digit desimal, kriteria desimal berhenti (m = 2^a·5^b) dan panjang digit max(a, b), panjang periode sebagai keterbagian 10^t − 1 dan ordo ord_m(10), prima periode penuh dan bilangan siklik, periode primitif pada pangkat prima p^k, konversi desimal berulang ke pecahan biasa, panjang awalan tak berulang pada desimal campuran, penyebut gabungan via lcm, taksiran batas atas λ(m') dan batas bawah logaritmik, Teorema Midy, daftar kesalahan umum, latihan bertingkat, aplikasi digit ke-N dan audit salah ketik, struktur subgrup sisa dan koset ⟨10⟩, serta kajian kasus lengkap tabel periode penyebut prima p ≤ 47.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Ordo bilangan, akar primitif, dan teori indeks dibahas pada Buku 13. Buku 14 menutup Rumpun 03 dan menjembatani syarat periode penuh (10^{(p-1)/2} ≡ −1 mod p) menuju Rumpun 04 (Buku 15–19: Residu Kuadratik dan Resiprokusi Kuadratik).</p>

<h2>Daftar Bab Buku 14</h2>
<ol>
<li>Bab 1: Gagasan desimal berulang (6 subbab)</li>
<li>Bab 2: Desimal berhenti dan berulang (5 subbab)</li>
<li>Bab 3: Panjang periode pecahan (5 subbab)</li>
<li>Bab 4: Hubungan periode dan ordo sepuluh (6 subbab)</li>
<li>Bab 5: Periode maksimum (5 subbab)</li>
<li>Bab 6: Periode primitif (5 subbab)</li>
<li>Bab 7: Mengubah desimal berulang menjadi pecahan (6 subbab)</li>
<li>Bab 8: Desimal dengan awalan tak berulang (5 subbab)</li>
<li>Bab 9: Periode pada penyebut gabungan (5 subbab)</li>
<li>Bab 10: Batas atas dan bawah panjang periode (5 subbab)</li>
<li>Bab 11: Tabel pecahan dan periode (5 subbab)</li>
<li>Bab 12: Kesalahan umum desimal periodik (5 subbab)</li>
<li>Bab 13: Latihan pecahan berhenti (5 subbab)</li>
<li>Bab 14: Latihan periode (5 subbab)</li>
<li>Bab 15: Soal cerita siklus angka desimal (5 subbab)</li>
<li>Bab 16: Heuristik perbandingan periode pecahan besar (5 subbab)</li>
<li>Bab 17: Periode dan struktur sisa (5 subbab)</li>
<li>Bab 18: Kajian kasus tabel periode penyebut prima (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan desimal berulang</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan mekanisme kemunculan pengulangan digit pada pembagian bersusun pecahan a/m melalui prinsip sarang merpati pada sisa pembagian.</p>

  <details>
  <summary><h3>A. Sisa pembagian berulang pada pembagian bersusun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa setiap bilangan rasional a/m menghasilkan ekspansi desimal berhenti atau berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa r_k selalu berada pada rentang {0, 1, ..., m−1}</li>
    <li>Jika r_k = 0 maka desimal berhenti</li>
    <li>Jika r_k ≠ 0, paling banyak setelah m−1 langkah satu sisa wajib terulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pembagian bersusun 1/m, sisa langkah ke-k diberikan oleh r_k = 10^k mod m. Begitu r_j = r_i (j > i), seluruh digit sesudahnya mengulang blok antara langkah i dan j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Lakukan pembagian bersusun 10·r_{k-1} = q_k·m + r_k.</li>
    <li>Catat sisa r_k pada setiap langkah.</li>
    <li>Berhenti saat r_k = 0 (berhenti) atau r_k pernah muncul sebelumnya (berulang).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 1/7: sisa berurut 1→3→2→6→4→5→1, sehingga blok digit 142857 berulang terus: 0,142857142857.... Latihan: telusuri urutan sisa 1/13 hingga kembali ke 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas basis 10 standar; basis b ≠ 10 disinggung sekilas sebagai wawasan.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: pembagian bersisa dan kongruensi Buku 06 serta ordo Buku 13. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti mencari pengulangan berdasarkan satu digit hasil bagi yang sama (mis. '0') alih-alih sisa pembagian r_k yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Notasi garis atas (vinculum) dan panjang periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan penulisan blok berulang dan membedakan awalan tak berulang dari blok periodik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi 0,a_1...a_s(b_1...b_t) atau garis atas pada blok berulang</li>
    <li>Blok berulang terkecil disebut periode primitif (repetend)</li>
    <li>Mengapa 0,(33) bukan penulisan baku untuk 1/3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi desimal periodik baku ditulis dengan s digit awalan tak berulang (s ≥ 0) dan t digit blok berulang terkecil (t ≥ 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi posisi sisa pertama yang terulang kembali.</li>
    <li>Tulis digit sebelum posisi itu sebagai awalan.</li>
    <li>Beri tanda kurung/garis atas hanya pada satu siklus terpendek.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/3 = 0,(3) memiliki s = 0, t = 1; 1/6 = 0,1(6) memiliki s = 1, t = 1; 1/11 = 0,(09) memiliki s = 0, t = 2. Latihan: tuliskan 1/12 dan 1/14 dalam notasi baku beserta nilai (s, t).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada notasi baku; ambiguitas 0,(9) = 1 dibahas sebagai catatan konvergensi di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Standar notasi dipakai di seluruh Bab 2–18. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 1/11 = 0,0(90) sehingga keliru mencatat ada awalan 1 digit (padahal 1/11 periodik murni 0,(09)).</p>

  </details>

  <details>
  <summary><h3>C. Desimal periodik murni vs. periodik campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pecahan yang langsung berulang sejak digit pertama dari pecahan yang memiliki awalan tak berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periodik murni: s = 0 (gcd(m, 10) = 1)</li>
    <li>Periodik campuran: s ≥ 1 (m memuat faktor 2 atau 5 sekaligus faktor lain)</li>
    <li>Desimal berhenti: t = 0 (m = 2^a·5^b)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pecahan tereduksi 1/m tergolong desimal berhenti jika m = 2^a·5^b, periodik murni jika gcd(m, 10) = 1, dan periodik campuran pada kasus lainnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan pecahan sudah dalam bentuk paling sederhana.</li>
    <li>Faktorkan penyebut m untuk melihat ada-tidaknya faktor 2, 5, dan prima lain.</li>
    <li>Klasifikasikan ke dalam salah satu dari tiga kategori.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/25 = 0,04 (berhenti); 1/7 = 0,(142857) (periodik murni); 1/6 = 0,1(6) (periodik campuran). Latihan: klasifikasikan 1/15, 1/16, 1/21, dan 1/22.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku setelah pecahan disederhanakan; mis. 3/6 = 1/2 (berhenti), bukan campuran!</p>

  <h4>Keterkaitan</h4>
  <p>Kaitan langsung dengan Bab 2 dan Bab 8. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklasifikasikan 3/15 sebagai periodik campuran karena melihat penyebut 15 (padahal 3/15 = 1/5 = 0,2 berhenti).</p>

  </details>

  <details>
  <summary><h3>D. Batas atas kasar panjang periode t ≤ m−1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dengan prinsip sarang merpati bahwa panjang periode 1/m tidak pernah melampaui m−1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ada tepat m−1 sisa tak nol {1, ..., m−1}</li>
    <li>Kasus ekstrem ketika semua m−1 sisa dikunjungi (p = 7, 17, 19, 23, 29)</li>
    <li>Kasus ketika periode jauh lebih kecil (p = 37 → t = 3)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat m ≥ 2, panjang periode desimal 1/m selalu memenuhi 0 ≤ t ≤ m−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung jumlah kemungkinan sisa tak nol = m−1.</li>
    <li>Jika sisa 0 tidak pernah muncul, maksimal dalam m langkah pasti ada sisa berulang.</li>
    <li>Selisih kedua indeks kemunculan memberikan t ≤ m−1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 1/13, batas atas kasar adalah 12, tetapi periode sebenarnya hanya t = 6 (separuh batas atas). Untuk 1/7, t = 6 tepat mencapai batas atas 7−1. Latihan: cek batas atas dan periode aktual untuk 1/37.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas ketat t | φ(m') dibahas mendalam pada Bab 3 dan Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung menuju konsep periode penuh di Bab 5. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira t selalu sama dengan m−1 untuk setiap bilangan prima p.</p>

  </details>

  <details>
  <summary><h3>E. Latihan penelusuran sisa dan digit pembagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian mengonversi pecahan sederhana ke bentuk desimal sekaligus mencatat pola sisanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penelusuran 1/11, 1/9, dan 1/37</li>
    <li>Pencatatan pasangan (digit, sisa) tiap langkah</li>
    <li>Verifikasi ulang lewat perkalian (10^t − 1) × 0,blok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola digit berulang 1/m untuk gcd(m, 10) = 1 dapat dicek dengan mengalikan blok berulang terhadap m untuk menghasilkan tepat 10^t − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bagi bersusun 1 oleh m sampai sisa kembali ke 1.</li>
    <li>Ambil bilangan bulat B dari blok digit berulang.</li>
    <li>Periksa apakah m × B = 10^t − 1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 1/37: 100/37=2 sisa 26, 260/37=7 sisa 1 → 0,(027). Uji balik: 37 × 27 = 999 = 10^3 − 1! Latihan: uji balik hasil 1/41 = 0,(02439).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengantar; rumus cepat tanpa pembagian bersusun dikembangkan di Bab 3–4.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk Bab 13 dan 14. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan angka nol di depan blok (menulis 1/37 = 0,(27) alih-alih 0,(027)).</p>

  </details>

  <details>
  <summary><h3>F. Pengaruh pembilang a pada a/m (dengan gcd(a, m) = 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa selama gcd(a, m) = 1, panjang periode a/m sama persis dengan panjang periode 1/m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran siklik digit pada keluarga 1/7 sampai 6/7</li>
    <li>Alasan mengapa 10^k·a ≡ a (mod m) setara dengan 10^k ≡ 1 (mod m)</li>
    <li>Peringatan saat gcd(a, m) > 1 (mis. 3/21 = 1/7 atau 7/21 = 1/3)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, m) = 1, maka ekspansi desimal a/m memiliki awalan s dan panjang periode t yang identik dengan 1/m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan a/m terlebih dahulu dengan membagi oleh gcd(a, m).</li>
    <li>Hitung periode berdasarkan penyebut baru m' = m/gcd(a, m).</li>
    <li>Untuk 1/7, seluruh k/7 hanya merupakan rotasi siklik dari 142857.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/7=0,(142857), 2/7=0,(285714), 3/7=0,(428571), 4/7=0,(571428), 5/7=0,(714285), 6/7=0,(857142) — semuanya periode 6! Latihan: periksa apakah 3/37 dan 10/37 memiliki periode sama dengan 1/37.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pergeseran siklik untuk prima periode penuh secara lebih lengkap di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat untuk soal cerita rotasi digit di Bab 15. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan penyebut lama m untuk memprediksi periode pecahan yang belum disederhanakan.</p>

  </details>

</details>
<details>
<summary><h2>Bab 2: Desimal berhenti dan berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan syarat perlu dan cukup kapan pecahan tereduksi a/m berhenti di basis 10 serta rumus tepat banyak digit desimalnya.</p>

  <details>
  <summary><h3>A. Syarat desimal berhenti: m = 2^a · 5^b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan pecahan sederhana a/m berhenti jika dan hanya jika satu-satunya faktor prima penyebut adalah 2 dan 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterkaitan dengan faktorisasi prima basis sepuluh 10 = 2·5</li>
    <li>Pengalian pembilang dan penyebut oleh 5^{max(a,b)-b} atau 2^{max(a,b)-a}</li>
    <li>Contoh 1/8 = 125/1000 dan 1/25 = 4/100</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pecahan tereduksi a/m (m ≥ 1) memiliki ekspansi desimal berhenti jika dan hanya jika m = 2^a · 5^b untuk bilangan bulat a, b ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan pecahan hingga gcd(a, m) = 1.</li>
    <li>Faktorkan m ke bentuk prima.</li>
    <li>Jika ada prima selain 2 atau 5, desimal tidak berhenti.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/8 = 1/2^3 = 125/1000 = 0,125; 1/40 = 1/(2^3·5) = 25/1000 = 0,025. Latihan: tentukan apakah 7/28 dan 9/150 berhenti.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada basis 10; pada basis 12 syaratnya adalah faktor prima 2 dan 3 saja.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: faktorisasi prima pada Rumpun 01. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 7/14 tidak berhenti karena ada faktor 7 di penyebut tanpa menyederhanakan 7/14 = 1/2 = 0,5.</p>

  </details>

  <details>
  <summary><h3>B. Rumus tepat banyak digit desimal berhenti max(a, b)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang digit di belakang koma dari pecahan berhenti secara instan tanpa membagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyamakan pangkat 2 dan 5 pada penyebut menjadi 10^{max(a,b)}</li>
    <li>Bukti tidak ada penyederhanaan lebih lanjut saat gcd(pembilang, 10) = 1</li>
    <li>Contoh perbandingan 1/16 (4 digit) dan 1/25 (2 digit)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika a/m tereduksi dengan m = 2^a · 5^b, maka ekspansi desimalnya memiliki tepat max(a, b) digit di belakang koma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan pecahan sudah tereduksi penuh.</li>
    <li>Hitung eksponen a (pangkat 2) dan b (pangkat 5) pada penyebut.</li>
    <li>Ambil nilai maksimum s = max(a, b).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>3/200 = 3/(2^3·5^2) → max(3, 2) = 3 digit (0,015). 11/250 = 11/(2·5^3) → max(1, 3) = 3 digit (0,044). Latihan: hitung banyak digit desimal berhenti dari 13/1600 dan 7/625.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus desimal berhenti; untuk campuran, max(a, b) tetap menjadi panjang awalan tak berulang (Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 8 dan Bab 13. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan a + b alih-alih mengambil max(a, b) (mis. mengira 1/40 punya 3+1 = 4 digit, padahal 0,025 hanya 3 digit).</p>

  </details>

  <details>
  <summary><h3>C. Desimal periodik murni saat gcd(m, 10) = 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat tepat kapan ekspansi desimal berulang langsung sejak digit pertama setelah koma.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak adanya faktor 2 maupun 5 pada penyebut m</li>
    <li>Kesetaraan dengan keberlakuan ord_m(10)</li>
    <li>Daftar penyebut kecil m ≤ 21 yang periodik murni</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pecahan tereduksi a/m (m > 1) berbentuk desimal periodik murni jika dan hanya jika gcd(m, 10) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan a/m.</li>
    <li>Uji apakah m habis dibagi 2 atau 5.</li>
    <li>Jika tidak keduanya, ekspansi langsung berulang sejak digit pertama.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Daftar m ≤ 21 periodik murni: 3, 7, 9, 11, 13, 17, 19, 21. Contoh: 1/21 = 0,(047619) langsung berulang! Latihan: sebutkan semua m antara 22 dan 35 yang memberi desimal periodik murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas pada basis 10; panjang blok berulangnya diturunkan di Bab 3–4.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat domain ordo Buku 13 dengan bentuk desimal. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua penyebut ganjil memberi desimal periodik murni (gagal pada kelipatan 5 seperti 1/15 = 0,0(6)).</p>

  </details>

  <details>
  <summary><h3>D. Menulis pecahan berhenti dalam bentuk penyebut 10^s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pecahan biasa menjadi desimal eksak dengan mengalikan faktor pelengkap 2 atau 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi pasangan 2 × 5 = 10</li>
    <li>Contoh 1/8 → ×125/125</li>
    <li>Menghindari galat pembulatan pada perhitungan manual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m = 2^a·5^b dan s = max(a, b), kalikan pembilang dan penyebut dengan 2^{s-a}·5^{s-b} sehingga penyebut tepat 10^s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung selisih s − a dan s − b.</li>
    <li>Kalikan pembilang dengan 2^{s-a}·5^{s-b}.</li>
    <li>Letakkan koma desimal s digit dari kanan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>7/80 = 7/(2^4·5) → kalikan 5^3 = 125 → 875/10000 = 0,0875. Latihan: ubah 9/160 dan 3/1250 ke bentuk desimal eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode eksak untuk pecahan berhenti.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi praktis dari Bab 2B. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung jumlah nol di depan angka penting (menulis 875/10000 = 0,875 alih-alih 0,0875).</p>

  </details>

  <details>
  <summary><h3>E. Latihan klasifikasi tiga kategori pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengelompokan cepat 10 pecahan ke dalam berhenti, periodik murni, dan periodik campuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecahan belum sederhana (jebakan penyederhanaan)</li>
    <li>Penyebut kelipatan 2, 5, dan prima ganjil lain</li>
    <li>Penulisan alasan faktorisasi prima singkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama mutlak selalu menyederhanakan pecahan dengan gcd(pembilang, penyebut) sebelum menguji faktor 2 dan 5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bagi pembilang dan penyebut oleh FPB-nya.</li>
    <li>Faktorkan penyebut hasil.</li>
    <li>Tentukan kategori dan hitung s = max(a, b) jika berhenti/campuran.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi: 6/24 = 1/4 (berhenti, 2 digit); 5/14 (campuran, s = 1); 4/33 (periodik murni); 15/75 = 1/5 (berhenti, 1 digit); 7/18 (campuran, s = 1). Latihan: klasifikasikan 14/35, 9/22, 11/28, 12/27, dan 18/45.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis Bab 2; pengantar langsung ke Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi sebelum latihan Bab 13. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah penyederhanaan pada 14/35 = 2/5 sehingga keliru menggolongkannya campuran.</p>

  </details>

</details>
<details>
<summary><h2>Bab 3: Panjang periode pecahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan kongruensi 10^t ≡ 1 (mod m) sebagai syarat matematis tepat terjadinya siklus desimal berpanjang t.</p>

  <details>
  <summary><h3>A. Arti pengulangan blok digit sebagai 10^t − 1 habis dibagi m</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan bentuk desimal berulang murni dengan keterbagian bilangan repunit (999...9) oleh m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan 1/m = B / (10^t − 1)</li>
    <li>Kesetaraan m · B = 10^t − 1 dengan 10^t ≡ 1 (mod m)</li>
    <li>Pencarian t terkecil dari daftar 9, 99, 999, 9999, ...</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gcd(m, 10) = 1, pecahan 1/m memiliki periode tepat t jika dan hanya jika t bilangan bulat positif terkecil sedemikian sehingga m | (10^t − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun deret 9, 99, 999, 9999, ... = 10^t − 1.</li>
    <li>Cari nilai pertama dalam deret yang habis dibagi m.</li>
    <li>Nilai t tersebut tepat sama dengan panjang periode 1/m.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>9 = 3^2, 99 = 9·11, 999 = 27·37, 9999 = 9·11·101, 99999 = 9·41·271. Maka 1/11 berperiode 2, 1/27 dan 1/37 berperiode 3, 1/41 dan 1/271 berperiode 5! Latihan: gunakan fakta 999999 = 27·7·11·13·37 untuk menentukan periode 1/7 dan 1/13.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus desimal periodik murni (gcd(m, 10) = 1).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembagian bersusun dengan faktorisasi 10^t − 1. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena 999999 habis dibagi 11 maka periode 1/11 adalah 6 (padahal t harus yang terkecil, yaitu 2!).</p>

  </details>

  <details>
  <summary><h3>B. Faktorisasi bilangan repunit 9, 99, ..., 999999</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan faktorisasi prima baku 10^t − 1 untuk membaca banyak penyebut berperiode pendek sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel faktorisasi prima 10^t − 1 untuk t = 1 hingga 6</li>
    <li>Prinsip: penyebut m memiliki periode tepat t jika m | (10^t − 1) dan m tidak membagi 10^d − 1 untuk d < t</li>
    <li>Identifikasi cepat periode 1/91 = 1/(7·13) dan 1/143 = 1/(11·13)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap faktor prima baru yang pertama kali muncul di 10^t − 1 (tidak muncul di 10^d − 1 untuk d < t) pasti memiliki periode desimal tepat t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan 10^t − 1 untuk t = 1..6.</li>
    <li>Periksa faktor prima baru di tiap baris.</li>
    <li>Untuk gabungan faktor, ambil kpk dari periode masing-masing.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Faktor baru: t=1→3; t=2→11; t=3→37; t=4→101; t=5→41, 271; t=6→7, 13. Sehingga 1/101 berperiode 4, 1/143 = 1/(11·13) berperiode lcm(2, 6) = 6! Latihan: tentukan periode 1/1001 = 1/(7·11·13).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup t ≤ 6 secara langsung; t lebih besar menggunakan teori ordo di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan cepat untuk Bab 10 dan Bab 14. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan periode dua faktor tanpa mengecek FPB-nya (pada 1/91 = 1/(7·13), lcm(6, 6) = 6, bukan 36).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa panjang periode tidak bergantung pada pembilang a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ulang secara kongruensi bahwa a/m (dengan gcd(a, m) = 1) selalu mempunyai periode yang sama dengan 1/m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat pencoretan a·10^t ≡ a (mod m) ⇔ 10^t ≡ 1 (mod m)</li>
    <li>Hubungan pergeseran sisa dengan perkalian mod m</li>
    <li>Kasus gagal bila gcd(a, m) > 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(a, m) = 1 dan gcd(m, 10) = 1, maka kongruensi a·10^t ≡ a (mod m) setara penuh dengan 10^t ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan gcd(a, m) = 1.</li>
    <li>Coret faktor a dari kedua ruas kongruensi mod m.</li>
    <li>Gunakan t terkecil dari 10^t ≡ 1 (mod m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena 1/41 = 0,(02439) (t = 5), maka 7/41 dan 40/41 juga berperiode 5. Sebaliknya 14/21 = 2/3 berperiode 1, bukan 6. Latihan: tentukan periode 5/37 dan 25/41.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus pecahan tereduksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi intuisi Bab 1F. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi keluar faktor persekutuan a dan m sebelum memakai periode 1/m.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan keterbagian periode t terhadap φ(m)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membatasi seluruh kemungkinan nilai panjang periode hanya pada pembagi positif φ(m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan dari Teorema Euler 10^{φ(m)} ≡ 1 (mod m)</li>
    <li>Contoh pada p = 37 (φ = 36, t = 3 | 36)</li>
    <li>Contoh pada p = 41 (φ = 40, t = 5 | 40)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(m, 10) = 1, maka panjang periode desimal 1/m wajib membagi φ(m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung φ(m).</li>
    <li>Daftarkan semua pembagi positif d dari φ(m).</li>
    <li>Uji 10^d ≡ 1 (mod m) mulai dari pembagi d terkecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 73 (φ = 72), pembagi kecil {1,2,3,4,6,8,9,...}. Uji: 10^4 = 10.000 = 137·73 − 1 ≡ −1 (mod 73) → 10^8 ≡ 1 (mod 73), jadi periode 1/73 tepat 8! Latihan: cari periode 1/137 (petunjuk: 10^4 ≡ −1 mod 137).</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema pembagi utama; metode resmi sebagai ord_m(10) diulas pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat erat Teorema Euler (Buku 10) dan desimal. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji nilai t = 5 atau t = 7 pada p = 13 padahal keduanya tidak membagi φ(13) = 12.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat periode dari daftar 10^t − 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembacaan cepat periode 1/m tanpa pembagian bersusun panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam penyebut coprime dengan 10</li>
    <li>Uji pembagian terhadap 10^t − 1</li>
    <li>Pengecekan blok digit hasil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui faktorisasi 10^t − 1 untuk t ≤ 6 cukup untuk menentukan periode sebagian besar pecahan kecil secara seketika.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan gcd(m, 10) = 1.</li>
    <li>Cari t terkecil sehingga m | (10^t − 1).</li>
    <li>Tulis hasil B = (10^t − 1)/m sebagai blok berulang.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji: 1/91 → 999999/91 = 10989 → 0,(010989) (t = 6); 1/271 → 99999/271 = 369 → 0,(00369) (t = 5); 1/143 → 999999/143 = 6993 → 0,(006993) (t = 6). Latihan: tentukan blok digit 1/27 dan 1/99.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan awal; algoritma umum modulo besar dilanjutkan pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk Bab 14. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambah nol di depan B = 369 sehingga menulis 1/271 = 0,(369) bukan 0,(00369).</p>

  </details>

</details>
<details>
<summary><h2>Bab 4: Hubungan periode dan ordo sepuluh</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan secara resmi teori Buku 13 dan Buku 14 melalui teorema sentral: panjang periode desimal 1/m tepat sama dengan ord_m(10).</p>

  <details>
  <summary><h3>A. Teorema utama: panjang periode 1/m = ord_m(10)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan identitas eksak antara panjang blok berulang desimal 1/m dan ordo perkalian 10 modulo m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat gcd(m, 10) = 1 agar ord_m(10) terdefinisi</li>
    <li>Kesesuaian langsung definisi t terkecil dengan ord_m(10)</li>
    <li>Penerapan seluruh sifat ordo Buku 13 pada desimal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan bulat m ≥ 2 dengan gcd(m, 10) = 1, panjang periode ekspansi desimal tereduksi a/m (dengan gcd(a, m) = 1) tepat sama dengan ord_m(10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan pecahan tereduksi dan gcd(m, 10) = 1.</li>
    <li>Gunakan definisi/algoritma ordo Buku 13 untuk menghitung ord_m(10).</li>
    <li>Laporkan nilai tersebut sebagai panjang periode desimal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>ord_7(10) = ord_7(3) = 6 → periode 1/7 adalah 6. ord_13(10) = ord_13(−3) = 6 → periode 1/13 adalah 6. ord_17(10) = 16 → periode 1/17 adalah 16. Latihan: gunakan 10 ≡ −1 (mod 11) untuk langsung menentukan periode 1/11.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus basis 10; pada basis b, panjang periodenya adalah ord_m(b) bila gcd(m, b) = 1.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema penghubung utama dari Buku 13. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung ord_{14}(10) tanpa membuang faktor 2 terlebih dulu.</p>

  </details>

  <details>
  <summary><h3>B. Reduksi basis 10 modulo m untuk mempercepat hitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyederhanakan basis 10 ke nilai terkecil (termasuk negatif) modulo m sebelum memangkatkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemakaian 10 ≡ 10 − m (mod m) saat m kecil</li>
    <li>Contoh 10 ≡ −1 (mod 11), 10 ≡ −3 (mod 13), 10 ≡ −7 (mod 17)</li>
    <li>Pengurangan beban hitung drastis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10 ≡ r (mod m) menjamin ord_m(10) = ord_m(r), mengganti 10 dengan residu mutlak terkecilnya tidak mengubah panjang periode.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari r ∈ (−m/2, m/2] dengan r ≡ 10 (mod m).</li>
    <li>Hitung ord_m(r) menggunakan pembagi φ(m).</li>
    <li>Ambil hasilnya sebagai panjang periode.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada m = 13: 10 ≡ −3 (mod 13). (−3)^1=−3, (−3)^2=9≡−4, (−3)^3=−27≡−1, jadi (−3)^6 ≡ 1 ⇒ ord_13(10) = 6! Latihan: cari periode 1/9 menggunakan 10 ≡ 1 (mod 9) dan 1/11 menggunakan 10 ≡ −1 (mod 11).</p>

  <h4>Batas Cakupan</h4>
  <p>Trik penyederhanaan aritmetika untuk m kecil dan sedang.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung sifat kongruensi Buku 06. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mempertahankan tanda negatif saat menghitung pangkat ganjil (−3)^3 ≡ −1 (mod 13).</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan algoritma faktor prima φ(m) untuk ord_m(10)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan algoritma penurunan pembagi prima φ(m) pada penyebut prima sedang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah cepat untuk p = 19, 23, 29, 31, 41</li>
    <li>Uji pangkat 10^{φ(p)/q} mod p memakai kuadrat berulang</li>
    <li>Contoh pada p = 31 (periode 15, bukan 30!)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menguji 10^{(p-1)/q} mod p untuk setiap prima q | (p−1), kita menentukan panjang periode 1/p tanpa harus menghitung seluruh digit desimalnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan φ(p) = p−1.</li>
    <li>Turunkan nilai k = p−1 dengan membagi oleh faktor prima q selama 10^{k/q} ≡ 1 (mod p).</li>
    <li>Nilai k akhir adalah panjang periode 1/p.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 31 (φ = 30 = 2·3·5): 10^{15} ≡ 1 (mod 31) → k=15; cek 10^5 ≡ 25 ≠ 1 dan 10^3 ≡ 8 ≠ 1 (mod 31) → berhenti! Jadi periode 1/31 tepat 15 digit. Latihan: gunakan algoritma sama untuk p = 41 (hasil: 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung algoritma Bab 2B Buku 13.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat efisien untuk penyebut prima dua digit. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan periode 1/31 adalah 30 hanya karena 31 prima dan 10^3 ≢ 1 serta 10^5 ≢ 1 (lupa uji 10^{15}!).</p>

  </details>

  <details>
  <summary><h3>D. Mengetahui periode tanpa menghitung digit desimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kekuatan teori bilangan dalam memprediksi sifat angka 1/p yang memiliki ratusan digit hanya lewat beberapa perkalian modular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prediksi 1/73 berperiode 8</li>
    <li>Prediksi 1/101 berperiode 4</li>
    <li>Prediksi 1/999 berperiode 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai t = ord_m(10) dapat diketahui secara eksak meski blok desimal aktualnya terlalu panjang untuk ditulis di kertas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan penyebut m dan keluarkan faktor 2 serta 5.</li>
    <li>Hitung ord_{m'}(10) secara modular.</li>
    <li>Bandingkan hasil dengan perkiraan kasar.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 1009 (φ = 1008 = 2^4·3^2·7), kita tidak perlu membagi panjang untuk mengetahui 10^{252} ≡ 1 (mod 1009) serta uji minimalitas faktor prima q ∈ {2, 3, 7} memberi 10^{126} ≡ 1008, 10^{84} ≡ 634, dan 10^{36} ≡ 394 (semuanya ≢ 1 mod 1009), sehingga periodenya tepat 252 digit (jauh lebih kecil dari 1008). Latihan: tentukan periode 1/137 (hasil: 8) tanpa membagi bersusun.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prediksi panjang; penulisan digit penuh di luar cakupan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Demonstrasi kekuatan teori ordo. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap melakukan pembagian bersusun puluhan langkah ketika yang diminta soal hanyalah panjang periode.</p>

  </details>

  <details>
  <summary><h3>E. Sifat khusus bila 10^{(p-1)/2} ≡ −1 (mod p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan panjang periode 1/p pasti genap dan memunculkan fenomena komplemen sembilan (Teorema Midy).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika t = ord_p(10) genap, maka 10^{t/2} ≡ −1 (mod p)</li>
    <li>Pecahan dua paruh blok berulang selalu berjumlah tepat 10^{t/2} − 1</li>
    <li>Contoh 1/7 (142 + 857 = 999), 1/13 (076 + 923 = 999), dan 1/17</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Midy menyatakan bahwa jika p prima ganjil (p ≠ 2, 5) dan panjang periode 1/p genap (t = 2k), maka jumlah dua paruh k-digit blok berulangnya tepat sama dengan 10^k − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan t = 2k genap.</li>
    <li>Bagi blok t-digit menjadi paruh kiri H_1 dan paruh kanan H_2 (masing-masing k digit).</li>
    <li>Jumlahkan H_1 + H_2; hasilnya wajib semua angka 9 sebanyak k digit.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/7 (t=6, k=3): 142 + 857 = 999. 1/13 (t=6, k=3): 076 + 923 = 999. 1/17 (t=16, k=8): 05882352 + 94117647 = 99999999! Latihan: uji Teorema Midy pada 1/19 (periode 18).</p>

  <h4>Batas Cakupan</h4>
  <p>Versi klasik dua paruh untuk prima p; versi k-paruh (Midy diperumum) di luar cakupan utama.</p>

  <h4>Keterkaitan</h4>
  <p>Keindahan simetri langsung dari sifat (−1) modulo prima. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Teorema Midy pada periode ganjil seperti 1/37 = 0,(027) atau 1/41 = 0,(02439).</p>

  </details>

  <details>
  <summary><h3>F. Latihan penentuan periode via ordo sepuluh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih transformasi cepat soal periode desimal menjadi soal ordo modulo penyebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima penyebut prima p ∈ {11, 13, 19, 31, 41}</li>
    <li>Pemanfaatan reduksi negatif 10 − p</li>
    <li>Pengecekan satu soal dengan Teorema Midy</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kali p prima ganjil (p ≠ 5), pertanyaan 'berapa panjang periode 1/p?' identik dengan 'berapa ord_p(10)?'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis kembali soal dalam bentuk ord_p(10).</li>
    <li>Sederhanakan 10 mod p.</li>
    <li>Hitung ordo melalui pembagi p−1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi: ord_11(10)=2, ord_13(10)=6, ord_19(10)=18, ord_31(10)=15, ord_41(10)=5. Latihan: hitung ord_23(10) dan ord_29(10) serta pastikan keduanya mencapai p−1.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan transisi ke Bab 5 (periode maksimum).</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 4A–4E. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan faktor 2 atau 5 saat soal berisi penyebut komposit seperti 1/30.</p>

  </details>

</details>
<details>
<summary><h2>Bab 5: Periode maksimum</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas bilangan prima periode penuh (full reptend primes) di mana 10 merupakan akar primitif modulo p sehingga panjang periode 1/p tepat p−1.</p>

  <details>
  <summary><h3>A. Definisi prima periode penuh (10 akar primitif mod p)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan batas atas maksimum p−1 dari Bab 1D dengan konsep akar primitif Buku 13.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ord_p(10) = p−1</li>
    <li>Daftar sembilan prima periode penuh di bawah 100</li>
    <li>Pengamatan mengapa p = 7 adalah prima periode penuh terkecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan prima p disebut prima periode penuh (full reptend prime) dalam basis 10 apabila 10 adalah akar primitif modulo p, yakni panjang periode 1/p tepat p−1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan p prima (p ≠ 2, 5).</li>
    <li>Uji apakah 10^{(p-1)/q} ≢ 1 (mod p) untuk tiap prima q | (p−1).</li>
    <li>Jika lolos semua, 1/p memiliki periode maksimum p−1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di bawah 100, prima periode penuh adalah: 7, 17, 19, 23, 29, 47, 59, 61, 97 (9 buah dari 23 prima). Latihan: buktikan p = 29 adalah prima periode penuh (uji 10^{14} dan 10^4 mod 29).</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar hingga 100; status tak berhingga banyaknya prima periode penuh merupakan bagian terbuka Konjektur Artin.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan langsung Buku 13 Bab 4 dan Buku 14. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p = 13 atau p = 31 adalah prima periode penuh karena keduanya bukan kelipatan 2 atau 5.</p>

  </details>

  <details>
  <summary><h3>B. Bilangan siklik dan rotasi digit kelipatan 1/p</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat ajaib perkalian blok p−1 digit dari prima periode penuh dengan k = 1, ..., p−1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa blok 142857 × 2 = 285714, × 3 = 428571, ..., × 6 = 857142</li>
    <li>Kaitan dengan {10^0, 10^1, ..., 10^{p-2}} mengunjungi semua {1..p−1} mod p</li>
    <li>Contoh kedua pada 1/17 (16 digit)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p prima periode penuh, maka blok (p−1)-digit C = (10^{p-1} − 1)/p adalah bilangan siklik: perkalian k·C (1 ≤ k ≤ p−1) selalu menghasilkan pergeseran siklik dari digit-digit C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan blok (p−1)-digit C dari 1/p.</li>
    <li>Kalikan C dengan k ∈ {1, ..., p−1}.</li>
    <li>Verifikasi hasilnya adalah rotasi siklik C (mempertahankan nol di depan).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 7: C = 142857. Maka 2C=285714, 3C=428571, 4C=571428, 5C=714285, 6C=857142, dan 7C=999999! Latihan: periksa apakah 2 × 0588235294117647 adalah rotasi siklik dari blok 1/17.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila 10 akar primitif mod p; pada p = 13 muncul dua siklus terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi visual paling terkenal dari akar primitif. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan nol di depan pada 1/17 (0588235294117647) saat melakukan rotasi siklik.</p>

  </details>

  <details>
  <summary><h3>C. Uji cepat 10^{(p-1)/2} ≡ −1 (mod p) sebagai syarat perlu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyingkirkan separuh kandidat prima periode penuh hanya dengan satu evaluasi simbol kuadratik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan 10^{(p-1)/2} ≡ −1 (mod p) dengan 10 non-residu kuadratik mod p</li>
    <li>Pengamatan pada p ≡ 7, 11, 17, 19, 21, 23, 29, 33 (mod 40)</li>
    <li>Kasus gagal pada p = 37, 41 (10 residu kuadratik → periode tidak pernah maksimum) serta p = 11 (10 non-residu kuadratik, tetapi gagal di faktor ganjil karena 10^2 ≡ 1 mod 11)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah prima p ≠ 2, 5 dapat memiliki periode penuh hanya jika 10 non-residu kuadratik mod p, yaitu 10^{(p-1)/2} ≡ −1 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah p ≡ ±7, ±11, ±17, ±19 (mod 40) atau uji langsung 10^{(p-1)/2} mod p.</li>
    <li>Jika hasilnya ≡ +1, langsung coret p (tidak mungkin periode penuh!).</li>
    <li>Jika hasilnya ≡ −1, lanjutkan uji faktor prima ganjil p−1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 11: 10^5 ≡ (−1)^5 = −1 (mod 11), jadi 10 non-residu, tetapi 10^2 ≡ 1 (gagal di faktor 5!). Untuk p = 31: 10^{15} ≡ 1 (mod 31) → langsung gugur! Latihan: uji p = 43 lewat 10^{21} mod 43.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau ke Residu Kuadratik (Buku 15); bukti pola mod 40 dibahas penuh di Hukum Resiprokusi (Rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Rumpun 04. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira syarat 10^{(p-1)/2} ≡ −1 (mod p) sudah cukup menjamin periode penuh (bantahan: p = 11 dan p = 43).</p>

  </details>

  <details>
  <summary><h3>D. Peran prima aman p = 2q + 1 pada periode penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan betapa mudahnya menguji periode penuh untuk prima aman seperti p = 23 dan p = 47.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya dua pembagi sejati potensial: 2 dan q</li>
    <li>Jika ord_p(10) ≠ 1, 2, q maka wajib ord_p(10) = 2q = p−1</li>
    <li>Contoh cepat p = 23, 47, 59</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima aman p = 2q + 1 (q prima ganjil > 5), karena 10^2 ≢ 1 (mod p), maka p periode penuh jika dan hanya jika 10^q ≡ −1 (mod p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan q = (p−1)/2 adalah bilangan prima.</li>
    <li>Hitung 10^q mod p.</li>
    <li>Jika ≡ −1, simpulkan 1/p berperiode penuh 2q; jika ≡ +1, berperiode q.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 23 (q = 11): 10^{11} ≡ −1 (mod 23) → 1/23 periode penuh 22 digit! Untuk p = 47 (q = 23): 10^{23} ≡ −1 (mod 47) → periode penuh 46 digit! Latihan: uji p = 59 (q = 29).</p>

  <h4>Batas Cakupan</h4>
  <p>Prima aman kecil; teori distribusi prima aman di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 16B Buku 13 ke desimal. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguji 10^q mod p lalu menyimpulkan semua prima aman pasti periode penuh (gagal di p = 11 dan p = 83!).</p>

  </details>

  <details>
  <summary><h3>E. Latihan membedakan periode penuh dan periode separuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan prima kecil berdasarkan apakah periodenya p−1, (p−1)/2, atau lebih kecil lagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji p = 17, 19, 23, 29, 31, 37, 41, 43</li>
    <li>Rasio k = (p−1)/t sebagai indeks subgrup</li>
    <li>Makna banyaknya siklus rotasi k pada k/p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika 1/p memiliki periode t, maka seluruh p−1 pecahan {1/p, ..., (p−1)/p} terbagi ke dalam tepat k = (p−1)/t siklus rotasi berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung t = ord_p(10).</li>
    <li>Tentukan k = (p−1)/t.</li>
    <li>Tafsirkan: k = 1 berarti periode penuh, k = 2 berarti dua siklus berbeda.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>p = 13: t = 6, k = 2 siklus ({1/13: 076923} dan {2/13: 153846}). p = 19: t = 18, k = 1 siklus. p = 31: t = 15, k = 2 siklus. Latihan: tentukan nilai k untuk p = 37 (t = 3, k = 12 siklus).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis penutup Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan visual struktur pangkat akar primitif. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya ada satu pola blok digit 6-angka untuk semua pecahan a/13.</p>

  </details>

</details>
<details>
<summary><h2>Bab 6: Periode primitif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menegaskan konsep periode primitif (blok terpendek) serta membandingkan sifatnya ketika penyebut berupa pangkat prima p^k.</p>

  <details>
  <summary><h3>A. Arti periode primitif vs. pengulangan kelipatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap panjang periode selalu diartikan sebagai pembagi terkecil t, bukan kelipatannya 2t atau 3t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa 0,(333) sama dengan 0,(3) namun periode primitifnya 1</li>
    <li>Bukti jika 10^N ≡ 1 (mod m), maka t | N</li>
    <li>Aturan pelaporan tunggal t minimal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode primitif dari ekspansi desimal berulang murni adalah panjang blok positif terkecil t sehingga blok tersebut menghasilkan seluruh digit secara berulang tanpa henti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Temukan satu nilai N dengan 10^N ≡ 1 (mod m).</li>
    <li>Periksa semua pembagi sejati d | N.</li>
    <li>Ambil d terkecil yang tetap memenuhi 10^d ≡ 1 (mod m).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 1/11, 10^6 ≡ 1 (mod 11) memberi blok 090909, tetapi pembagi terkecil yang lolos adalah 2 → periode primitif 0,(09). Latihan: sederhanakan penulisan 0,(027027) menjadi periode primitif.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencegah duplikasi klaim periode di Bab 14 dan 18.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan definisi Buku 13 Bab 3A. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakui '0909' sebagai periode berpanjang 4 dari 1/11.</p>

  </details>

  <details>
  <summary><h3>B. Periode pada pangkat prima 1/p^2 dan 1/p^k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana panjang periode berkembang saat penyebut naik dari p menjadi p^2 dan p^k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku umum: periode 1/p^2 adalah p × t(p) untuk hampir semua prima</li>
    <li>Pengecualian luar biasa: 1/3^2 = 1/9 (t = 1, bukan 3!) dan 1/487^2 (t sama dengan 1/487)</li>
    <li>Rumus untuk 1/7^2 = 1/49 (t = 42 = 7×6) dan 1/7^3 = 1/343 (t = 294)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika t = ord_p(10) untuk prima ganjil p ≠ 5, maka ord_{p^2}(10) bernilai tepat t (bila p^2 | 10^t − 1) atau p·t (kasus umum).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung t = ord_p(10).</li>
    <li>Uji apakah 10^t ≡ 1 (mod p^2).</li>
    <li>Jika ya, periode tetap t; jika tidak, periode naik menjadi p·t.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>p = 3: t = 1, dan 10^1 − 1 = 9 habis dibagi 3^2 = 9 → periode 1/9 tetap 1! Kemudian 1/27 naik menjadi 3×1 = 3. p = 7: t = 6, dan 10^6 mod 49 ≠ 1 → periode 1/49 = 7×6 = 42! Latihan: hitung periode 1/11^2 = 1/121 (petunjuk: 10^2 − 1 = 99 mod 121 ≠ 0).</p>

  <h4>Batas Cakupan</h4>
  <p>Prima Wieferich basis 10 (seperti p = 3 dan p = 487) dicatat sebagai fakta unik saja.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung teorema lifting Buku 13 Bab 5D. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira periode 1/p^2 selalu sama dengan periode 1/p atau selalu p kali periode 1/p tanpa mengecek mod p^2.</p>

  </details>

  <details>
  <summary><h3>C. Pola pembagian berulang pada 1/9, 1/99, dan 1/999</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan hubungan erat antara bilangan 9, 99, 999 dan periode primitif 1, 2, 3.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1/(10^t − 1) selalu menghasilkan 0,(00...01) dengan t−1 nol diikuti 1</li>
    <li>Setiap pecahan B/(10^t − 1) berperiode membagi t</li>
    <li>Sifat khusus k/9 = 0,(k) untuk 1 ≤ k ≤ 8</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk t ≥ 1, bilangan 10^t − 1 terdiri atas t digit sembilan; pecahan 1/(10^t − 1) selalu memiliki periode primitif tepat t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis t−1 angka nol diikuti satu angka 1 sebagai blok.</li>
    <li>Untuk pembilang B < 10^t − 1, padatkan nol di depan hingga genap t digit.</li>
    <li>Sederhanakan blok bila ternyata terdiri atas sub-blok berulang.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/99 = 0,(01) (t=2); 1/999 = 0,(001) (t=3); 14/99 = 0,(14). Khusus 33/99 = 1/3 memiliki blok 33 yang disederhanakan menjadi periode primitif 0,(3). Latihan: tulis ekspansi 27/999 dan tentukan periode primitifnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar metode kebalikan di Bab 7 (desimal ke pecahan).</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 7. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 7/99 = 0,(7) (padahal seharusnya 0,(07)!).</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan periode pada 1/p dan 1/(p·q)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan mengapa penambahan faktor prima kedua mengubah periode menjadi kpk (lcm).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ord_{mn}(10) = lcm(ord_m(10), ord_n(10)) saat gcd(m, n) = 1</li>
    <li>Contoh 1/21 = 1/(3·7): lcm(1, 6) = 6</li>
    <li>Contoh 1/33 = 1/(3·11): lcm(1, 2) = 2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(u, v) = 1 dan gcd(uv, 10) = 1, maka periode primitif 1/(uv) tepat sama dengan lcm(periode(1/u), periode(1/v)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan penyebut menjadi faktor-faktor relatif prima.</li>
    <li>Tentukan periode primitif masing-masing faktor.</li>
    <li>Ambil kpk (lcm) seluruh periode tersebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/77 = 1/(7·11): t(7) = 6, t(11) = 2 → t(77) = lcm(6, 2) = 6! 1/333 = 1/(9·37): t(9) = 1, t(37) = 3 → t(333) = 3. Latihan: tentukan periode primitif 1/111 dan 1/287 (7·41).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam penyebut komposit diulas ulang di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung sifat Buku 13 Bab 3D. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan kedua periode alih-alih mengambil kpk (mengira 1/77 berperiode 12, padahal 6).</p>

  </details>

  <details>
  <summary><h3>E. Latihan penentuan periode primitif tereduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kehati-hatian membedakan periode kelipatan, pangkat prima, dan perkalian coprime.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal campuran: 1/27, 1/49, 1/77, 1/99, 1/121</li>
    <li>Verifikasi setiap hasil lewat syarat keterbagian 10^t − 1</li>
    <li>Catatan ringkas hasil periode 1/p^2</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengecekan minimalitas periode t selalu memastikan tidak ada pembagi prima q | t yang memenuhi 10^{t/q} ≡ 1 (mod m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan penyebut m.</li>
    <li>Hitung periode setiap faktor prima berpangkat.</li>
    <li>Ambil lcm seluruh hasilnya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: 1/27 → 3; 1/49 → 42; 1/77 → 6; 1/99 → 2; 1/121 → 22 (karena 11×2). Latihan: tentukan periode primitif dari 1/297 = 1/(27·11) (hasil: lcm(3, 2) = 6).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan sebelum masuk ke konversi balik Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan konsep periode primitif. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 10^t − 1 habis dibagi 3^2 = 9 ketika menghitung periode 1/27 (mengira 9 bukan 3).</p>

  </details>

</details>
<details>
<summary><h2>Bab 7: Mengubah desimal berulang menjadi pecahan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan prosedur aljabar penggeseran koma serta rumus pintas penyebut 99...900...0 untuk mengonversi desimal berulang murni dan campuran kembali ke pecahan biasa.</p>

  <details>
  <summary><h3>A. Metode aljabar penggeseran koma (10^t · x − x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan konversi desimal periodik murni menjadi pecahan biasa dengan mengeliminasi ekor tak hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan x = 0,(B) dan 10^t·x = B,(B)</li>
    <li>Pengurangan kedua ruas memberi (10^t − 1)·x = B</li>
    <li>Penyederhanaan akhir pecahan B/(10^t − 1) dengan FPB</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk desimal periodik murni x = 0,(b_1 b_2 ... b_t) dengan blok B = b_1...b_t, nilai eksaknya adalah x = B / (10^t − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Misalkan x sama dengan bilangan desimal yang diberikan.</li>
    <li>Kalikan kedua ruas dengan 10^t sesuai panjang blok t.</li>
    <li>Kurangkan persamaan awal lalu bagi oleh (10^t − 1) dan sederhanakan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>x = 0,(14) → 100x − x = 14 → 99x = 14 → x = 14/99. x = 0,(027) → 999x = 27 → x = 27/999 = 1/37. Latihan: ubah 0,(135) dan 0,(45) ke pecahan paling sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup periodik murni; kasus campuran dengan awalan tak berulang diulas pada Subbab 7B–7C.</p>

  <h4>Keterkaitan</h4>
  <p>Kebalikan langsung dari Bab 6C. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan 10x − x (alih-alih 100x − x) untuk blok dua digit seperti 0,(14).</p>

  </details>

  <details>
  <summary><h3>B. Rumus pintas desimal periodik campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus satu baris (A − P) / (10^{s+t} − 10^s) untuk pecahan dengan awalan s digit dan periode t digit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentuk bilangan bulat A dari awalan + 1 blok periode</li>
    <li>Pengurangan awalan P untuk menghapus bagian tak berulang</li>
    <li>Penyebut selalu terdiri dari t angka 9 diikuti s angka 0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika x = 0,a_1...a_s(b_1...b_t), maka x = (A − P) / ((10^t − 1)·10^s), dengan A = a_1...a_sb_1...b_t dan P = a_1...a_s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis A (seluruh digit hingga akhir blok pertama tanpa koma).</li>
    <li>Tulis P (digit awalan tak berulang saja).</li>
    <li>Hitung (A − P) dibagi bilangan yang terdiri dari t angka 9 diikuti s angka 0, lalu sederhanakan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>x = 0,1(6) → s=1, t=1 → (16 − 1)/90 = 15/90 = 1/6. x = 0,2(34) → s=1, t=2 → (234 − 2)/990 = 232/990 = 116/495. Latihan: ubah 0,2(45) (hasil: 27/110) dan 0,3(14) (hasil: 311/990).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk bagian bulat bukan nol (mis. 2,1(6)), pisahkan 2 terlebih dahulu lalu tambahkan di akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan Bab 8 (awalan tak berulang). Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh angka 0 di depan angka 9 (mis. membagi 099 alih-alih 990) pada penyebut.</p>

  </details>

  <details>
  <summary><h3>C. Mengonversi bilangan dengan bagian bulat tak nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan perhitungan besar dengan memisahkan bagian bulat n dari bagian pecahan desimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan x = n + f dengan 0 ≤ f < 1</li>
    <li>Konversi f ke pecahan biasa tereduksi p/q</li>
    <li>Penggabungan kembali menjadi pecahan campuran atau biasa (n·q + p)/q</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan rasional x = n + f dengan n ∈ ℤ dan 0 ≤ f < 1, pisahkan bagian bulat sebelum mengonversi ekor berulangnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis x sebagai n + f.</li>
    <li>Ubah f menggunakan rumus Bab 7A atau 7B.</li>
    <li>Gabungkan kembali n + p/q (perhatikan tanda negatif jika x < 0).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>2,1(6) = 2 + 1/6 = 13/6. −1,(3) = −(1 + 1/3) = −4/3. Latihan: ubah 3,0(45) dan −2,1(27) ke pecahan biasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup bilangan rasional; bilangan irasional tidak punya pola berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Standar aljabar aritmetika praktis. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis −1,3(6) sebagai −1 + 11/30 (seharusnya −(1 + 11/30) = −41/30).</p>

  </details>

  <details>
  <summary><h3>D. Mengapa 0,(9) = 1 dan ketidakunikan representasi berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dengan rumus 7A dan deret geometri bahwa setiap desimal berhenti punya representasi ekor sembilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan x = 0,(9) → 9x = 9 → x = 1</li>
    <li>Perbandingan dengan deret geometri tak hingga ∑ 9/10^k = 1</li>
    <li>Kesepakatan baku memilih bentuk berhenti daripada ekor sembilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan deret geometri tak hingga, 0,(9) = ∑_{k=1}^{∞} 9·10^{-k} = 0,9 / (1 − 0,1) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tuliskan 0,(9) sebagai limit jumlah parsial S_n = 1 − 10^{-n}.</li>
    <li>Ambil limit saat n → ∞ untuk memperoleh 1.</li>
    <li>Gunakan representasi yang sama pada contoh seperti 0,24(9) = 0,25.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rumus 7B pada 0,24(9): (249 − 24)/900 = 225/900 = 1/4 = 0,25! Latihan: verifikasi dengan rumus 7B bahwa 1,9(9) = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Ulasan singkat konvergensi intuitif; teori deret formal berada di cabang Kalkulus/Analisis.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan ambiguitas notasi dari Bab 1B. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 0,(9) sedikit lebih kecil dari 1 dengan selisih 'tak hingga kecil'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat konversi dua arah desimal ↔ pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji akurasi konversi maju dan mundur pada satu set pecahan uji.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima konversi desimal ke pecahan</li>
    <li>Uji balik lewat pembagian bersusun atau cek 10^t − 1</li>
    <li>Penyederhanaan FPB akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban pecahan tereduksi wajib dicek kembali dengan pembagian agar tidak ada galat hitung angka 9 atau 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan rumus 7A atau 7B.</li>
    <li>Sederhanakan dengan algoritma Euclid.</li>
    <li>Lakukan pembagian singkat pada 3–4 digit pertama sebagai verifikasi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji: 0,(36) = 36/99 = 4/11; 0,0(6) = 6/90 = 1/15; 0,1(2) = 11/90; 0,4(16) = (416−4)/990 = 412/990 = 206/495. Latihan: ubah 0,(18), 0,0(27), dan 0,1(85) ke pecahan tereduksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan soal cerita desimal di Bab 15. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti di pecahan 36/99 atau 6/90 tanpa menyederhanakannya.</p>

  </details>

  <details>
  <summary><h3>F. Representasi deret geometri sebagai penguat intuisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa setiap pecahan periodik murni pada hakikatnya adalah deret geometri tak hingga berasio r = 10^{-t}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku pertama a_0 = B · 10^{-t}</li>
    <li>Rasio r = 10^{-t} dengan |r| < 1</li>
    <li>Jumlah tak hingga a_0 / (1 − r) = B / (10^t − 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi 0,(B) adalah deret geometri konvergen dengan jumlah ∑_{k=1}^{∞} B·10^{-kt} = (B·10^{-t}) / (1 − 10^{-t}) = B / (10^t − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi suku pertama a_0 = B / 10^t.</li>
    <li>Identifikasi rasio r = 1 / 10^t.</li>
    <li>Substitusikan ke rumus deret geometri tak hingga.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>0,(27): a_0 = 27/100, r = 1/100 → (27/100)/(99/100) = 27/99 = 3/11. Latihan: nyatakan 0,(142857) sebagai deret geometri dan hitung jumlahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hubungan lintas cabang dengan Kalkulus/Deret.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkokoh keabsahan rumus aljabar Bab 7A. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rasio r = 10^{-1} untuk blok dua digit sehingga penyebutnya salah menjadi 9 alih-alih 99.</p>

  </details>

</details>
<details>
<summary><h2>Bab 8: Desimal dengan awalan tak berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan rumus tepat panjang awalan tak berulang s = max(a, b) serta cara memisahkan bagian berhenti dan bagian periodik dari pecahan campuran.</p>

  <details>
  <summary><h3>A. Rumus tepat panjang awalan s = max(a, b)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika m = 2^a·5^b·m' dengan gcd(m', 10) = 1, panjang awalan tak berulang a/m tepat max(a, b).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi m = 2^a · 5^b · m' untuk pecahan tereduksi</li>
    <li>Pengalian 10^s · (a/m) menghilangkan seluruh faktor 2 dan 5</li>
    <li>Bukti minimalitas s karena 10^{s-1}·a/m masih menyisakan faktor 2 atau 5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pecahan tereduksi a/m dengan m = 2^a·5^b·m' dan gcd(m', 10) = 1 (m' > 1), panjang awalan tak berulang tepat s = max(a, b) dan panjang periode tepat t = ord_{m'}(10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan pecahan hingga gcd(a, m) = 1.</li>
    <li>Faktorkan seluruh pangkat 2 dan 5 keluar dari penyebut: m = 2^a·5^b·m'.</li>
    <li>Tetapkan s = max(a, b) dan t = ord_{m'}(10).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/12 = 1/(2^2·3) → a=2, b=0, m'=3 → s=2, t=ord_3(10)=1 (cek: 0,08(3)!). 1/14 = 1/(2·7) → s=1, t=6 (0,0(714285)!). 1/28 = 1/(2^2·7) → s=2, t=6 (0,03(571428)!). Latihan: prediksi (s, t) untuk 1/22, 1/35, dan 1/75.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku umum untuk seluruh bilangan rasional basis 10.</p>

  <h4>Keterkaitan</h4>
  <p>Teorema sentral Bab 8 yang menyatukan Bab 2 dan Bab 4. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira s = a + b alih-alih s = max(a, b) (mis. untuk 1/30 = 1/(2·5·3), s = 1, bukan 2).</p>

  </details>

  <details>
  <summary><h3>B. Memisahkan bagian tak berulang melalui pengalian 10^s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa mengalikan pecahan campuran dengan 10^s selalu menghasilkan bilangan bulat ditambah desimal periodik murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi 10^s · (a/m) = q + r/m'</li>
    <li>Uji bahwa gcd(r, m') = 1 sehingga periode tetap ord_{m'}(10)</li>
    <li>Rekonstruksi angka akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika m = 2^a·5^b·m' dan s = max(a, b), maka 10^s·(a/m) berbentuk pecahan tak murni dengan penyebut m' (relatif prima terhadap 10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung faktor k = 2^{s-a}·5^{s-b}.</li>
    <li>Bentuk pecahan (a·k)/m' lalu bagi bersusun menjadi q + r/m'.</li>
    <li>Pasang bagian bulat q (dengan koma s digit dari kanan) di depan blok periodik r/m'.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/6 (s=1, m'=3): 10/6 = 5/3 = 1 + 2/3 = 1,(6) → bagi 10 → 0,1(6). 1/12 (s=2, m'=3): 100/12 = 25/3 = 8 + 1/3 = 8,(3) → bagi 100 → 0,08(3)! Latihan: gunakan metode sama untuk 1/15 dan 1/22.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur praktis yang sangat efektif untuk menghindari pembagian bersusun penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung pecahan campuran dan periodik murni. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan angka nol penyekat setelah koma saat membagi q oleh 10^s (menulis 8/100 = 0,8 bukan 0,08).</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh faktor 2 dan 5 pada posisi dimulainya siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keluarga penyebut 1/7, 1/14, 1/28, 1/35 untuk melihat pergeseran titik mulai pengulangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua tetap memiliki panjang periode t = 6</li>
    <li>Awalan bergeser dari s = 0 ke s = 1 atau s = 2</li>
    <li>Isi blok digit juga bergeser sebagai kelipatan modulo 7</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan faktor 2 atau 5 pada penyebut tidak pernah mengubah panjang periode t = ord_{m'}(10), melainkan hanya menambah panjang awalan s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis m' bebas faktor 2 dan 5.</li>
    <li>Hitung t = ord_{m'}(10) sekali saja.</li>
    <li>Perbarui hanya nilai s = max(a, b) tiap kali pangkat 2 atau 5 bertambah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/7 = 0,(142857) (s=0,t=6); 1/14 = 0,0(714285) (s=1,t=6); 1/35 = 0,0(285714) (s=1,t=6); 1/28 = 0,03(571428) (s=2,t=6). Latihan: prediksi (s, t) dari 1/70 dan 1/175.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus selama pembilang tetap relatif prima terhadap 7.</p>

  <h4>Keterkaitan</h4>
  <p>Visualisasi sangat jelas dari teorema Bab 8A. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 1/14 memiliki periode 12 (2×6) karena adanya faktor 2.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari jebakan pecahan belum sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kasus saat pembilang membatalkan sebagian atau seluruh faktor 2, 5, atau m'.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 5/15 = 1/3 (awalan hilang dari s=1 ke s=0)</li>
    <li>Contoh 3/12 = 1/4 (periode hilang dari t=1 ke t=0)</li>
    <li>Contoh 2/14 = 1/7 (awalan hilang)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus s = max(a, b) dan t = ord_{m'}(10) hanya sah apabila gcd(pembilang, penyebut) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung d = gcd(pembilang, penyebut).</li>
    <li>Bagi keduanya oleh d.</li>
    <li>Baru terapkan rumus (s, t) pada pecahan tereduksi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>6/12 = 1/2 → (s=1, t=0); 2/14 = 1/7 → (s=0, t=6); 5/35 = 1/7 → (s=0, t=6). Latihan: temukan (s, t) eksak dari 10/28, 6/21, dan 15/60.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan domain yang wajib selalu diterapkan.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 2E dan 12. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus pada 2/14 tanpa membagi keluar faktor 2 sehingga keliru menjawab s = 1.</p>

  </details>

  <details>
  <summary><h3>E. Latihan penentuan pasangan (s, t) untuk penyebut campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan cepat awalan s dan periode t untuk berbagai penyebut ≤ 100.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam pecahan campuran tereduksi</li>
    <li>Faktorisasi lengkap 2^a · 5^b · m'</li>
    <li>Verifikasi satu soal dengan pembagian bersusun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bilangan rasional tereduksi a/m dapat diringkas tuntas oleh pasangan invarian (s, t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan pecahan.</li>
    <li>Pisahkan 2^a · 5^b dari m'.</li>
    <li>Tulis s = max(a, b) dan t = ord_{m'}(10).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: 1/24 → (3, 1); 1/44 → (2, 2); 1/55 → (1, 2); 1/65 → (1, 6); 1/88 → (3, 2); 1/92 → (2, 22). Latihan: tentukan (s, t) dari 7/120 dan 3/52.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan pembahasan desimal campuran. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor 5 di dalam pengurangan s saat menghitung 1/55 (s = 1, bukan 0).</p>

  </details>

</details>
<details>
<summary><h2>Bab 9: Periode pada penyebut gabungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan perhitungan panjang periode untuk penyebut komposit m' = p_1^{e_1}···p_r^{e_r} menggunakan Teorema Sisa Tiongkok dan kpk.</p>

  <details>
  <summary><h3>A. Rumus kpk (lcm) untuk dua faktor relatif prima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ord_{uv}(10) = lcm(ord_u(10), ord_v(10)) apabila gcd(u, v) = 1 dan gcd(uv, 10) = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan 10^t ≡ 1 (mod uv) dengan sistem mod u dan mod v</li>
    <li>Penerapan Teorema Sisa Tiongkok (Buku 08)</li>
    <li>Contoh 1/21, 1/33, 1/77, 1/91</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(u, v) = 1 dan keduanya relatif prima terhadap 10, maka panjang periode 1/(uv) tepat sama dengan lcm(ord_u(10), ord_v(10)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan m' menjadi u·v dengan gcd(u, v) = 1.</li>
    <li>Hitung t_1 = ord_u(10) dan t_2 = ord_v(10).</li>
    <li>Ambil lcm(t_1, t_2).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/91 = 1/(7·13): t(7)=6, t(13)=6 → lcm(6, 6) = 6 (bukan 36!). 1/287 = 1/(7·41): t(7)=6, t(41)=5 → lcm(6, 5) = 30. Latihan: hitung periode 1/119 (7·17) dan 1/187 (11·17).</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar seluruh penyebut gabungan coprime.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Buku 13 Bab 3D dan Buku 08. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan t_1 × t_2 alih-alih mengambil lcm(t_1, t_2) (salah pada 1/91 dan 1/77).</p>

  </details>

  <details>
  <summary><h3>B. Perluasan ke tiga faktor prima berbeda atau lebih</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang periode penyebut gabungan banyak prima lewat lcm berantai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat asosiatif lcm(t_1, t_2, t_3)</li>
    <li>Contoh 1/1001 = 1/(7·11·13) → periode hanya 6!</li>
    <li>Contoh 1/231 = 1/(3·7·11) → periode 6</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m' = p_1^{e_1} ··· p_r^{e_r} dengan semua p_i ≠ 2, 5, berlaku ord_{m'}(10) = lcm(ord_{p_1^{e_1}}(10), ..., ord_{p_r^{e_r}}(10)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung t_i = ord_{p_i^{e_i}}(10) untuk tiap faktor prima berpangkat.</li>
    <li>Hitung lcm semua nilai t_i.</li>
    <li>Simpulkan sebagai periode primitif 1/m'.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/1001 = 1/(7·11·13) → lcm(6, 2, 6) = 6 (0,(000999)!). 1/1111 = 1/(11·101) → lcm(2, 4) = 4 (0,(0009)!). Latihan: tentukan periode 1/3003 = 1/(3·7·11·13) dan 1/2701 = 1/(37·73).</p>

  <h4>Batas Cakupan</h4>
  <p>Terhubung erat dengan faktorisasi 10^t − 1 di Bab 3B.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa penyebut besar tidak selalu punya periode panjang. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan faktor 3^2 = 9 dari faktor prima lain sehingga salah menghitung lcm.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan faktor pangkat prima p^k dengan prima lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan p^k (Bab 6B) sebelum mengambil lcm dengan faktor prima lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 1/63 = 1/(9·7) → lcm(1, 6) = 6</li>
    <li>Contoh 1/189 = 1/(27·7) → lcm(3, 6) = 6</li>
    <li>Contoh 1/147 = 1/(3·49) → lcm(1, 42) = 42</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum mengambil lcm, setiap pangkat prima p_i^{e_i} wajib dievaluasi periodenya secara utuh terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan faktor prima yang sama menjadi p_i^{e_i}.</li>
    <li>Evaluasi ord_{p_i^{e_i}}(10) memakai aturan lifting Bab 6B.</li>
    <li>Ambil lcm dari semua hasil tersebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/189 = 1/(3^3·7): t(27) = 3, t(7) = 6 → lcm(3, 6) = 6. 1/147 = 1/(3·7^2): t(3) = 1, t(49) = 42 → lcm(1, 42) = 42. Latihan: hitung periode 1/297 = 1/(27·11) dan 1/363 = 1/(3·121).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus gcd(m', 10) = 1; faktor 2 dan 5 hanya menambah awalan s.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6B dan Bab 9A. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan t(3) = 1 untuk menggantikan t(27) = 3 saat menghitung periode 1/297.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung selisih batas atas φ(m') vs. periode aktual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan seberapa jauh periode gabungan jatuh di bawah φ(m') akibat faktorisasi coprime.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena λ(m') ≤ φ(m')/2 untuk komposit coprime ≥ 3, periode tidak pernah mencapai φ(m')</li>
    <li>Bukti singkat menggunakan sifat genap φ(u) dan φ(v)</li>
    <li>Contoh perbandingan 1/119 (t=48 vs. φ=96)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyebut gabungan m' = u·v dengan gcd(u, v) = 1 dan u, v ≥ 3 tidak pernah bisa memiliki periode penuh φ(m') karena lcm(φ(u), φ(v)) ≤ φ(u)φ(v)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung φ(m') = φ(u)·φ(v).</li>
    <li>Hitung L = lcm(φ(u), φ(v)) sebagai batas atas ketat (λ(m')).</li>
    <li>Bandingkan t = lcm(t_1, t_2) terhadap L dan φ(m').</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/119 = 1/(7·17): φ(119) = 6·16 = 96, batas ketat lcm(6, 16) = 48, dan periode aktual lcm(6, 16) = 48 = tepat separuh φ(119)! Latihan: hitung φ, λ, dan t aktual untuk 1/221 = 1/(13·17).</p>

  <h4>Batas Cakupan</h4>
  <p>Terhubung erat dengan ketiadaan akar primitif pada komposit di Buku 13 Bab 5B.</p>

  <h4>Keterkaitan</h4>
  <p>Penjelasan struktural penting bagi Bab 10 dan 16. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ada penyebut komposit dua prima ganjil yang bisa mencapai periode penuh φ(m').</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpadu penyebut gabungan beserta awalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan seluruh alat Bab 8 dan Bab 9 untuk menentukan (s, t) dari penyebut komposit umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat soal lengkap: 1/42, 1/84, 1/154, 1/182</li>
    <li>Pemisahan 2^a·5^b dari m'</li>
    <li>Pengambilan lcm untuk bagian m'</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penentuan (s, t) lengkap pada sembarang bilangan rasional dilakukan dalam tiga langkah baku: reduksi, pisahkan (2,5), lalu lcm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan pecahan tereduksi.</li>
    <li>Pisahkan 2^a·5^b → s = max(a, b).</li>
    <li>Faktorkan sisa m' dan ambil lcm periode tiap p_i^{e_i} → t.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: 1/42 = 1/(2·3·7) → (s=1, t=6); 1/84 = 1/(4·3·7) → (s=2, t=6); 1/154 = 1/(2·7·11) → (s=1, t=6); 1/182 = 1/(2·7·13) → (s=1, t=6). Latihan: tentukan (s, t) dari 1/210, 1/260, dan 1/330.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis penutup Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Bekal utama sebelum Bab 10 dan 14. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan kesalahan menyisakan faktor 2 di dalam m' atau melupakan salah satu faktor prima saat menghitung lcm.</p>

  </details>

</details>
<details>
<summary><h2>Bab 10: Batas atas dan bawah panjang periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara memberi batas atas dan bawah kasar untuk panjang periode 1/m tanpa menghitung ordo secara lengkap.</p>

  <details>
  <summary><h3>A. Batas atas dari fungsi Carmichael λ(m')</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan λ(m') sebagai batas atas yang jauh lebih tajam daripada φ(m') atau m−1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan m−1, φ(m'), dan λ(m')</li>
    <li>Pada m' = 1001, m−1=1000, φ=720, λ=6</li>
    <li>Penggunaan faktorisasi φ(p_i) untuk memprediksi periode maksimal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap periode desimal t = ord_{m'}(10) wajib membagi λ(m') = lcm(φ(p_1^{e_1}), ..., φ(p_r^{e_r})), sehingga t ≤ λ(m').</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan m' (bebas 2 dan 5).</li>
    <li>Hitung φ(p_i^{e_i}) untuk tiap faktor.</li>
    <li>Ambil lcm sebagai batas atas ketat λ(m').</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m' = 77 = 7·11: m−1=76, φ=60, sedangkan λ(77) = lcm(6, 10) = 30. Untuk m' = 221 = 13·17: φ=192, λ = lcm(12, 16) = 48. Latihan: bandingkan m−1, φ, dan λ untuk m' = 247 (13·19).</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi Carmichael dipakai secara operasional tanpa teori struktur lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 9D. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas kasar m−1 pada penyebut komposit berfaktor banyak.</p>

  </details>

  <details>
  <summary><h3>B. Batas bawah logaritmik t ≥ log_{10}(m' + 1)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa periode desimal 1/m' tidak pernah terlalu kecil karena 10^t − 1 ≥ m'.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat m' | (10^t − 1) memaksa 10^t − 1 ≥ m'</li>
    <li>Konsekuensi t ≥ ceil(log_{10}(m' + 1))</li>
    <li>Contoh batas tepat pada m' = 9 (t=1), 99 (t=2), 999 (t=3)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena 10^t − 1 merupakan kelipatan positif dari m', selalu berlaku 10^t − 1 ≥ m', yakni t ≥ ⌈log_{10}(m' + 1)⌉.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan banyak digit dari m'.</li>
    <li>Jika m' bukan 10^d − 1, periode minimal sama dengan jumlah digit m'.</li>
    <li>Bandingkan terhadap batas atas λ(m').</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m' = 1.001, jumlah digit = 4, sehingga periode minimal 4 (aktualnya 6). Untuk m' = 271 (3 digit), periode minimal 3 (aktualnya 5). Latihan: tentukan batas bawah logaritmik untuk m' = 73 dan m' = 137.</p>

  <h4>Batas Cakupan</h4>
  <p>Memberikan batas bawah cepat; bukti eksak ketajaman batas pada 10^d − 1.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis kuantitatif sederhana. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 1/97 bisa memiliki periode 1 digit (mustahil karena 10^1 − 1 = 9 < 97).</p>

  </details>

  <details>
  <summary><h3>C. Mengenali penyebut berperiode pendek dari faktorisasi 10^t − 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa penyebut tertentu (37, 41, 73, 101, 137, 271) memiliki periode mengejutkan pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi dari 999, 9999, 99999, 99999999</li>
    <li>Pengamatan 10^4 + 1 = 10.001 = 73 × 137</li>
    <li>Kontras terhadap prima periode penuh di dekatnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah prima p memiliki periode sangat pendek tepat apabila p membagi bilangan kecil 10^t − 1 atau 10^{t/2} + 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah p membagi salah satu bilangan 99...9 kecil atau 10^k + 1.</li>
    <li>Jika ya, periodenya langsung membagi t atau 2k.</li>
    <li>Hitung selisihnya dengan batas atas p−1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena 10^4 + 1 = 10.001 = 73 × 137, baik 1/73 maupun 1/137 hanya berperiode 8 (padahal batas atasnya 72 dan 136!). Latihan: faktorkan 10^3 + 1 = 1.001 untuk menjelaskan periode 6 pada 7, 11, dan 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Faktorisasi aljabar 10^k + 1 berguna untuk prediksi cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Pengayaan langsung dari Bab 3B. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira prima besar seperti 137 pasti punya periode puluhan digit.</p>

  </details>

  <details>
  <summary><h3>D. Menyaring paritas dan faktor 2 pada periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan kriteria 10^{(p-1)/2} mod p untuk mempersempit kandidat pembagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika 10^{(p-1)/2} ≡ 1 (mod p), periode t membagi (p−1)/2</li>
    <li>Contoh pada p = 31 (membagi 15), p = 37 (membagi 18), p = 41 (membagi 20)</li>
    <li>Penghematan setengah daftar kandidat pembagi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi tunggal 10^{(p-1)/2} mod p menentukan apakah periode t membagi (p−1)/2 (jika ≡ +1) atau memuat pangkat 2 tertinggi dari p−1 (jika ≡ −1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung v = 10^{(p-1)/2} mod p.</li>
    <li>Jika v ≡ 1, coret semua pembagi yang tidak membagi (p−1)/2.</li>
    <li>Jika v ≡ −1, coret semua pembagi ganjil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 37 (p−1 = 36): karena 10^3 = 1000 ≡ 1 (mod 37), jelas 10^{18} ≡ 1 sehingga periode membagi 18 (hasilnya 3). Untuk p = 19 (p−1 = 18): 10^9 ≡ −1, sehingga periode wajib genap (memuat 2). Latihan: uji status genap/ganjil periode 1/43.</p>

  <h4>Batas Cakupan</h4>
  <p>Terhubung dengan Kriteria Euler di Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi cepat sifat Buku 13 Bab 10D. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira v ≡ −1 berarti periode tepat sama dengan p−1.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat mengapit rentang periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penentuan rentang [batas bawah, batas atas ketat] dan periode eksak untuk lima penyebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan ⌈log_{10}(m'+1)⌉</li>
    <li>Menentukan λ(m')</li>
    <li>Mencari nilai t aktual di antara keduanya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap periode t selalu berada pada rentang ⌈log_{10}(m'+1)⌉ ≤ t ≤ λ(m') serta wajib membagi λ(m').</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis batas bawah logaritmik.</li>
    <li>Tulis batas atas λ(m').</li>
    <li>Uji pembagi λ(m') yang memenuhi batas bawah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m' = 101: rentang [3, 100], pembagi ≥ 3 adalah {4, 5, 10, ...}; uji 10^4 ≡ 1 → t = 4! Untuk m' = 271: rentang [3, 270] → t = 5. Latihan: tentukan rentang dan periode eksak untuk m' = 73 dan m' = 217 (7·31).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan estimasi sebelum blok tabel Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Persiapan langsung untuk Bab 16. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji nilai t = 2 untuk m' = 271 padahal sudah gagal batas bawah logaritmik.</p>

  </details>

</details>
<details>
<summary><h2>Bab 11: Tabel pecahan dan periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum tabel referensi terverifikasi pecahan 1/m untuk m = 2 hingga 30 lengkap dengan kategori, awalan s, periode t, dan blok digit.</p>

  <details>
  <summary><h3>A. Tabel lengkap 1/2 hingga 1/15</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan acuan kilat seluruh sifat desimal pecahan paling dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom m, faktorisasi, kategori, (s, t), ekspansi desimal</li>
    <li>Pemisahan jelas desimal berhenti, murni, dan campuran</li>
    <li>Pengecekan blok digit berulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh pecahan 1/2 sampai 1/15 mewakili ketiga kategori desimal lengkap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan faktorisasi tiap m.</li>
    <li>Hitung s = max(a, b) dan t = ord_{m'}(10).</li>
    <li>Salin blok digit berulang terverifikasi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cuplikan: 1/2=0,5; 1/3=0,(3); 1/4=0,25; 1/5=0,2; 1/6=0,1(6); 1/7=0,(142857); 1/8=0,125; 1/9=0,(1); 1/10=0,1; 1/11=0,(09); 1/12=0,08(3); 1/13=0,(076923); 1/14=0,0(714285); 1/15=0,0(6). Latihan: tutup kolom ekspansi lalu tuliskan kembali 1/12, 1/13, dan 1/14.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel acuan manual; dipakai di Bab 13 dan 14.</p>

  <h4>Keterkaitan</h4>
  <p>Rangkuman visual Bab 1–9. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menempatkan tanda kurung pada 1/15 (menulis 0,(06) alih-alih 0,0(6)).</p>

  </details>

  <details>
  <summary><h3>B. Tabel lanjutan 1/16 hingga 1/30</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi tabel acuan hingga m = 30, termasuk tiga prima periode penuh pertama (17, 19, 23, 29).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar m = 16 sampai 30</li>
    <li>Sorotan pada t = 16, 18, 22, 28</li>
    <li>Peringatan pada 1/27 (t = 3) dan 1/21 (t = 6)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang m = 16..30 memuat empat prima periode penuh berturut-turut: 17, 19, 23, dan 29.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi faktor 2 dan 5 terlebih dahulu.</li>
    <li>Catat t = ord_{m'}(10).</li>
    <li>Verifikasi dengan pembagian atau tabel faktor 10^t − 1.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Cuplikan: 1/17 (t=16), 1/19 (t=18), 1/21 (t=6), 1/22 (s=1,t=2), 1/23 (t=22), 1/24 (s=3,t=1), 1/25 (0,04), 1/27 (0,(037), t=3), 1/28 (s=2,t=6), 1/29 (t=28), 1/30 (s=1,t=1). Latihan: lengkapi nilai (s, t) untuk m = 16, 18, 20, 26.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada parameter (s, t) dan pola periode penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Acuan utama Bab 18. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 1/27 memiliki periode 9 (padahal 1/27 = 0,(037) berperiode 3).</p>

  </details>

  <details>
  <summary><h3>C. Tabel perbandingan prima 3 hingga 47</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara berdampingan nilai p, p−1, t = ord_p(10), dan rasio indeks k = (p−1)/t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prima p = 3, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47</li>
    <li>Kolom t dan k = (p−1)/t</li>
    <li>Identifikasi prima periode penuh (k = 1)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel indeks k = (p−1)/t menunjukkan secara instan berapa banyak siklus rotasi berbeda yang dimiliki keluarga a/p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung t = ord_p(10).</li>
    <li>Bagi p−1 dengan t untuk memperoleh k.</li>
    <li>Tandai k = 1 sebagai prima periode penuh.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: p=3(t=1,k=2), 7(6,1), 11(2,5), 13(6,2), 17(16,1), 19(18,1), 23(22,1), 29(28,1), 31(15,2), 37(3,12), 41(5,8), 43(21,2), 47(46,1). Latihan: hitung nilai (t, k) untuk p = 53 (t = 13, k = 4).</p>

  <h4>Batas Cakupan</h4>
  <p>Prima hingga 47; rujukan cepat untuk Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Data utama kajian kasus Bab 18. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mencatat t(43) = 42 (padahal 10^{21} ≡ 1 mod 43, jadi t = 21 dan k = 2).</p>

  </details>

  <details>
  <summary><h3>D. Cara memeriksa keabsahan baris tabel desimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan tiga pemeriksaan otomatis untuk mengaudit setiap baris tabel pecahan–periode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek syarat domain: s = max(a, b)</li>
    <li>Cek keterbagian t | λ(m')</li>
    <li>Cek jumlah dua paruh Teorema Midy saat m' prima dan t genap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah entri tabel periode desimal terjamin sehat jika lulus uji s, uji keterbagian t | λ(m'), dan uji 10^t ≡ 1 (mod m').</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan penyebut m.</li>
    <li>Pastikan s cocok dengan max(a, b).</li>
    <li>Pastikan t membagi λ(m') dan memenuhi 10^t ≡ 1 (mod m').</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit entri klaim '1/28 = 0,03(571428), s=2, t=6': m=2^2·7 → s=max(2,0)=2 (cocok!), m'=7 → t=6 | 6 (cocok!), 10^6 ≡ 1 (mod 7) (cocok!). Latihan: temukan kesalahan yang sengaja disisipkan pada klaim '1/37 = 0,(027), t=6'.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur audit mandiri sebelum publikasi tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga standar akurasi Bab 11–18. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima angka periode dari ingatan tanpa memeriksa apakah t | φ(m').</p>

  </details>

  <details>
  <summary><h3>E. Latihan melengkapi baris kosong tabel periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengisian cepat parameter (s, t) pada potongan tabel acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima baris dengan nilai m berbeda (m = 32, 33, 35, 39, 44)</li>
    <li>Pengisian faktorisasi, s, t, dan kategori</li>
    <li>Pengecekan hasil akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterampilan membaca dan melengkapi tabel memastikan seluruh konsep Bab 2–9 terserap secara operasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis faktorisasi prima tiap m.</li>
    <li>Hitung s dan t.</li>
    <li>Tentukan kategori desimal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: m=32 (2^5 → berhenti, s=5, t=0); m=33 (3·11 → murni, s=0, t=2); m=35 (5·7 → campuran, s=1, t=6); m=39 (3·13 → murni, s=0, t=6); m=44 (2^2·11 → campuran, s=2, t=2). Latihan: lengkapi baris m = 45, 48, 52, 55, 56.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis blok tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 11A–11D. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan faktor 5 pada 1/55 atau faktor 4 pada 1/52.</p>

  </details>

</details>
<details>
<summary><h2>Bab 12: Kesalahan umum desimal periodik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengompilasi lima miskonsepsi utama dalam desimal berulang, lengkap dengan contoh tandingan dan langkah pencegahannya.</p>

  <details>
  <summary><h3>A. Lupa menyederhanakan pecahan sebelum analisis faktor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kekeliruan klasifikasi akibat faktor bersama di pembilang dan penyebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 3/15 = 1/5 (berhenti, bukan campuran)</li>
    <li>Contoh 7/21 = 1/3 (periode 1, bukan 6)</li>
    <li>Aturan wajib langkah nol: hitung gcd(a, m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh teorema mengenai awalan s dan periode t hanya berlaku untuk pecahan tereduksi dengan gcd(a, m) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan a/m terlebih dahulu.</li>
    <li>Baru jalankan faktorisasi penyebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pecahan 14/28 terlihat memuat faktor 7 (seolah campuran periode 6), padahal setelah disederhanakan menjadi 1/2 = 0,5 (berhenti, 1 digit). Latihan: perbaiki klasifikasi keliru pada 6/30 dan 13/91.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan utama yang muncul di Bab 1, 2, 3, dan 8.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 2E dan 8D. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melihat angka 7 di penyebut 14/35 lalu mengklaim desimalnya berperiode 6.</p>

  </details>

  <details>
  <summary><h3>B. Menjumlahkan pangkat 2 dan 5 alih-alih mengambil maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus kebiasaan menghitung s = a + b pada desimal berhenti dan campuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 1/40 = 1/(2^3·5) → 0,025 (3 digit, bukan 4)</li>
    <li>Contoh 1/200 = 1/(2^3·5^2) → 0,005 (3 digit, bukan 5)</li>
    <li>Alasan: pasangan 2·5 sudah bergabung menjadi satu faktor 10</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang awalan atau desimal berhenti selalu ditentukan oleh nilai maksimum s = max(a, b), karena setiap pasang (2, 5) membentuk satu 10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis eksponen a dan b.</li>
    <li>Ambil angka terbesar di antara keduanya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/500 = 1/(2^2·5^3) = 0,002 memiliki tepat max(2, 3) = 3 digit (bukan 2+3 = 5 digit!). Latihan: buktikan mengapa 1/1000 memiliki 3 digit dan bukan 6 digit.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi rumus awalan Bab 2B dan 8A.</p>

  <h4>Keterkaitan</h4>
  <p>Pengingat langsung Bab 2B. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung panjang desimal 1/400 = 1/(2^4·5^2) sebagai 6 digit (padahal 0,0025 hanya 4 digit).</p>

  </details>

  <details>
  <summary><h3>C. Mengalikan periode dua faktor alih-alih mengambil kpk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan menghitung periode penyebut komposit sebagai hasil kali t_1·t_2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan 1/91 = 1/(7·13): periode = 6, bukan 36</li>
    <li>Contoh tandingan 1/77 = 1/(7·11): periode = 6, bukan 12</li>
    <li>Alasan: 10^6 sudah ≡ 1 mod 7 sekaligus mod 13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua faktor relatif prima, periode gabungannya selalu kpk: lcm(t_1, t_2), yang hanya sama dengan t_1·t_2 bila gcd(t_1, t_2) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung t_1 dan t_2.</li>
    <li>Cari gcd(t_1, t_2).</li>
    <li>Hitung lcm = t_1·t_2 / gcd(t_1, t_2).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 1/1001 = 1/(7·11·13), hasil kali periode adalah 6×2×6 = 72, padahal periode sebenarnya hanya lcm(6, 2, 6) = 6 (0,(000999))! Latihan: cari periode tepat 1/143 = 1/(11·13).</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi langsung Bab 9A.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan Buku 13 Bab 3D. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 1/1001 memiliki blok berulang 72 digit.</p>

  </details>

  <details>
  <summary><h3>D. Menghilangkan nol di depan blok digit berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa nol di depan periode adalah bagian sah yang wajib dipertahankan saat menghitung, memutar, maupun mengonversi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 1/11 = 0,(09), bukan 0,(9)</li>
    <li>Contoh 1/37 = 0,(027), bukan 0,(27)</li>
    <li>Contoh 1/101 = 0,(0099), bukan 0,(99)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika B = (10^t − 1)/m memiliki digit kurang dari t, tambahkan nol di depan hingga panjang blok tepat t digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung t terlebih dulu.</li>
    <li>Bagi 10^t − 1 dengan m.</li>
    <li>Bila hasil memiliki d < t digit, sisipkan (t − d) angka nol di kiri.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 1/41: t = 5, dan 99999/41 = 2439 (4 digit). Wajib sisipkan 1 nol di depan menjadi 0,(02439)! Tanpa nol, 0,(2439) adalah 2439/9999 ≈ 0,2439 (10 kali lipat terlalu besar!). Latihan: perbaiki penulisan 1/271 = 0,(369).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan teknis paling sering terjadi pada konversi balik.</p>

  <h4>Keterkaitan</h4>
  <p>Pengingat langsung Bab 1E dan 6C. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 1/101 = 0,(99) = 1 alih-alih 0,(0099).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa lima langkah audit desimal periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum urutan kerja standar bebas galat dari soal pecahan ke hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: sederhanakan gcd(a, m)</li>
    <li>Langkah 2: pisahkan 2^a·5^b → s = max(a, b)</li>
    <li>Langkah 3–5: lcm(t_i), jaga nol di depan, dan uji balik B·m' = 10^t − 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menjalankan lima langkah baku secara disiplin menghilangkan hampir semua kesalahan klasik pada topik desimal periodik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan pecahan.</li>
    <li>Pisahkan faktor 2 dan 5.</li>
    <li>Hitung periode via ord_{m'}(10) atau lcm.</li>
    <li>Pertahankan nol di depan blok.</li>
    <li>Uji balik bila diminta blok digit.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit soal '21/420': (1) gcd = 21 → 1/20. (2) 20 = 2^2·5 → s = max(2, 1) = 2, m' = 1. (3) Berhenti, t = 0. Hasil: 0,05! Latihan: jalankan lima langkah audit pada soal '14/280' dan '6/111'.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok kesalahan umum; masuk ke latihan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori ke paket latihan. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewati langkah 1 (penyederhanaan) ketika terburu-buru di ujian.</p>

  </details>

</details>
<details>
<summary><h2>Bab 13: Latihan pecahan berhenti</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang untuk mengidentifikasi pecahan berhenti, menghitung jumlah digit s, dan mengonversi eksak tanpa pembagian panjang.</p>

  <details>
  <summary><h3>A. Paket A: uji cepat berhenti atau tidak berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih seluruh pecahan berhenti dari satu daftar campuran tanpa membagi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam pecahan tereduksi dan belum tereduksi</li>
    <li>Pemeriksaan FPB sebelum faktorisasi</li>
    <li>Alasan singkat satu baris per soal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah pecahan berhenti jika dan hanya jika penyebut versi tereduksinya tidak memiliki faktor prima selain 2 dan 5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan tiap pecahan.</li>
    <li>Faktorkan penyebutnya.</li>
    <li>Pilih hanya yang berbentuk 2^a·5^b.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi: 9/15 = 3/5 (ya); 11/24 (tidak, ada 3); 21/140 = 3/20 (ya); 14/28 = 1/2 (ya); 5/35 = 1/7 (tidak, ada 7); 13/125 (ya). Latihan: uji 27/450, 19/76, 17/680, dan 22/165.</p>

  <h4>Batas Cakupan</h4>
  <p>Murni klasifikasi; panjang digit diulas pada Paket B.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 2A. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menandai 21/140 sebagai tidak berhenti karena lupa mencoret faktor 7.</p>

  </details>

  <details>
  <summary><h3>B. Paket B: menghitung tepat banyak digit desimal berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan s = max(a, b) pada lima penyebut besar berbentuk 2^a·5^b.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi cepat penyebut kelipatan 100 dan 1000</li>
    <li>Penggunaan sifat max(a, b)</li>
    <li>Verifikasi satu contoh dengan konversi 10^s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan 10 = 2·5 langsung memisahkan pangkat sisa 2 atau 5 dengan sangat cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan pecahan.</li>
    <li>Ubah penyebut ke 2^a·5^b.</li>
    <li>Hitung s = max(a, b).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: 3/16 → 2^4 → 4 digit; 7/80 → 2^4·5 → 4 digit; 9/625 → 5^4 → 4 digit; 13/2500 → 2^2·5^4 → 4 digit; 11/3200 → 2^7·5^2 → 7 digit. Latihan: tentukan banyak digit untuk 17/4000 dan 23/12500.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa perlu menuliskan nilai desimalnya kecuali pada soal konversi.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 2B. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 11/3200 memiliki 7+2 = 9 digit alih-alih max(7, 2) = 7 digit.</p>

  </details>

  <details>
  <summary><h3>C. Paket C: konversi eksak via faktor pelengkap 2 atau 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pecahan biasa menjadi desimal eksak dengan mengalikan pembilang oleh pangkat pelengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghafal pangkat kecil 2^k dan 5^k (125, 625, 16, 32)</li>
    <li>Penempatan koma tepat s digit dari kanan</li>
    <li>Uji perkalian balik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengalian oleh 5^k untuk penyebut 2^k (atau sebaliknya) bebas dari risiko galat pembagian panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung selisih eksponen |a − b|.</li>
    <li>Kalikan pembilang dengan 5^{a-b} (jika a > b) atau 2^{b-a} (jika b > a).</li>
    <li>Geser koma s digit ke kiri.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>3/16: ×625 → 1875/10000 = 0,1875. 7/250: ×4 → 28/1000 = 0,028. 9/40: ×25 → 225/1000 = 0,225. Latihan: ubah 13/125, 5/32, dan 11/800 secara eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus penyebut berhenti.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 2D. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung 5^4 = 625 menjadi 125.</p>

  </details>

  <details>
  <summary><h3>D. Paket D: soal kebalikan desimal berhenti ke pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah desimal berhenti ke pecahan biasa paling sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis sebagai integer / 10^s</li>
    <li>Membagi keluar faktor 2 dan 5 seoptimal mungkin</li>
    <li>Pengecekan hasil akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap desimal berhenti selalu memiliki penyebut bentuk 2^a·5^b setelah disederhanakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung banyak digit belakang koma s.</li>
    <li>Tulis angka tanpa koma di atas 10^s.</li>
    <li>Bagi berulang oleh 2 dan 5 selama masih bisa.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>0,0625 = 625/10000 = 1/16. 0,0375 = 375/10000 = 3/80. 0,128 = 128/1000 = 16/125. Latihan: ubah 0,008, 0,044, dan 0,275 ke pecahan tereduksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendamping sebelum desimal berulang di Bab 7 dan 14.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan simetri konversi dua arah. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti di 128/1000 atau 16/125 belum dicek faktor 2/5-nya.</p>

  </details>

  <details>
  <summary><h3>E. Paket E: analisis singkat kapan pecahan berhenti di basis lain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pengayaan ringan membandingkan syarat berhenti di basis 10, basis 2 (biner), dan basis 12.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis 2: hanya penyebut 2^a (jadi 1/5 = 0,2 tidak berhenti di biner!)</li>
    <li>Basis 12: hanya penyebut 2^a·3^b (jadi 1/3 berhenti = 0,4_12)</li>
    <li>Penerapan konsep pada komputer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam basis b, pecahan tereduksi a/m berhenti jika dan hanya jika setiap faktor prima m membagi b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan basis b.</li>
    <li>Bandingkan himpunan faktor prima m terhadap faktor prima b.</li>
    <li>Putuskan apakah berhenti.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>1/5 berhenti di basis 10 tetapi berulang di basis 2 (0,00110011...). 1/3 berulang di basis 10 tetapi berhenti di basis 12 (0,4_{12})! Latihan: periksa apakah 1/6 dan 1/7 berhenti di basis 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan pengayaan singkat; aritmetika biner komputer berada di bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan peran khusus 10 = 2·5. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 0,1 (sepersepuluh) tersimpan secara eksak di dalam bilangan pecahan biner komputer.</p>

  </details>

</details>
<details>
<summary><h2>Bab 14: Latihan periode</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan latihan berjenjang untuk menentukan panjang periode t, awalan s, dan memverifikasi blok digit berulang.</p>

  <details>
  <summary><h3>A. Paket A: periode penyebut prima kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang periode 1/p memakai ordo 10 modulo p pada prima 7 hingga 43.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan ord_p(10) dan sifat faktorisasi p−1</li>
    <li>Reduksi basis 10 mod p</li>
    <li>Pengecekan satu contoh Teorema Midy</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keterampilan menghitung ord_p(10) adalah inti utama seluruh perhitungan periode desimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan p−1.</li>
    <li>Uji pembagi sejati p−1 dengan kuadrat berulang.</li>
    <li>Tentukan nilai t minimal.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: 1/7→6, 1/13→6, 1/17→16, 1/19→18, 1/31→15, 1/37→3, 1/41→5, 1/43→21. Latihan: tentukan periode 1/53 dan 1/61.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada prima; penyebut gabungan ada di Paket B.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 4 dan 5. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mencatat periode 1/43 sebagai 42 alih-alih 21.</p>

  </details>

  <details>
  <summary><h3>B. Paket B: periode penyebut gabungan dan pangkat prima</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penggabungan aturan p^k dan lcm(t_1, ..., t_r).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1/21, 1/27, 1/33, 1/49, 1/77, 1/91, 1/121</li>
    <li>Pemakaian teorema lifting 1/p^2</li>
    <li>Pengambilan lcm terakhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap penyebut komposit m' selalu diurai menjadi pangkat prima terlebih dulu sebelum mengambil lcm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan m' ke bentuk prima berpangkat.</li>
    <li>Tentukan periode masing-masing p_i^{e_i}.</li>
    <li>Hitung lcm seluruh nilai.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: 1/21→6, 1/27→3, 1/33→2, 1/49→42, 1/77→6, 1/91→6, 1/121→22. Latihan: tentukan periode 1/143, 1/189, dan 1/273 (3·7·13).</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa awalan s; soal campuran (s, t) di Paket C.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 6B dan 9. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil lcm(t(3), t(7)) saat penyebut memuat 3^3 = 27.</p>

  </details>

  <details>
  <summary><h3>C. Paket C: menentukan pasangan lengkap (s, t)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji penentuan serentak awalan s dan panjang periode t pada pecahan umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecahan belum tereduksi</li>
    <li>Penyebut memuat faktor 2, 5, dan prima lain</li>
    <li>Verifikasi dua contoh dengan pembagian singkat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (s, t) mendeskripsikan sepenuhnya struktur ekspansi desimal setiap bilangan rasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Sederhanakan pecahan.</li>
    <li>Pisahkan 2^a·5^b → s = max(a, b).</li>
    <li>Hitung t = ord_{m'}(10).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi: 3/14 → (1, 6); 5/24 → (3, 1); 7/44 → (2, 2); 9/110 = 9/(2·5·11) → (1, 2); 14/35 = 2/5 → (1, 0). Latihan: tentukan (s, t) dari 11/56, 13/130, dan 21/168.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis penuh Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Rujukan langsung sebelum Bab 15. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi keluar faktor 7 atau 21 pada 21/168 = 1/8.</p>

  </details>

  <details>
  <summary><h3>D. Paket D: menggunakan Teorema Midy sebagai uji blok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih verifikasi cepat blok digit berulang berperiode genap memakai penjumlahan dua paruh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah dua paruh = 99...9</li>
    <li>Menemukan digit hilang dari separuh blok pertama</li>
    <li>Penerapan pada 1/7, 1/13, 1/17, dan 1/19</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima p berperiode genap 2k, paruh kedua blok digit selalu dapat langsung ditulis sebagai komplemen 9 dari paruh pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung k digit pertama blok berulang.</li>
    <li>Kurangkan setiap digit dari angka 9.</li>
    <li>Tempelkan hasilnya sebagai k digit kedua.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 1/19 (periode 18, k = 9): 9 digit pertama = 052631578; komplemen 9-nya = 947368421! Jadi 1/19 = 0,(052631578947368421)! Latihan: temukan 8 digit kedua dari 1/17 dari 8 digit pertamanya 05882352.</p>

  <h4>Batas Cakupan</h4>
  <p>Memangkas separuh kerja pembagian bersusun untuk prima periode penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 4E. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan panjang periode sudah genap dan penyebutnya prima sebelum memakai komplemen 9.</p>

  </details>

  <details>
  <summary><h3>E. Paket E: soal pembuktian ringan terkait periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih argumentasi deduktif berbasis 10^t ≡ 1 (mod m).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti 1/p tidak mungkin berperiode 1 kecuali p = 3</li>
    <li>Bukti 1/p tidak mungkin berperiode 2 kecuali p = 11</li>
    <li>Bukti t(p) = 3 hanya mungkin untuk p = 37</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai-nilai periode kecil t sangat terbatas karena faktorisasi 10^t − 1 hanya mengandung sedikit bilangan prima.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan p | (10^t − 1).</li>
    <li>Faktorkan 10^t − 1 untuk t = 1, 2, 3.</li>
    <li>Buang prima yang sudah muncul pada t lebih kecil.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>t=1: 10−1=9=3^2 → hanya p=3. t=2: 100−1=99=9·11 → hanya p=11. t=3: 1000−1=999=27·37 → hanya p=37! Latihan: tentukan semua bilangan prima p yang membuat 1/p memiliki periode tepat 4 (hasil: hanya p = 101).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan bukti singkat yang bersih dan elegan.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 3A–3B. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan p = 3 dalam daftar prima berperiode tepat 2 karena 3 | 99.</p>

  </details>

</details>
<details>
<summary><h2>Bab 15: Soal cerita siklus angka desimal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep periode desimal ke soal praktis: mencari digit ke-N, membaca pola rotasi jadwal, dan memeriksa penjumlahan blok.</p>

  <details>
  <summary><h3>A. Menentukan digit ke-N di belakang koma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan angka ke-1000 atau ke-2026 di belakang koma dari pecahan periodik murni maupun campuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi N mod t untuk periodik murni</li>
    <li>Pengurangan awalan s sebelum mereduksi (N − s) mod t untuk campuran</li>
    <li>Penanganan sisa 0 sebagai digit terakhir blok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk desimal periodik campuran dengan awalan s dan periode t, digit ke-N (N > s) sama dengan digit ke-r dalam blok periode, dengan r ≡ N − s (mod t) dan 1 ≤ r ≤ t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan awalan s, periode t, dan blok digit berulang.</li>
    <li>Jika N ≤ s, baca langsung dari awalan.</li>
    <li>Jika N > s, hitung sisa pembagian (N − s) oleh t; jika sisa 0, ambil digit ke-t.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Digit ke-2026 dari 1/7 = 0,(142857): s=0, t=6. 2026 = 6×337 + 4 → sisa 4 → digit ke-4 adalah 8! Digit ke-100 dari 1/14 = 0,0(714285): s=1, t=6. (100−1) = 99 = 6×16 + 3 → digit ke-3 blok adalah 4! Latihan: cari digit ke-500 dari 1/13 dan 1/12.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup digit sangat jauh tanpa menulis seluruh angka.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi paling umum desimal periodik. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mereduksi N mod t pada desimal campuran tanpa mengurangi panjang awalan s terlebih dulu.</p>

  </details>

  <details>
  <summary><h3>B. Menjumlahkan N digit pertama di belakang koma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah seluruh digit dari posisi 1 sampai ke-N menggunakan jumlah satu blok penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan awalan + q × (jumlah 1 blok) + sisa r digit</li>
    <li>Pemanfaatan Teorema Midy: jumlah 1 blok prima berperiode genap 2k selalu tepat 9k!</li>
    <li>Contoh pada 1/7 (jumlah blok = 27 = 9×3) dan 1/17 (72 = 9×8)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada prima periode genap 2k, Teorema Midy menjamin jumlah semua digit dalam satu blok periode tepat 9k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung s, t, dan jumlah satu blok S_blok.</li>
    <li>Bagi N − s dengan t untuk memperoleh hasil bagi q dan sisa r.</li>
    <li>Total = S_awal + q·S_blok + S_sisa.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jumlah 100 digit pertama 1/7: 100 = 6×16 + 4. S_blok = 1+4+2+8+5+7 = 27 (= 9×3!). S_sisa = 1+4+2+8 = 15. Total = 16×27 + 15 = 447! Latihan: hitung jumlah 200 digit pertama dari 1/13.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan cepat berbasis struktur blok.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 4E dan Bab 15A. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengambil 9×6 = 54 (mengira k = t) alih-alih 9×3 = 27 (k = t/2).</p>

  </details>

  <details>
  <summary><h3>C. Mendeteksi salah ketik pada laporan pecahan berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan panjang periode dan jumlah digit sebagai alat audit cepat untuk laporan desimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek jumlah digit blok terhadap t | λ(m')</li>
    <li>Cek jumlah dua paruh Teorema Midy</li>
    <li>Cek digit terakhir lewat 10^t − 1 = m·B</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu digit saja yang keliru disalin pada blok 1/p akan langsung merusak pasangan komplemen 9 pada Teorema Midy.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bagi blok jadi dua paruh.</li>
    <li>Jumlahkan setiap pasangan digit bersesuaian.</li>
    <li>Tandai posisi yang jumlahnya bukan 9.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dilaporkan 1/13 = 0,(076924). Uji Midy: 076 + 924 = 1000 ≠ 999! Langsung terdeteksi digit akhir salah (seharusnya 3: 076+923=999). Latihan: temukan satu digit keliru pada klaim 1/17 = 0,(0588235294117657).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi pemeriksaan galat manusia.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Teorema Midy dengan kontrol kualitas data. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan 3 digit awal sehingga melewatkan salah ketik di paruh akhir blok.</p>

  </details>

  <details>
  <summary><h3>D. Siklus rotasi harga atau proporsi dengan 1/7</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat siklik 142857 dalam pemecahan cepat proporsi per-tujuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung 2/7, 3/7, 4/7, 5/7, 6/7 secara instan</li>
    <li>Urutan mulai digit terbesar ke terkecil</li>
    <li>Mengenal siklus serupa pada 1/13</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui satu blok 142857 memungkinkan penulisan seluruh enam pecahan k/7 tanpa melakukan satu pun pembagian baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Urutkan digit blok {1, 2, 4, 5, 7, 8} dari terkecil hingga terbesar.</li>
    <li>Untuk k/7, mulai baca siklus dari digit terkecil ke-k.</li>
    <li>Salin 6 digit memutar.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Urutan naik digit: 1 (1/7), 2 (2/7), 4 (3/7), 5 (4/7), 7 (5/7), 8 (6/7). Maka 5/7 langsung mulai dari 7 → 0,(714285)! Latihan: gunakan metode sama untuk menuliskan 4/7 dan 6/7.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi elegan dari sifat bilangan siklik Bab 5B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 1F dan 5B. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira urutan naik digit selalu berurutan (1, 2, 3, 4, 5, 6), padahal yang diurutkan adalah digit yang muncul di 142857.</p>

  </details>

  <details>
  <summary><h3>E. Latihan pemodelan soal cerita periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembacaan soal kontekstual untuk menentukan apakah yang diminta digit ke-N, jumlah digit, atau nilai pecahannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi parameter N, s, t, dan blok</li>
    <li>Pemilihan rumus reduksi yang sesuai</li>
    <li>Penulisan kesimpulan akhir dengan satuan jelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh soal cerita desimal periodik bermuara pada tiga operasi: mencari sisa (N−s) mod t, mengalikan blok penuh, atau konversi ke pecahan biasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ekspansi desimal baku beserta (s, t).</li>
    <li>Ekstrak pertanyaan (digit tunggal / jumlah / pecahan).</li>
    <li>Lakukan perhitungan modular dan verifikasi batas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tampilan kode menampilkan digit 1/21 = 0,(047619) berulang satu digit per detik mulai dari digit pertama. Digit apakah yang muncul pada detik ke-125? Jawab: 125 = 6×20 + 5 → digit ke-5 blok 047619 adalah 1. Latihan: tentukan digit ke-1000 dari 1/14.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok aplikasi kontekstual.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 1–9 dan Bab 15. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab sisa 5 tanpa melihat digit ke-5 dari blok berulang.</p>

  </details>

</details>
<details>
<summary><h2>Bab 16: Heuristik perbandingan periode pecahan besar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memantapkan heuristik cepat membandingkan dan menaksir panjang periode dua pecahan besar tanpa menghitung seluruh blok digitnya.</p>

  <details>
  <summary><h3>A. Membandingkan periode dua prima p_1 dan p_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai mana di antara dua prima yang cenderung memiliki periode lebih panjang dari struktur p−1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prima aman p = 2q + 1 memiliki peluang tinggi mencapai t = p−1 atau (p−1)/2</li>
    <li>Prima dengan p−1 memuat banyak faktor kecil memberi lebih banyak kemungkinan t pendek</li>
    <li>Contoh perbandingan p = 37 vs. p = 47</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur faktorisasi p−1 dan status residu kuadratik 10 mod p menjadi penentu utama besar-kecilnya periode t = ord_p(10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan p_1 − 1 dan p_2 − 1.</li>
    <li>Hitung 10^{(p-1)/2} mod p untuk masing-masing.</li>
    <li>Perkirakan periode dari pembagi besar yang tersisa.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan p = 37 (36 = 2^2·3^2 → banyak pembagi kecil, aktual t = 3) vs. p = 47 (46 = 2·23 prima aman → aktual t = 46!). Latihan: bandingkan struktur 1/41 vs. 1/59.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis heuristik sebelum hitungan eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 5D dan 10C. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan prima yang lebih besar pasti punya periode lebih panjang.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir dampak penambahan satu faktor prima ke penyebut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi apakah mengalikan penyebut m' dengan prima baru q memperpanjang periode atau tidak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila t(q) | t(m'), periode tidak berubah sama sekali!</li>
    <li>Bila gcd(t(q), t(m')) = 1, periode melonjak menjadi t(m')·t(q)</li>
    <li>Contoh 1/7 → 1/77 (tetap 6) vs. 1/7 → 1/287 (melonjak jadi 30)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat mengalikan penyebut m' dengan prima baru q (coprime), periode baru adalah t(m') · [t(q) / gcd(t(m'), t(q))].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan t(m') dan t(q).</li>
    <li>Hitung faktor pengali F = t(q) / gcd(t(m'), t(q)).</li>
    <li>Jika F = 1, periode tetap; jika F > 1, periode membesar F kali lipat.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambah faktor 11 ke 7: F = 2 / gcd(6, 2) = 1 → tetap 6! Menambah faktor 41 ke 7: F = 5 / gcd(6, 5) = 5 → melonjak 5× menjadi 30! Latihan: hitung faktor pengali F saat menambah faktor 101 ke 1/11.</p>

  <h4>Batas Cakupan</h4>
  <p>Murni aplikasi rumus lcm.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 9A. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap tambahan faktor prima pada penyebut pasti selalu memperpanjang blok desimal.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur ketidakefisienan batas atas naif m−1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat contoh ekstrem rasio t / (m−1) yang sangat kecil pada penyebut komposit dan prima tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1/37: t/(p−1) = 3/36 = 8,3%</li>
    <li>1/1001: t/(m−1) = 6/1000 = 0,6%</li>
    <li>1/9999: t/(m−1) = 4/9998 = 0,04%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio t/(m−1) dapat mendekati nol seiring membesarnya m ketika m dipilih dari pembagi 10^k − 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan t aktual dari 10^t − 1.</li>
    <li>Bagi t dengan m−1.</li>
    <li>Tafsirkan betapa jauh batas atas naif meleset.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk m = 10^6 − 1 = 999.999, periode 1/m hanya 6 digit, sedangkan batas atas naif m−1 hampir satu juta (rasio 0,0006%)! Latihan: hitung rasio t/(p−1) untuk p = 137 (t = 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi ekstrem batas atas naif.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perlunya teori ordo dan λ(m'). Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai m−1 sebagai taksiran periode wajar untuk penyebut seperti 10^k − 1.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir panjang blok pada pembagi 10^k + 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan fakta 10^k ≡ −1 (mod m) untuk menebak periode tepat 2k secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi dari 10^1 + 1 = 11 (t = 2)</li>
    <li>Pembagi dari 10^2 + 1 = 101 (t = 4)</li>
    <li>Pembagi dari 10^3 + 1 = 1001 (t = 6) dan 10^4 + 1 = 10001 (t = 8)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap faktor prima p yang membagi 10^k + 1 dan tidak membagi 10^d + 1 untuk d | k (d < k, k/d ganjil) memiliki periode tepat 2k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Faktorkan 10^k + 1.</li>
    <li>Periksa apakah faktor tersebut baru.</li>
    <li>Langsung tetapkan t = 2k.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>10^4 + 1 = 73 × 137 → kedua prima langsung berperiode 2×4 = 8! 10^2 + 1 = 101 → berperiode 4. Latihan: gunakan fakta 10^5 + 1 = 11 × 9091 untuk menentukan periode 1/9091 (hasil: 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Trik estimasi cepat sangat efektif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi faktorisasi 10^k − 1 di Bab 3B. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab t = k (bukan 2k) saat mengetahui p | (10^k + 1).</p>

  </details>

  <details>
  <summary><h3>E. Latihan estimasi dan perbandingan lima pecahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengurutan cepat lima pecahan dari periode terpendek hingga terpanjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar: 1/37, 1/101, 1/137, 1/27, 1/31</li>
    <li>Penggunaan faktorisasi 10^k ± 1 dan ord_p(10)</li>
    <li>Pengurutan akhir dan verifikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengurutkan periode secara benar membutuhkan pemeriksaan faktor 10^k ± 1 alih-alih mengurutkan besar penyebutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari periode masing-masing pecahan.</li>
    <li>Urutkan dari t terkecil hingga terbesar.</li>
    <li>Periksa perbedaan dengan urutan nilai penyebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Urutan periode naik: 1/27 (3) = 1/37 (3) < 1/101 (4) < 1/137 (8) < 1/31 (15)! Perhatikan 1/31 memiliki penyebut lebih kecil daripada 101 dan 137 tetapi periodenya paling panjang! Latihan: urutkan periode 1/19, 1/41, 1/73, 1/91, dan 1/999.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis blok estimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan Bab 10 dan 16. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurutkan panjang periode berdasarkan besar angka penyebut (mengira t(137) > t(31)).</p>

  </details>

</details>
<details>
<summary><h2>Bab 17: Periode dan struktur sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah struktur aljabar subgrup sisa yang dihasilkan oleh pangkat 10 modulo m' serta cara membentuk koset-koset siklus pada pecahan a/m'.</p>

  <details>
  <summary><h3>A. Subgrup pangkat sepuluh H = ⟨10⟩ di (ℤ/m'ℤ)*</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvisualisasikan seluruh sisa yang muncul selama pembagian 1/m' sebagai satu subgrup berordo t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar elemen H = {1, 10, 10^2, ..., 10^{t-1}} mod m'</li>
    <li>Bukti ukuran subgrup |H| tepat sama dengan panjang periode t</li>
    <li>Kasus H = seluruh grup (prima periode penuh)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan sisa yang dikunjungi saat membagi 1 oleh m' (dengan gcd(m', 10) = 1) tepat membentuk subgrup siklik H = ⟨10⟩ berorde t di dalam (ℤ/m'ℤ)*.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung 10^0, 10^1, ... mod m' hingga kembali ke 1.</li>
    <li>Catat himpunan H yang terbentuk.</li>
    <li>Bandingkan ukuran |H| terhadap φ(m').</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada m' = 13: H = {1, 10, 9, 12, 3, 4} (6 elemen). Tidak satu pun sisa di luar H muncul saat membagi 1/13! Latihan: tuliskan himpunan sisa H untuk m' = 21 (6 elemen).</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasan subgrup tetap membumi dan konkret; teori grup abstrak penuh ada di cabang Aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Penjelasan struktural dari Bab 1F dan 5E. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sisa 2 bisa muncul pada pembagian bersusun 1/13.</p>

  </details>

  <details>
  <summary><h3>B. Koset-koset sisa dan banyaknya siklus rotasi k = φ(m')/t</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pecahan 2/13 menghasilkan blok digit yang benar-benar berbeda dari 1/13.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan koset a·H = {a·10^j mod m'}</li>
    <li>Partisi seluruh residu tereduksi menjadi tepat k = φ(m')/t koset saling lepas</li>
    <li>Contoh dua koset mod 13 dan empat koset mod 53</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua pecahan tereduksi a/m' dan b/m' memiliki blok digit berulang yang merupakan rotasi siklik satu sama lain jika dan hanya jika a dan b berada pada koset yang sama dari H = ⟨10⟩.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis subgrup H = ⟨10⟩.</li>
    <li>Ambil satu angka c di luar H untuk membentuk koset kedua c·H.</li>
    <li>Ulangi hingga seluruh residu tereduksi terbagi habis menjadi k koset.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada mod 13 (φ = 12, t = 6 → k = 2 koset): H = {1, 3, 4, 9, 10, 12} (blok 076923) dan 2H = {2, 5, 6, 7, 8, 11} (blok 153846)! Latihan: pisahkan 12 elemen residu mod 21 menjadi dua koset berukuran 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup hanya residu relatif prima terhadap m'.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 5E dengan bahasa koset sederhana. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 2/13 hanyalah pergeseran siklik dari 1/13.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa koset −H muncul saat −1 ∉ H</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pasangan komplemen sembilan antar-dua pecahan berbeda ketika periode t ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada periode genap: −1 ∈ H sehingga −H = H (Midy dalam satu blok!)</li>
    <li>Pada periode ganjil: −1 ∉ H sehingga −H terpisah (Midy antar-dua blok berbeda!)</li>
    <li>Contoh 1/41 (02439) dan 40/41 (97560): jumlahnya 99999!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p prima ganjil berperiode ganjil t, maka blok digit 1/p dan blok digit (p−1)/p merupakan komplemen sembilan satu sama lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah t ganjil.</li>
    <li>Hitung blok t-digit B untuk 1/p.</li>
    <li>Untuk memperoleh blok (p−1)/p, kurangkan setiap digit B dari 9.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 41 (t = 5 ganjil): 1/41 = 0,(02439) → komplemen 9 adalah 97560 → 40/41 = 0,(97560)! Cek: 02439 + 97560 = 99999! Latihan: gunakan aturan ini untuk menentukan blok digit 36/37 dari 1/37 = 0,(027).</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan menarik dari Teorema Midy Bab 4E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan simetri blok periode ganjil. Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 1/41 tidak memiliki hubungan komplemen sembilan sama sekali karena periodenya ganjil.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan jumlah blok dengan sisa awal pada k/m'</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan digit pertama setiap blok dengan rumus floor(10·a / m').</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Digit ke-j dari a/m' diberikan oleh ⌊10·(a·10^{j-1} mod m') / m'⌋</li>
    <li>Konsistensi pergeseran saat a diganti 10·a mod m'</li>
    <li>Verifikasi pada 1/7 dan 3/7</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap langkah pembagian bersusun memetakan sisa saat ini r ke digit q = ⌊10r/m'⌋ dan sisa berikutnya (10r mod m').</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan sisa awal a.</li>
    <li>Hitung digit pertama q = ⌊10a/m'⌋.</li>
    <li>Ulangi dengan sisa baru (10a mod m').</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3/7: r=3 → q=⌊30/7⌋=4 (sisa 2) → q=⌊20/7⌋=2 (sisa 6) → ... menghasilkan 0,(428571), tepat cocok sebagai pergeseran 2 langkah dari 1/7! Latihan: gunakan rumus ini untuk menghitung 3 digit awal 5/13.</p>

  <h4>Batas Cakupan</h4>
  <p>Koneksi algoritmik langsung antara kongruensi dan desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 1A dan Bab 17A. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagian bulat ke atas alih-alih floor saat menghitung digit.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memetakan semua siklus pecahan pada mod 13 dan mod 37</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pengelompokan koset dan pengamatan pasangan komplemen −H pada dua prima berperiode pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua koset mod 13 (t = 6, genap)</li>
    <li>Pasangan koset mod 37 (t = 3, ganjil: 1/37 dan 36/37)</li>
    <li>Verifikasi total residu = p−1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh pecahan a/p (1 ≤ a ≤ p−1) selalu habis terbagi dalam k = (p−1)/t blok siklik berukuran t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung t dan k.</li>
    <li>Kelompokkan elemen 1..p−1 ke dalam k koset.</li>
    <li>Tandai pasangan komplemen 9.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod 37 (t=3, k=12 siklus): siklus pertama {1, 10, 26} (blok 027); komplemen negatifnya {36, 27, 11} (blok 972); cek 027+972=999! Latihan: cari satu pasangan komplemen koset lain pada mod 37 mulai dari 2/37.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sintesis struktur sisa sebelum Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar kajian kasus akhir Bab 18. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan verifikasi bahwa irisan dua koset berbeda harus kosong.</p>

  </details>

</details>
<details>
<summary><h2>Bab 18: Kajian kasus tabel periode penyebut prima</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh Buku 14 melalui penyusunan dan audit penuh tabel periode penyebut prima p ∈ [3, 47] serta jembatan menuju Rumpun 04 (Residu Kuadratik).</p>

  <details>
  <summary><h3>A. Tahap 1: pemilahan faktor prima p−1 untuk p ≤ 47</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan data dasar faktorisasi φ(p) = p−1 bagi 13 bilangan prima ganjil (≠ 5) di bawah 50.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar p = 3, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47</li>
    <li>Faktorisasi prima p−1 masing-masing</li>
    <li>Penentuan daftar pembagi prima yang perlu diuji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum menghitung ord_p(10), seluruh faktorisasi p−1 disusun agar pengujian berjalan terstruktur tanpa pengulangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Catat p−1 untuk setiap prima p ≤ 47 (p ≠ 2, 5).</li>
    <li>Faktorkan ke bentuk prima.</li>
    <li>Daftarkan kandidat eksponen (p−1)/q.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: 31→30(2·3·5); 37→36(2^2·3^2); 41→40(2^3·5); 43→42(2·3·7); 47→46(2·23). Latihan: tambahkan baris p = 53, 59, dan 61.</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah pembuka proyek akhir Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 4C dan 11C. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memfaktorkan 46 = 2·23 atau mengira 43 prima ber-φ = 40.</p>

  </details>

  <details>
  <summary><h3>B. Tahap 2: evaluasi 10^{(p-1)/2} mod p dan status kuadratik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan semua prima ≤ 47 menjadi dua kelompok: 10^{(p-1)/2} ≡ +1 (periode tak mungkin penuh) dan ≡ −1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok +1: p = 3, 13, 31, 37, 41, 43 (tidak mungkin periode penuh!)</li>
    <li>Kelompok −1: p = 7, 11, 17, 19, 23, 29, 47 (kandidat periode penuh)</li>
    <li>Catatan pola p mod 40</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari 13 prima ganjil (≠ 5) di bawah 50, enam langsung gugur dari kandidat periode penuh hanya dengan uji tanda 10^{(p-1)/2} mod p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Evaluasi 10^{(p-1)/2} mod p untuk tiap prima.</li>
    <li>Pisahkan ke kelompok +1 dan −1.</li>
    <li>Periksa kesesuaiannya dengan residu kuadratik (pratinjau Buku 15).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan menarik: dari 7 prima di kelompok −1, enam di antaranya benar-benar periode penuh (7, 17, 19, 23, 29, 47) dan hanya satu yang gagal (p = 11 karena 10^2 ≡ 1 mod 11)! Latihan: uji p = 53 dan p = 59 masuk kelompok mana.</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan daya saring tinggi dari Kriteria Euler sebelum masuk Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung ke Buku 15. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret p = 11 di kelompok +1 (padahal 10^5 = (−1)^5 ≡ −1 mod 11!).</p>

  </details>

  <details>
  <summary><h3>C. Tahap 3: verifikasi akhir ord_p(10) dan indeks siklus k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci nilai eksak panjang periode t = ord_p(10) dan banyak siklus rotasi k = (p−1)/t bagi semua 13 prima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel t eksak terverifikasi</li>
    <li>Pengecekan minimalitas 10^{t/q} ≢ 1 (mod p)</li>
    <li>Statistik: 6 prima periode penuh dari 13 (46,2%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh nilai t pada tabel akhir wajib terverifikasi baik syarat positif (10^t ≡ 1 mod p) maupun syarat minimalitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung t menggunakan algoritma penurunan faktor prima.</li>
    <li>Hitung k = (p−1)/t.</li>
    <li>Verifikasi kembali bahwa 10^t ≡ 1 (mod p).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel final: p=3(1,k=2), 7(6,1), 11(2,5), 13(6,2), 17(16,1), 19(18,1), 23(22,1), 29(28,1), 31(15,2), 37(3,12), 41(5,8), 43(21,2), 47(46,1). Latihan: pastikan 10^5 ≡ 1 (mod 41) secara manual.</p>

  <h4>Batas Cakupan</h4>
  <p>Data terverifikasi penuh untuk rentang prima ≤ 47.</p>

  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 4, 5, dan 11. Sumber: Rosen (2011), Bab 8 &amp; Bab 12 (Subbab 12.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi 10^{15} ≡ 1 (mod 31) sehingga keliru mencatat t(31) = 30.</p>

  </details>

  <details>
  <summary><h3>D. Tahap 4: audit Teorema Midy pada entri periode genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji sifat jumlah komplemen 9 pada entri periode genap dan pasangan blok −H pada periode ganjil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Midy pada 1/7 (6), 1/13 (6), 1/17 (16), 1/19 (18), 1/23 (22), 1/29 (28)</li>
    <li>Uji komplemen antar-blok pada 1/37 (3) dan 1/41 (5)</li>
    <li>Konfirmasi nol galat salin digit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Midy menjadi segel keamanan matematis yang menjamin seluruh blok digit dalam tabel periode bebas dari galat ketik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pisahkan entri bert-genap dan bert-ganjil.</li>
    <li>Untuk t genap, cek penjumlahan dua paruh = 99...9.</li>
    <li>Untuk t ganjil, cek blok(1/p) + blok((p−1)/p) = 99...9.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji 1/23 (t=22, k=11): 04347826086 + 95652173913 = 99999999999! Uji 1/29 (t=28, k=14): 03448275862068 + 96551724137931 = 99999999999999! Latihan: cek dua paruh blok 1/19.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi akhir keakuratan blok digit panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 4E dan 17C. Sumber: Burton (2011), Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membelah blok 22 digit menjadi 10+12 digit sehingga jumlahnya bukan semua 9.</p>

  </details>

  <details>
  <summary><h3>E. Tahap 5: penutup Rumpun 03 dan transisi ke Rumpun 04</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup Buku 14 sekaligus menandai tuntasnya seluruh Rumpun 03 (Buku 10–14) dan membuka jalan ke Buku 15 (Residu Kuadratik).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan alur Rumpun 03: fungsi aritmetik → Fermat/Euler/Wilson → ordo &amp; akar primitif → desimal periodik</li>
    <li>Mengapa pertanyaan 'kapan 10^{(p-1)/2} ≡ −1 (mod p)?' menuntut Rumpun 04</li>
    <li>Arsip akhir Buku 14 siap produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengamatan bahwa 10^{(p-1)/2} ≡ ±1 (mod p) mengendalikan peluang periode penuh pada desimal mengantar langsung ke teori Residu Kuadratik dan Kriteria Euler di Rumpun 04.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan tabel prima p ≤ 47 terarsip rapi.</li>
    <li>Tinjau keterkaitan Rumpun 03 (Buku 10–14).</li>
    <li>Lanjutkan estafet ke Buku 15 (<em>Residu Kuadratik dan Kriteria Euler</em>).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rumpun 03 tuntas! Bekal kunci ke Buku 15: dari hasil Bab 18B, 10 adalah residu kuadratik mod p untuk p ∈ {3, 13, 31, 37, 41, 43} dan non-residu untuk p ∈ {7, 11, 17, 19, 23, 29, 47} — pola ini akan dijelaskan tuntas oleh Hukum Resiprokusi Kuadratik! Latihan: periksa apakah 10 residu kuadratik mod 53.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Buku 14 dan seluruh Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi lintas rumpun menuju Buku 15 (Rumpun 04). Sumber: Niven, Zuckerman, &amp; Montgomery (1991), Bab 2 (Subbab 2.8) &amp; Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan keterhubungan antara syarat periode penuh (10 non-residu) dan Hukum Resiprokusi Kuadratik.</p>

  </details>

</details>


<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Edisi ke-7). New York: McGraw-Hill. (Bab 8: <em>Primitive Roots and Indices</em>).</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-5). New York: Wiley. (Bab 2, Subbab 2.8 &amp; Bab 4).</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Edisi ke-6). Boston: Addison-Wesley. (Bab 8: <em>Primitive Roots</em>; Bab 12, Subbab 12.1: <em>Decimal Fractions</em>).</li>
</ol>
