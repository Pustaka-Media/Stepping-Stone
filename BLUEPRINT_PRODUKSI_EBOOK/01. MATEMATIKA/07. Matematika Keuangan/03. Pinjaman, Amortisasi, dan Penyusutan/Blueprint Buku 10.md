<h1>Pinjaman dan Skedul Angsuran</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> pinjaman — pokok, bunga, dan skedul angsuran: angsuran tetap, bagian bunga-pokok tiap pembayaran, saldo tertunggak dengan metode prospektif serta retrospektif, uang muka, masa tenggang, pembayaran ekstra, provisi, pelunasan akhir drop/balloon, refinancing, serta kajian kasus pinjaman usaha; anuitas level murni menjadi milik Buku 06 dan valuasi obligasi berada di rumpun 04.</p>

<p><strong>Pustaka Rujukan Utama:</strong> <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017), <em>Mathematics of Investment and Credit</em> (7th ed.)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019), <em>Mathematical Interest Theory</em> (3rd ed.)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022), <em>Principles of Managerial Finance</em> (16th ed.)</a>.</p>

<details>
<summary><h2>Bab 1: Gagasan Pinjaman dan Amortisasi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka mengenalkan anatomi pinjaman—pokok awal L, tingkat bunga efektif i, tenor n, serta pemisahan porsi bunga dan pokok dalam tiap pembayaran. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Komponen utama pinjaman: pokok, bunga, tenor, angsuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi keempat parameter dasar setiap kontrak pinjaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L: pokok pinjaman awal di t = 0.</li>
    <li>i: bunga efektif per periode pembayaran.</li>
    <li>n: banyak periode angsuran; R: besar angsuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Amortisasi adalah proses pelunasan pokok dan bunga pinjaman secara bertahap lewat rangkaian pembayaran periodik (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat L, i, n, dan frekuensi pembayaran di baris pertama lembar kerja.</p>
  <ul>
    <li>Pastikan i sudah disesuaikan dengan frekuensi angsuran.</li>
    <li>Bedakan pokok diterima L dari total uang yang dikembalikan n·R.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L = 100.000, i = 8%/thn, n = 5 thn menghasilkan angsuran tetap R = 25.045,65/thn (total bayar = 125.228,23).</p>
  <ul>
    <li>Hitung total beban bunga (total bayar - L = 25.228,23).</li>
    <li>Identifikasi satuan periode bila angsuran bulanan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dasar anatomi pinjaman; teori anuitas level murni berada di Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Fondasi seluruh skedul angsuran Bab 2–18.</p>

  </details>

  <details>
  <summary><h3>B. Beda bunga efektif, nominal (APR), dan bunga flat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perhitungan bunga atas sisa saldo (efektif/anuitas) dari bunga flat atas pokok awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga efektif dihitung dari sisa saldo berjalan B_{t-1}.</li>
    <li>Bunga flat dihitung tetap dari pokok awal L sehingga tarif efektif sebenarnya jauh lebih tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tarif bunga flat r_flat selama n bulan mendekati hampir dua kali tarif efektif tahunan yang setara (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konversi penawaran bunga flat ke bunga efektif sebelum membandingkan dua bank.</p>
  <ul>
    <li>Hitung total pembayaran opsi flat.</li>
    <li>Hitung tingkat bunga efektif dari persamaan nilai.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman 12.000 selama 12 bln dengan bunga flat 1%/bln menagih bunga 120/bln (cicilan 1.120/bln). Bunga efektif riilnya ≈ 1,80%/bln (~23,9%/thn!).</p>
  <ul>
    <li>Hitung total bunga opsi flat (1.440).</li>
    <li>Jelaskan mengapa pokok terus berkurang namun bunga flat tidak ikut turun.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengenalkan kontras dasar flat vs efektif.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari salah banding penawaran kredit.</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan pernah membandingkan langsung angka 1% flat dengan 1% efektif; keduanya adalah ukuran yang sama sekali berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip nilai sekarang: L = PV seluruh angsuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan pinjaman langsung dengan persamaan nilai Buku 09 di tanggal fokus t = 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi kiri: pokok L diterima hari ini.</li>
    <li>Sisi kanan: jumlah PV seluruh angsuran masa depan.</li>
    <li>Jika saldo akhir t = n tepat nol, persamaan nilai terpenuhi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kontrak pinjaman standar tanpa biaya lain, berlaku L = Σ_{t=1}^n R_t (1 + i)^{-t} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persamaan nilai ini sebagai jangkar saat memodifikasi jadwal angsuran.</p>
  <ul>
    <li>Tulis L di sisi kiri.</li>
    <li>Pastikan seluruh angsuran didiskontokan ke t = 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh L = 100.000, i = 8%, n = 5: 25.045,65 × a_{5,8%} = 25.045,65 × 3.992710 = 100.000,00.</p>
  <ul>
    <li>Uji perubahan i ke 10% (R naik ke 26.379,75).</li>
    <li>Hubungkan rumus ini kembali ke Buku 06.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Prinsip dasar pinjaman berlevel.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi rumus angsuran tetap Bab 2.</p>

  </details>

  <details>
  <summary><h3>D. Jenis pola pelunasan: amortisasi, pokok tetap, sinking fund</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal tiga pola utama pelunasan pinjaman dalam praktik perbankan dan korporasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Amortisasi angsuran tetap: R konstan, porsi bunga turun, pokok naik.</li>
    <li>Pelunasan pokok tetap: pokok L/n konstan, total angsuran turun.</li>
    <li>Sinking fund: hanya bayar bunga periodik, pokok dikumpulkan di dana terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga skema memiliki total PV tepat sama dengan L pada tingkat bunga i yang sama (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih skema sesuai profil kemampuan kas debitur.</p>
  <ul>
    <li>Jika butuh cicilan seragam → amortisasi.</li>
    <li>Jika sanggup bayar besar di awal → pokok tetap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 8%, n = 5: amortisasi menagih total bunga 25.228,23, sedangkan pokok tetap (20.000/thn) hanya menagih total bunga 24.000,00!</p>
  <ul>
    <li>Hitung bunga tahun ke-1 untuk kedua skema (sama-sama 8.000,00!).</li>
    <li>Jelaskan mengapa total bunga pokok tetap lebih murah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan ringkas tiga pola; sinking fund dibahas dalam bab khusus seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah pada skedul amortisasi penuh di Bab 3.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan terhadap anuitas dan valuasi obligasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan posisi Buku 10 di antara Buku 06–09 (anuitas &amp; persamaan nilai) dan Buku 14 (obligasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus anuitas dasar milik Buku 06.</li>
    <li>Skedul pinjaman, saldo prospektif/retrospektif, dan balloon milik Buku 10.</li>
    <li>Harga dan amortisasi premi/diskonto obligasi milik rumpun 04.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan menjaga fokus Buku 10 sepenuhnya pada pelunasan kredit dan audit saldo utang (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rujukan silang saat berjumpa rumus faktor a_n.</p>
  <ul>
    <li>Fokus pada jadwal pokok-bunga.</li>
    <li>Rujuk Buku 14 bila ada kupon dan nilai nominal terpisah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman rumah (KPR) dan kredit kendaraan adalah ranah inti Buku 10.</p>
  <ul>
    <li>Bedakan pinjaman amortisasi dari obligasi kupon tetap.</li>
    <li>Lanjut ke Bab 2 (Angsuran Tetap).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 1.</p>

  <h4>Keterkaitan</h4>
  <p>Keterkaitan rumpun 02 ke rumpun 03.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Angsuran Tetap (Level Payment Amortization)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan rumus angsuran tetap R = L / a_n, konversi frekuensi bulanan, penentuan tenor n, dan dampak perubahan suku bunga terhadap cicilan. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Rumus angsuran tetap R = L / a_{n,i}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus pembayaran periodik tetap dari L = R · a_{n,i}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>a_{n,i} = [1 - (1+i)^{-n}] / i.</li>
    <li>R = L · i / [1 - (1+i)^{-n}].</li>
    <li>Sama dengan fungsi PMT pada kalkulator finansial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angsuran tetap R memenuhi R = L / a_{n,i} sehingga setiap periode melunasi bunga berjalan sekaligus mencicil sebagian pokok (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor a_{n,i} dengan 6 angka desimal sebelum membagi L.</p>
  <ul>
    <li>Hitung v^n = (1+i)^{-n}.</li>
    <li>Bagi (1 - v^n) dengan i untuk a_n, lalu hitung L / a_n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>L = 100.000, i = 8%, n = 5 → a_{5,8%} = 3,992710 → R = 100.000 / 3,992710 = 25.045,65.</p>
  <ul>
    <li>Hitung R untuk L = 50.000, i = 10%, n = 4 (15.773,54).</li>
    <li>Cek batas saat i mendekati 0 (R → L/n).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pinjaman akhir periode (ordinary).</p>

  <h4>Keterkaitan</h4>
  <p>Input utama untuk skedul angsuran Bab 3.</p>

  </details>

  <details>
  <summary><h3>B. Konversi angsuran bulanan dari bunga tahunan nominal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan L, i_m, dan total bulan N untuk kredit bulanan seperti KPR dan kredit kendaraan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>i_m = j^{(12)} / 12.</li>
    <li>N = 12 × jumlah tahun.</li>
    <li>Rumus sama: R_bln = L / a_{N, i_m}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh perhitungan cicilan bulanan wajib memakai suku bunga efektif per bulan dan total banyaknya bulan (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi bunga tahunan nominal dengan 12 dan kalikan tenor tahun dengan 12.</p>
  <ul>
    <li>Jangan mencampur tahun dengan bunga bulanan.</li>
    <li>Gunakan minimal 6 desimal untuk i_m bila hasilnya pecahan berulang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L = 120.000, bunga 12%/thn nominal bulanan (i_m = 1%/bln), tenor 12 bln → R = 10.661,85/bln (total bayar = 127.942,26).</p>
  <ul>
    <li>Hitung total bunga 12 bulan (7.942,26).</li>
    <li>Bandingkan bunga bulan pertama (1.200) vs total rata-rata.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konversi bulanan baku.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada hampir seluruh kredit konsumen.</p>

  </details>

  <details>
  <summary><h3>C. Mencari plafon pinjaman maksimum dari kemampuan cicilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalik rumus menjadi L_max = R_mampu · a_{n,i} untuk menentukan batas utang sehat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur cicilan maksimum yang aman dari pendapatan.</li>
    <li>Hitung L_max = R_mampu × a_{n,i}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membalik persamaan angsuran langsung memberi tahu besar pokok maksimum yang dapat didukung oleh anggaran bulanan R_mampu (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor a_{n,i} terlebih dahulu lalu kalikan dengan cicilan maksimum.</p>
  <ul>
    <li>R_mampu = 5.000/bln, i_m = 1%, N = 12.</li>
    <li>a_{12,1%} = 11.255077.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>L_max = 5.000 × 11.2551 = 56.275,39.</p>
  <ul>
    <li>Hitung L_max jika tenor diperpanjang ke 24 bln (106.216,94).</li>
    <li>Jelaskan risiko total bunga membengkak saat tenor diperpanjang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis kelayakan plafon dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi perencanaan keuangan pribadi.</p>

  </details>

  <details>
  <summary><h3>D. Mencari lama tenor n dari angsuran tetap R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan n memakai logaritma ketika L, i, dan R diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib: R &gt; i · L (cicilan harus melebihi bunga periode pertama!).</li>
    <li>n = -ln(1 - i·L/R) / ln(1+i).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila R ≤ i·L, pembayaran tidak pernah menutup bunga berjalan sehingga pinjaman tidak akan pernah lunas (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dulu apakah R &gt; i·L sebelum menghitung logaritma.</p>
  <ul>
    <li>Hitung bunga pertama I_1 = i·L.</li>
    <li>Jika R &gt; I_1, hitung n lalu bulatkan ke atas untuk pelunasan akhir lebih kecil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>L = 100.000, i = 8% (bunga awal 8.000), R = 30.000/thn → n = -ln(1 - 8/30)/ln(1,08) = 4,03 tahun (4 cicilan penuh + 1 drop payment kecil).</p>
  <ul>
    <li>Cek apa yang terjadi jika R = 8.000 (hanya bayar bunga selamanya).</li>
    <li>Jelaskan arti nilai n pecahan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terkait langsung dengan pembayaran akhir drop payment Bab 10–12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari jebakan utang tak lunas.</p>

  </details>

  <details>
  <summary><h3>E. Dampak kenaikan suku bunga 1% pada cicilan jangka panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan lonjakan cicilan pada tenor pendek (5 thn) vs tenor panjang (20 thn).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tenor pendek: cicilan naik moderat.</li>
    <li>Tenor panjang: cicilan melonjak tajam akibat akumulasi bunga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas angsuran terhadap kenaikan bunga makin curam pada tenor kredit panjang seperti KPR (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R pada i dasar dan i + 1% untuk dua tenor berbeda.</p>
  <ul>
    <li>L = 100.000, tenor 5 thn: 8%→9%.</li>
    <li>L = 100.000, tenor 20 thn: 8%→9%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tenor 5 thn: R naik dari 25.045,65 ke 25.709,25 (+2,65%). Tenor 20 thn: naik dari 10.185,22 ke 10.954,65 (+7,80%!).</p>
  <ul>
    <li>Hitung kenaikan total bunga 20 tahun akibat +1% suku bunga.</li>
    <li>Tarik implikasi bagi kredit bunga mengambang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung skedul angsuran Bab 3.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Skedul Angsuran (Amortization Schedule)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun tabel amortisasi penuh lima kolom dari t = 0 sampai t = n dan memverifikasi empat identitas penjumlahan wajib. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Anatomi lima kolom tabel amortisasi baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan struktur standar: Periode, Angsuran R, Bunga I_t, Pokok P_t, dan Saldo Akhir B_t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>I_t = i × B_{t-1}.</li>
    <li>P_t = R − I_t.</li>
    <li>B_t = B_{t-1} − P_t.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris skedul amortisasi menyeimbangkan identitas R = I_t + P_t dan B_t = B_{t-1} − P_t (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan baris t = 0 berisi saldo awal B_0 = L sebelum mengisi t = 1..n.</p>
  <ul>
    <li>Hitung bunga selalu dari saldo akhir baris sebelumnya.</li>
    <li>Kurangkan bunga dari R untuk memperoleh porsi pokok P_t.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris 1 (L=100.000, i=8%, R=25.045,65): I_1 = 8.000,00; P_1 = 17.045,65; B_1 = 82.954,35.</p>
  <ul>
    <li>Hitung baris 2 (I_2 = 6.636,35, P_2 = 18.409,30, B_2 = 64.545,06).</li>
    <li>Cek apakah R = I_2 + P_2 tepat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format standar manual maupun spreadsheet.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai di seluruh bab sisa Buku 10.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan tabel 5 tahun lengkap (t = 0..5)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun seluruh lima baris contoh L = 100.000, i = 8%, n = 5 hingga saldo tepat 0,00.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>t=1: I=8.000,00, P=17.045,65, B=82.954,35</li>
    <li>t=2: I=6.636,35, P=18.409,30, B=64.545,06</li>
    <li>t=3: I=5.163,60, P=19.882,04, B=44.663,02</li>
    <li>t=4: I=3.573,04, P=21.472,60, B=23.190,41</li>
    <li>t=5: I=1.855,23, P=23.190,41, B=0,00</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah seluruh porsi pokok Σ P_t wajib tepat sama dengan pokok pinjaman awal L = 100.000,00 (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Salin tiap saldo akhir menjadi basis perhitungan bunga baris berikutnya.</p>
  <ul>
    <li>Cek tren kolom Bunga (selalu turun).</li>
    <li>Cek tren kolom Pokok (selalu naik).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh lima baris membawa saldo dari 100.000,00 turun mulus menjadi 0,00 di akhir tahun ke-5.</p>
  <ul>
    <li>Hitung rasio P_2 / P_1 (harus tepat = 1,08!).</li>
    <li>Hitung total kolom Bunga (25.228,23).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Contoh acuan utama seluruh Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Dirujuk kembali pada Bab 4 dan Bab 5.</p>

  </details>

  <details>
  <summary><h3>C. Empat identitas audit jumlah kolom tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai cek penjumlahan cepat untuk mengaudit seluruh tabel amortisasi dalam 15 detik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Σ P_t = L.</li>
    <li>Σ R_t = Σ I_t + Σ P_t.</li>
    <li>Σ I_t = n·R − L.</li>
    <li>B_n = 0,00.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat identitas kekekalan menjamin tidak ada satu pun sel bunga atau pokok yang keliru (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kolom Pokok dan kolom Bunga di baris Total paling bawah.</p>
  <ul>
    <li>Bandingkan Σ P_t terhadap L.</li>
    <li>Bandingkan Σ I_t terhadap n·R - L.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 3B: Σ P_t = 100.000,00 = L; Σ I_t = 25.228,23 = 5×25.045,65 - 100.000,00; B_5 = 0,00.</p>
  <ul>
    <li>Temukan salah sel bila Σ P_t hanya 98.500 (kurang 1.500).</li>
    <li>Catat toleransi pembulatan baris terakhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Audit wajib skedul angsuran.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan ulang pada Bab 16.</p>

  </details>

  <details>
  <summary><h3>D. Penyesuaian selisih pembulatan pada baris terakhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani sisa ±0,02 akibat pembulatan dua desimal angsuran tetap R.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jangan mengubah saldo akhir dari 0,00.</li>
    <li>Sesuaikan pembayaran terakhir R_n sebesar sisa B_{n-1} + I_n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam praktik perbankan, angsuran terakhir selalu disesuaikan beberapa sen agar saldo penutup tepat nol (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biarkan baris 1..n-1 apa adanya, lalu tetapkan R_n = B_{n-1} + I_n pada baris n.</p>
  <ul>
    <li>Hitung I_n = i × B_{n-1}.</li>
    <li>Set P_n = B_{n-1} dan R_n = P_n + I_n.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 3B bila R dibulatkan jadi 25.045,65 (bukan 25.045,6455), pembayaran terakhir disesuaikan turun 0,03 menjadi 25.045,62 agar B_5 = 0,00.</p>
  <ul>
    <li>Hitung berapa selisih total bila R dibulatkan ke rupiah penuh.</li>
    <li>Jelaskan mengapa bank melakukan penyesuaian di akhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Praktik operasional tabel amortisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi laporan.</p>

  </details>

  <details>
  <summary><h3>E. Skedul angsuran pokok tetap (equal principal) sebagai pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tabel amortisasi angsuran tetap terhadap tabel pokok tetap (L/n = 20.000/thn).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok P_t konstan = 20.000 tiap tahun.</li>
    <li>Bunga I_t turun linear: 8.000, 6.400, 4.800, 3.200, 1.600.</li>
    <li>Total bunga hanya 24.000 (hemat 1.228,23!).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema pokok tetap melunasi utang lebih cepat di awal sehingga menghemat total bunga dibanding angsuran tetap (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung baris 1–5 skema pokok tetap lalu bandingkan total bunganya.</p>
  <ul>
    <li>t=1 bayar 28.000; t=5 bayar 21.600.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Total pembayaran pokok tetap = 124.000,00 vs amortisasi tetap = 125.228,23 (selisih hemat Rp1.228,23).</p>
  <ul>
    <li>Sebutkan kelemahan skema pokok tetap bagi debitur muda (cicilan awal lebih berat).</li>
    <li>Lanjut ke Bab 4 (Saldo Pinjaman).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas pilihan struktur kredit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Saldo Pinjaman Setelah Pembayaran (Prospektif vs Retrospektif)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dua rumus cepat untuk mengetahui sisa saldo utang B_k tepat setelah pembayaran ke-k tanpa perlu menyusun seluruh tabel dari baris pertama. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Metode prospektif: PV seluruh sisa cicilan masa depan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung saldo B_k dengan mendiskontokan n − k angsuran yang belum dibayar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>B_k^pros = R · a_{n-k, i}.</li>
    <li>Berfokus melihat ke depan (masa sisa tenor).</li>
    <li>Paling cepat digunakan saat sisa tenor pendek atau saat pembayaran akhir tidak berubah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode prospektif menetapkan saldo tertunggak tepat setelah pembayaran ke-k sebagai nilai sekarang dari seluruh pembayaran tersisa (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sisa periode (n - k) lalu kalikan R × a_{n-k, i}.</p>
  <ul>
    <li>Contoh Bab 3B setelah k = 3: sisa n - k = 2.</li>
    <li>B_3 = R × a_{2, 8%}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan R = 25.045,65 dan a_{2,8%} = 1.783265, diperoleh B_3 = 44.663,02 (cocok tepat dengan tabel Bab 3B: 44.663,02!).</p>
  <ul>
    <li>Hitung B_4 dengan metode prospektif (23.190,41).</li>
    <li>Cek kecocokan terhadap B_4 tabel.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat sesaat setelah pembayaran ke-k.</p>

  <h4>Keterkaitan</h4>
  <p>Diuji silang dengan metode retrospektif pada Subbab 4B.</p>

  </details>

  <details>
  <summary><h3>B. Metode retrospektif: akumulasi pokok dikurangi FV cicilan lalu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung saldo B_k dengan memandang ke belakang: utang awal tumbuh hingga t=k dikurangi akumulasi k pembayaran yang sudah masuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>B_k^retro = L(1+i)^k − R · s_{k, i}.</li>
    <li>Paling tepat saat pembayaran masa depan belum diketahui atau berubah-ubah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kontrak bunga tetap, metode retrospektif selalu memberikan angka identik dengan metode prospektif: B_k^retro = B_k^pros (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan k untuk menghitung s_{k,i} = ((1+i)^k - 1)/i.</p>
  <ul>
    <li>Hitung L×1,08^3.</li>
    <li>Kurangkan R×s_{3,8%}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada k = 3: 100.000×1,259712 - 25.045,65×3,2464 = 125.971,20 - 81.308,18 = 44.663,02 (identik sempurna!).</p>
  <ul>
    <li>Hitung B_2 secara retrospektif dan cek terhadap tabel Bab 3B.</li>
    <li>Sebutkan kapan retrospektif lebih unggul.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku bahkan ketika jadwal masa depan akan diubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi refinancing Bab 10.</p>

  </details>

  <details>
  <summary><h3>C. Kapan memilih prospektif dibanding retrospektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan metode terpendek menurut posisi k atau ada-tidaknya modifikasi jadwal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika pembayaran masa depan level penuh → prospektif lebih singkat.</li>
    <li>Jika ada pembayaran ekstra masa lalu → retrospektif lebih fleksibel.</li>
    <li>Jika k dekat 0 → retrospektif cepat; jika k dekat n → prospektif cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua rumus sahih secara matematis; pilihan ditentukan oleh kelengkapan data masa lalu vs masa depan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu berdasarkan apakah n - k atau k yang lebih kecil/sederhana.</p>
  <ul>
    <li>Jika pembayaran akhir berupa drop payment → selalu pakai retrospektif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pinjaman 30 tahun pada pembayaran ke-350 (sisa 10 bln), prospektif hanya memakai n - k = 10.</p>
  <ul>
    <li>Tentukan metode terbaik pada pinjaman 20 tahun tepat setelah cicilan ke-1 (retrospektif).</li>
    <li>Tentukan metode terbaik bila ada pembayaran ekstra di bulan ke-5 (retrospektif).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pedoman efisiensi hitung.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada kasus refinancing.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung saldo di antara dua tanggal pembayaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah pelunasan dipercepat bila debitur membayar di tengah periode (mis. k + f).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>B_{k+f} = B_k · (1 + i)^f (majemuk eksak).</li>
    <li>Atau B_k · (1 + i·f) (praktik bunga harian sederhana).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelunasan di tengah periode wajib menambahkan bunga berjalan selama pecahan waktu f sejak pembayaran terakhir (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung saldo tepat di k terlebih dahulu lalu bawa maju sejauh f.</p>
  <ul>
    <li>B_3 = 44.663,02, f = 0,5 tahun, i = 8%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Majemuk eksak: B_{3,5} = 46.415,17. Bunga sederhana harian: 46.449,54.</p>
  <ul>
    <li>Hitung selisih kedua konvensi.</li>
    <li>Catat mana yang lebih lazim di perbankan harian (bunga sederhana harian).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan konseptual pelunasan tengah bulan.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi nyata KPR/kredit kendaraan.</p>

  </details>

  <details>
  <summary><h3>E. Rekonsiliasi saldo dengan total porsi pokok tersisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa B_k tepat sama dengan penjumlahan seluruh porsi pokok masa depan P_{k+1} + ... + P_n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>B_k = Σ_{t=k+1}^n P_t.</li>
    <li>Pengecekan tiga arah: tabel = prospektif = retrospektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyatuan ketiga sudut pandang saldo membuktikan konsistensi menyeluruh dari model amortisasi (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan P_4 + P_5 dari tabel Bab 3B lalu cocokkan dengan B_3.</p>
  <ul>
    <li>P_4 = 21.472,60</li>
    <li>P_5 = 23.190,41</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>P_4 + P_5 = 44.663,02 = tepat B_3 (44.663,02)!</p>
  <ul>
    <li>Verifikasi bahwa P_1+P_2+P_3 = L - B_3.</li>
    <li>Lanjut ke Bab 5 (Bunga dan Pokok).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi penuh skedul dan rumus cepat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bagian Bunga dan Bagian Pokok</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengisolasi rumus cepat untuk menghitung berapa besar bunga I_t dan pokok P_t pada periode ke-t tertentu tanpa membuat seluruh tabel amortisasi. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Rumus cepat porsi pokok P_t = R · v^{n-t+1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa porsi pokok membentuk barisan geometri naik dengan rasio (1 + i).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P_1 = R · v^n.</li>
    <li>P_t = P_1 · (1 + i)^{t-1} = R · v^{n - t + 1}.</li>
    <li>Makin dekat ke akhir tenor, makin besar porsi pokok.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Porsi pokok dalam angsuran level tumbuh secara eksponensial pada laju i per periode: P_t = (1 + i) P_{t-1} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung P_1 atau P_t langsung dengan eksponen (n - t + 1).</p>
  <ul>
    <li>Contoh Bab 3B, t = 4: n - t + 1 = 5 - 4 + 1 = 2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>P_4 = 25.045,65 / 1,08^2 = 21.472,60 (cocok persis dengan tabel Bab 3B!).</p>
  <ul>
    <li>Hitung P_5 memakai P_4 × 1,08 (23.190,41).</li>
    <li>Cek P_5 = R / 1,08.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus langsung tanpa tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dimanfaatkan di Subbab 5B.</p>

  </details>

  <details>
  <summary><h3>B. Rumus cepat porsi bunga I_t = R · (1 - v^{n-t+1})</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan porsi bunga langsung dari selisih I_t = R − P_t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>I_t = i · B_{t-1} = R · (1 - v^{n-t+1}).</li>
    <li>Porsi bunga selalu turun tajam di akhir tenor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena R = I_t + P_t tetap dan P_t = R·v^{n-t+1}, maka I_t = R(1 - v^{n-t+1}) (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil P_t lalu kurangkan dari R.</p>
  <ul>
    <li>Cek t = 1: I_1 = R(1 - v^n) = i·L = 8.000,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 3B t = 4: I_4 = 25.045,65 - 21.472,60 = 3.573,04.</p>
  <ul>
    <li>Hitung rasio I_4 / R (porsi bunga tahun ke-4).</li>
    <li>Bandingkan terhadap I_1 / R.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus langsung porsi bunga.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna untuk pelaporan pajak bunga tahunan.</p>

  </details>

  <details>
  <summary><h3>C. Total bunga yang dibayar antara periode a hingga b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kumulatif bunga selama satu tahun pajak atau satu blok tenor tanpa menjumlahkan 12 baris satu per satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total bunga = (b - a + 1)·R − (B_{a-1} − B_b).</li>
    <li>Pokok terbayar = B_{a-1} − B_b.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih saldo awal dan akhir blok tepat sama dengan pokok yang lunas sehingga sisanya pasti seluruh bunga yang dibayarkan (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dua saldo saja: B_{a-1} dan B_b.</p>
  <ul>
    <li>Untuk tahun 2–4 (a=2, b=4): selisih B_1 - B_4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pokok lunas tahun 2–4 = 59.763,94. Total cicilan = 3×25.045,65 = 75.136,94. Total bunga = 15.372,99.</p>
  <ul>
    <li>Cek dengan menjumlahkan I_2 + I_3 + I_4 dari tabel Bab 3B.</li>
    <li>Konfirmasi hasilnya identik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teknik cepat untuk analisis laporan tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat praktis pada kredit bulanan.</p>

  </details>

  <details>
  <summary><h3>D. Titik balik saat porsi pokok melampaui porsi bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan periode ke-t pertama di mana P_t &gt; I_t (yaitu P_t &gt; R/2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat P_t &gt; I_t ⇔ v^{n-t+1} &gt; 0,5.</li>
    <li>Pada bunga tinggi dan tenor panjang, titik balik baru tercapai sangat lambat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena P_t naik monoton dan I_t turun monoton, terdapat tepat satu periode peralihan di mana porsi pokok mengambil alih mayoritas cicilan (Vaaler dkk., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan P_t terhadap 0,5·R.</p>
  <ul>
    <li>Setengah angsuran contoh 3B = 12.522,82.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 3B, P_1 = 17.045,65 sudah melampaui separuh angsuran sejak tahun ke-1 karena tenornya pendek (5 thn)!</p>
  <ul>
    <li>Cari titik balik untuk KPR 20 thn (240 bln) pada i = 1%/bln (sekitar bulan ke-171!).</li>
    <li>Jelaskan dampak psikologis bagi debitur.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis struktur beban cicilan.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk keputusan refinancing.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan porsi bunga kredit pendek vs panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana memperpanjang tenor menaikkan total bunga drastis meski cicilan bulanan turun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L = 100.000, i = 8%.</li>
    <li>Tenor 5 thn: total bunga 25.228,23.</li>
    <li>Tenor 20 thn: total bunga 103.704,42.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total bunga pada pinjaman 20 tahun dapat melampaui pokok pinjamannya sendiri pada tingkat bunga 8% (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n·R - L untuk dua pilihan tenor sebelum menandatangani kredit.</p>
  <ul>
    <li>Bandingkan penghematan cicilan per tahun vs tambahan total bunga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memperpanjang tenor dari 5 ke 20 tahun menurunkan cicilan tahunan lebih dari separuh, tetapi melipatempatkan total bunga dari 25.228,23 menjadi lebih dari 103.700!</p>
  <ul>
    <li>Hitung rasio total bunga / pokok untuk tenor 20 tahun (&gt; 103%).</li>
    <li>Lanjut ke Bab 6 (Uang Muka).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun literasi biaya utang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pinjaman dengan Uang Muka</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pengaruh uang muka (down payment) terhadap pokok pinjaman efektif, rasio loan-to-value (LTV), dan penghematan total bunga. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Menghitung pokok efektif setelah dikurangi uang muka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>L = Harga aset − Uang muka (DP).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L = Harga aset − Uang muka (DP).</li>
    <li>Uang muka dibayar di t = 0 sehingga tidak pernah menghasilkan bunga pinjaman.</li>
    <li>Fokus 6A: menghitung pokok efektif setelah dikurangi uang muka dalam kerangka pinjaman dengan uang muka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 6.A (Menghitung pokok efektif setelah dikurangi uang muka): L = Harga aset − Uang muka (DP). Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa parameter pada menghitung pokok efektif setelah dikurangi uang muka, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 6A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menghitung pokok efektif setelah dikurangi uang muka konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Harga 200.000 dengan DP 20% (40.000) memberi pokok pinjaman L = 160.000.</p>
  <ul>
    <li>Uji 6A-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 6A-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 6A khusus pinjaman dengan uang muka; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 6A (Menghitung pokok efektif setelah dikurangi uang muka) menjembatani pinjaman dengan uang muka ke bagian studi kasus. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Rasio Loan-to-Value (LTV) dan dampaknya pada risiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>LTV = L / Harga aset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>LTV = L / Harga aset.</li>
    <li>Makin rendah LTV (makin besar DP), makin kecil risiko kredit bagi bank.</li>
    <li>Fokus 6B: rasio loan-to-value (ltv) dan dampaknya pada risiko dalam kerangka pinjaman dengan uang muka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 6.B (Rasio Loan-to-Value (LTV) dan dampaknya pada risiko): LTV = L / Harga aset. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan parameter pada rasio loan-to-value (ltv) dan dampaknya pada risiko, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 6B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil rasio loan-to-value (ltv) dan dampaknya pada risiko konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 6A, LTV = 160.000/200.000 = 80%.</p>
  <ul>
    <li>Uji 6B-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 6B-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 6B khusus pinjaman dengan uang muka; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 6B (Rasio Loan-to-Value (LTV) dan dampaknya pada risiko) menjembatani pinjaman dengan uang muka ke tahap sintesis. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Penghematan total bunga akibat menaikkan DP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kenaikan DP ΔDP menghemat bunga sebesar ΔDP × (n/a_n - 1).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan DP ΔDP menghemat bunga sebesar ΔDP × (n/a_n - 1).</li>
    <li>Setiap 1 rupiah tambahan DP langsung memangkas angsuran dan bunga majemuk.</li>
    <li>Fokus 6C: penghematan total bunga akibat menaikkan dp dalam kerangka pinjaman dengan uang muka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 6.C (Penghematan total bunga akibat menaikkan DP): Kenaikan DP ΔDP menghemat bunga sebesar ΔDP × (n/a_n - 1). Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi parameter pada penghematan total bunga akibat menaikkan dp, lalu selesaikan komponen skedul sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 6C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil penghematan total bunga akibat menaikkan dp konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada i = 8%, n = 5, menaikkan DP sebesar 20.000 menurunkan cicilan tahunan sebesar 5.009,13 dan menghemat total bunga 5.045,65.</p>
  <ul>
    <li>Uji 6C-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 6C-b: amati apakah skedul melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 6C khusus pinjaman dengan uang muka; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 6C (Penghematan total bunga akibat menaikkan DP) menjembatani pinjaman dengan uang muka ke penutup buku. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan opsi DP tinggi vs simpanan darurat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menimbang penghematan bunga pinjaman terhadap imbal hasil dana cadangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menimbang penghematan bunga pinjaman terhadap imbal hasil dana cadangan.</li>
    <li>Uang muka berlebih mengunci likuiditas di dalam aset.</li>
    <li>Fokus 6D: perbandingan opsi dp tinggi vs simpanan darurat dalam kerangka pinjaman dengan uang muka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 6.D (Perbandingan opsi DP tinggi vs simpanan darurat): Menimbang penghematan bunga pinjaman terhadap imbal hasil dana cadangan. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun parameter pada perbandingan opsi dp tinggi vs simpanan darurat, lalu selesaikan komponen pelunasan sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 6D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil perbandingan opsi dp tinggi vs simpanan darurat konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan bunga pinjaman 10% vs imbal hasil deposito bersih 4% (net keuntungan 6%/thn atas dana DP ekstra).</p>
  <ul>
    <li>Uji 6D-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 6D-b: amati apakah pelunasan melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 6D khusus pinjaman dengan uang muka; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 6D (Perbandingan opsi DP tinggi vs simpanan darurat) menjembatani pinjaman dengan uang muka ke bab lanjutan. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi total biaya kepemilikan (DP + n·R)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Total kas keluar = DP + Σ R_t.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total kas keluar = DP + Σ R_t.</li>
    <li>Menghindari bias menganggap opsi DP besar 'lebih murah' karena hanya melihat cicilan bulanan.</li>
    <li>Fokus 6E: verifikasi total biaya kepemilikan (dp + n·r) dalam kerangka pinjaman dengan uang muka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 6.E (Verifikasi total biaya kepemilikan (DP + n·R)): Total kas keluar = DP + Σ R_t. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan parameter pada verifikasi total biaya kepemilikan (dp + n·r), lalu selesaikan komponen kewajiban sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 6E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil verifikasi total biaya kepemilikan (dp + n·r) konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada harga 200.000 (DP 40.000, L 160.000, i=8%, n=5), total kas keluar = 40.000 + 200.365,16 = 240.365,16.</p>
  <ul>
    <li>Uji 6E-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 6E-b: amati apakah kewajiban melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 6E khusus pinjaman dengan uang muka; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 6E (Verifikasi total biaya kepemilikan (DP + n·R)) menjembatani pinjaman dengan uang muka ke modul berikutnya. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pinjaman dengan Masa Tenggang (Grace Period)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menangani dua jenis masa tenggang kredit: masa tenggang pokok (bayar bunga saja) dan masa tenggang penuh (bunga terkapitalisasi ke saldo pokok). Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Masa tenggang pokok (interest-only grace period)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Selama m periode awal debitur hanya membayar I = i·L; saldo tetap L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama m periode awal debitur hanya membayar I = i·L; saldo tetap L.</li>
    <li>Tidak terjadi kapitalisasi bunga sehingga beban pokok tidak membesar.</li>
    <li>Fokus 7A: masa tenggang pokok (interest-only grace period) dalam kerangka pinjaman dengan masa tenggang (grace period).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 7.A (Masa tenggang pokok (interest-only grace period)): Selama m periode awal debitur hanya membayar I = i·L; saldo tetap L. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas parameter pada masa tenggang pokok (interest-only grace period), lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 7A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil masa tenggang pokok (interest-only grace period) konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>L = 100.000, i = 8%, grace 2 thn lalu amortisasi 3 thn: bayar 8.000 (t=1,2), lalu cicilan tetap R = 38.803,35 (t=3..5).</p>
  <ul>
    <li>Uji 7A-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 7A-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 7A khusus pinjaman dengan masa tenggang (grace period); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 7A (Masa tenggang pokok (interest-only grace period)) menjembatani pinjaman dengan masa tenggang (grace period) ke penutup buku. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Masa tenggang penuh dengan kapitalisasi bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Selama m periode debitur tidak membayar sama sekali; saldo membengkak menjadi L·(1+i)^m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama m periode debitur tidak membayar sama sekali; saldo membengkak menjadi L·(1+i)^m.</li>
    <li>Bunga berbunga (interest on interest) menaikkan pokok baru drastis.</li>
    <li>Fokus 7B: masa tenggang penuh dengan kapitalisasi bunga dalam kerangka pinjaman dengan masa tenggang (grace period).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 7.B (Masa tenggang penuh dengan kapitalisasi bunga): Selama m periode debitur tidak membayar sama sekali; saldo membengkak menjadi L·(1+i)^m. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan parameter pada masa tenggang penuh dengan kapitalisasi bunga, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 7B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil masa tenggang penuh dengan kapitalisasi bunga konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 8%, m = 2: saldo baru di t = 2 adalah 116.640,00; cicilan 3 thn berikutnya naik menjadi 45.260,23/thn.</p>
  <ul>
    <li>Uji 7B-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 7B-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 7B khusus pinjaman dengan masa tenggang (grace period); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 7B (Masa tenggang penuh dengan kapitalisasi bunga) menjembatani pinjaman dengan masa tenggang (grace period) ke bab lanjutan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan total bunga kedua jenis masa tenggang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Selisih biaya antara bayar bunga jalan vs kapitalisasi penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih biaya antara bayar bunga jalan vs kapitalisasi penuh.</li>
    <li>Kapitalisasi selalu jauh lebih mahal bagi debitur.</li>
    <li>Fokus 7C: membandingkan total bunga kedua jenis masa tenggang dalam kerangka pinjaman dengan masa tenggang (grace period).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 7.C (Membandingkan total bunga kedua jenis masa tenggang): Selisih biaya antara bayar bunga jalan vs kapitalisasi penuh. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter pada membandingkan total bunga kedua jenis masa tenggang, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 7C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil membandingkan total bunga kedua jenis masa tenggang konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 7A vs 7B, kapitalisasi 2 tahun menambah total beban bunga hampir Rp2.800 lebih besar daripada grace pokok saja.</p>
  <ul>
    <li>Uji 7C-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 7C-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 7C khusus pinjaman dengan masa tenggang (grace period); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 7C (Membandingkan total bunga kedua jenis masa tenggang) menjembatani pinjaman dengan masa tenggang (grace period) ke modul berikutnya. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Menyesuaikan tabel amortisasi dengan segmen masa tenggang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tandai baris 1..m sebagai segmen tenggang sebelum baris amortisasi normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tandai baris 1..m sebagai segmen tenggang sebelum baris amortisasi normal.</li>
    <li>Saldo akhir t = m menjadi saldo awal bagi segmen amortisasi.</li>
    <li>Fokus 7D: menyesuaikan tabel amortisasi dengan segmen masa tenggang dalam kerangka pinjaman dengan masa tenggang (grace period).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 7.D (Menyesuaikan tabel amortisasi dengan segmen masa tenggang): Tandai baris 1..m sebagai segmen tenggang sebelum baris amortisasi normal. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa parameter pada menyesuaikan tabel amortisasi dengan segmen masa tenggang, lalu selesaikan komponen skedul sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 7D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menyesuaikan tabel amortisasi dengan segmen masa tenggang konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa setelah n = m + k periode penuh, saldo penutup tetap tepat 0,00.</p>
  <ul>
    <li>Uji 7D-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 7D-b: amati apakah skedul melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 7D khusus pinjaman dengan masa tenggang (grace period); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 7D (Menyesuaikan tabel amortisasi dengan segmen masa tenggang) menjembatani pinjaman dengan masa tenggang (grace period) ke bagian studi kasus. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Masa tenggang parsial (pembayaran di bawah bunga berjalan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kasus ketika pembayaran sementara lebih kecil dari i·L sehingga terjadi amortisasi negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus ketika pembayaran sementara lebih kecil dari i·L sehingga terjadi amortisasi negatif.</li>
    <li>Selisih kekurangan bunga ditambahkan langsung ke saldo pokok.</li>
    <li>Fokus 7E: masa tenggang parsial (pembayaran di bawah bunga berjalan) dalam kerangka pinjaman dengan masa tenggang (grace period).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 7.E (Masa tenggang parsial (pembayaran di bawah bunga berjalan)): Kasus ketika pembayaran sementara lebih kecil dari i·L sehingga terjadi amortisasi negatif. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan parameter pada masa tenggang parsial (pembayaran di bawah bunga berjalan), lalu selesaikan komponen pelunasan sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 7E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil masa tenggang parsial (pembayaran di bawah bunga berjalan) konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila L=100.000, i=8% (bunga 8.000), bayar 5.000 → kekurangan 3.000 menambah saldo menjadi 103.000.</p>
  <ul>
    <li>Uji 7E-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 7E-b: amati apakah pelunasan melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 7E khusus pinjaman dengan masa tenggang (grace period); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 7E (Masa tenggang parsial (pembayaran di bawah bunga berjalan)) menjembatani pinjaman dengan masa tenggang (grace period) ke tahap sintesis. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pembayaran Tambahan (Extra Principal Payment)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi penghematan bunga dan pemendekan tenor akibat setoran pokok ekstra baik sekaligus (lump-sum) maupun rutin tiap periode. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Efek setoran pokok ekstra tunggal E di t = k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Seluruh setoran ekstra langsung memotong saldo pokok B_k tanpa terkena bunga baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh setoran ekstra langsung memotong saldo pokok B_k tanpa terkena bunga baru.</li>
    <li>Saldo baru B_k' = B_k − E.</li>
    <li>Fokus 8A: efek setoran pokok ekstra tunggal e di t = k dalam kerangka pembayaran tambahan (extra principal payment).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 8.A (Efek setoran pokok ekstra tunggal E di t = k): Seluruh setoran ekstra langsung memotong saldo pokok B_k tanpa terkena bunga baru. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan parameter pada efek setoran pokok ekstra tunggal e di t = k, lalu selesaikan komponen kredit sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 8A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil efek setoran pokok ekstra tunggal e di t = k konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 3B setelah k = 2 (B_2 = 64.545,06), setor ekstra E = 20.000 → saldo baru 44.545,06.</p>
  <ul>
    <li>Uji 8A-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 8A-b: amati apakah kredit melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 8A khusus pembayaran tambahan (extra principal payment); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 8A (Efek setoran pokok ekstra tunggal E di t = k) menjembatani pembayaran tambahan (extra principal payment) ke modul berikutnya. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Opsi 1: cicilan tetap, tenor memendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempertahankan R lama mempercepat pelunasan sehingga menghemat banyak periode bunga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mempertahankan R lama mempercepat pelunasan sehingga menghemat banyak periode bunga.</li>
    <li>Hitung ulang n_baru = -ln(1 - i·B_k'/R)/ln(1+i).</li>
    <li>Fokus 8B: opsi 1: cicilan tetap, tenor memendek dalam kerangka pembayaran tambahan (extra principal payment).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 8.B (Opsi 1: cicilan tetap, tenor memendek): Mempertahankan R lama mempercepat pelunasan sehingga menghemat banyak periode bunga. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi parameter pada opsi 1: cicilan tetap, tenor memendek, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 8B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil opsi 1: cicilan tetap, tenor memendek konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari saldo 44.545,06 dengan R tetap 25.045,65, sisa waktu turun dari 3 tahun menjadi kurang dari 2,1 tahun!</p>
  <ul>
    <li>Uji 8B-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 8B-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 8B khusus pembayaran tambahan (extra principal payment); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 8B (Opsi 1: cicilan tetap, tenor memendek) menjembatani pembayaran tambahan (extra principal payment) ke bagian studi kasus. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Opsi 2: tenor tetap, cicilan mengecil (recasting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi ulang saldo baru B_k' ke sisa tenor (n - k) menurunkan beban tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membagi ulang saldo baru B_k' ke sisa tenor (n - k) menurunkan beban tahunan.</li>
    <li>R_baru = B_k' / a_{n-k, i}.</li>
    <li>Fokus 8C: opsi 2: tenor tetap, cicilan mengecil (recasting) dalam kerangka pembayaran tambahan (extra principal payment).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 8.C (Opsi 2: tenor tetap, cicilan mengecil (recasting)): Membagi ulang saldo baru B_k' ke sisa tenor (n - k) menurunkan beban tahunan. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tafsirkan parameter pada opsi 2: tenor tetap, cicilan mengecil (recasting), lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 8C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil opsi 2: tenor tetap, cicilan mengecil (recasting) konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sisa 3 tahun di i = 8%, R_baru turun dari 25.045,65 menjadi 17.284,98/thn.</p>
  <ul>
    <li>Uji 8C-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 8C-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 8C khusus pembayaran tambahan (extra principal payment); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 8C (Opsi 2: tenor tetap, cicilan mengecil (recasting)) menjembatani pembayaran tambahan (extra principal payment) ke tahap sintesis. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>D. Menambah setoran ekstra rutin ΔR setiap bulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan sedikit rupiah tetap ke tiap cicilan memotong bertahun-tahun di ujung kredit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan sedikit rupiah tetap ke tiap cicilan memotong bertahun-tahun di ujung kredit.</li>
    <li>Pengaruh terbesar terjadi pada kredit ber-tenor panjang (15–30 thn).</li>
    <li>Fokus 8D: menambah setoran ekstra rutin δr setiap bulan dalam kerangka pembayaran tambahan (extra principal payment).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 8.D (Menambah setoran ekstra rutin ΔR setiap bulan): Menambahkan sedikit rupiah tetap ke tiap cicilan memotong bertahun-tahun di ujung kredit. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas parameter pada menambah setoran ekstra rutin δr setiap bulan, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 8D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menambah setoran ekstra rutin δr setiap bulan konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pinjaman 100.000 (20 thn, i=8%, R=10.185,22), menambah +1.000/thn memangkas hampir 3,5 tahun masa utang!</p>
  <ul>
    <li>Uji 8D-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 8D-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 8D khusus pembayaran tambahan (extra principal payment); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 8D (Menambah setoran ekstra rutin ΔR setiap bulan) menjembatani pembayaran tambahan (extra principal payment) ke penutup buku. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan setoran ekstra di awal vs akhir tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Makin awal E disetor, makin besar penghematan bunga majemuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makin awal E disetor, makin besar penghematan bunga majemuk.</li>
    <li>Setoran di tahun terakhir hampir tidak memberi penghematan berarti.</li>
    <li>Fokus 8E: membandingkan setoran ekstra di awal vs akhir tenor dalam kerangka pembayaran tambahan (extra principal payment).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 8.E (Membandingkan setoran ekstra di awal vs akhir tenor): Makin awal E disetor, makin besar penghematan bunga majemuk. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan parameter pada membandingkan setoran ekstra di awal vs akhir tenor, lalu selesaikan komponen skedul sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 8E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil membandingkan setoran ekstra di awal vs akhir tenor konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji beda setoran E = 10.000 pada t = 1 dibanding t = 4 untuk pinjaman 5 tahun.</p>
  <ul>
    <li>Uji 8E-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 8E-b: amati apakah skedul melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 8E khusus pembayaran tambahan (extra principal payment); instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 8E (Membandingkan setoran ekstra di awal vs akhir tenor) menjembatani pembayaran tambahan (extra principal payment) ke bab lanjutan. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Biaya Provisi dan Administrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghitung dampak biaya tetap di muka (provisi, admin, notaris) terhadap tingkat bunga efektif sebenarnya (APR riil) yang ditanggung debitur. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Dana bersih diterima (net proceeds) vs pokok kontrak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bila provisi dipotong di muka, debitur menerima L_bersih = L − F tetapi tetap membayar cicilan dari L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila provisi dipotong di muka, debitur menerima L_bersih = L − F tetapi tetap membayar cicilan dari L.</li>
    <li>Perbedaan ini selalu menaikkan bunga efektif riil di atas bunga kontrak.</li>
    <li>Fokus 9A: dana bersih diterima (net proceeds) vs pokok kontrak dalam kerangka biaya provisi dan administrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 9.A (Dana bersih diterima (net proceeds) vs pokok kontrak): Bila provisi dipotong di muka, debitur menerima L_bersih = L − F tetapi tetap membayar cicilan dari L. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan parameter pada dana bersih diterima (net proceeds) vs pokok kontrak, lalu selesaikan komponen amortisasi sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 9A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil dana bersih diterima (net proceeds) vs pokok kontrak konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman 100.000 dengan provisi 2% (2.000) memberi kas bersih 98.000 di t = 0 namun cicilan tetap dihitung dari 100.000.</p>
  <ul>
    <li>Uji 9A-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 9A-b: amati apakah amortisasi melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 9A khusus biaya provisi dan administrasi; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 9A (Dana bersih diterima (net proceeds) vs pokok kontrak) menjembatani biaya provisi dan administrasi ke tahap sintesis. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung bunga efektif riil termasuk provisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Cari i_riil sehingga PV angsuran kontrak sama dengan L_bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari i_riil sehingga PV angsuran kontrak sama dengan L_bersih.</li>
    <li>Gunakan interpolasi linear Bab 8 Buku 09.</li>
    <li>Fokus 9B: menghitung bunga efektif riil termasuk provisi dalam kerangka biaya provisi dan administrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 9.B (Menghitung bunga efektif riil termasuk provisi): Cari i_riil sehingga PV angsuran kontrak sama dengan L_bersih. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi parameter pada menghitung bunga efektif riil termasuk provisi, lalu selesaikan komponen kredit sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 9B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menghitung bunga efektif riil termasuk provisi konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 9A (i kontrak 8%, n = 5, R = 25.045,65), nilai L_bersih 98.000 menghasilkan bunga efektif riil ≈ 8,77%/thn!</p>
  <ul>
    <li>Uji 9B-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 9B-b: amati apakah kredit melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 9B khusus biaya provisi dan administrasi; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 9B (Menghitung bunga efektif riil termasuk provisi) menjembatani biaya provisi dan administrasi ke penutup buku. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>C. Dampak provisi lebih berat pada pinjaman tenor pendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Biaya tetap 2% yang tersebar di 1 tahun menambah bunga hampir +2%, sedangkan di 10 tahun jauh lebih kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tetap 2% yang tersebar di 1 tahun menambah bunga hampir +2%, sedangkan di 10 tahun jauh lebih kecil.</li>
    <li>Bandingkan kenaikan Δi pada n = 1 dibanding n = 5.</li>
    <li>Fokus 9C: dampak provisi lebih berat pada pinjaman tenor pendek dalam kerangka biaya provisi dan administrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 9.C (Dampak provisi lebih berat pada pinjaman tenor pendek): Biaya tetap 2% yang tersebar di 1 tahun menambah bunga hampir +2%, sedangkan di 10 tahun jauh lebih kecil. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun parameter pada dampak provisi lebih berat pada pinjaman tenor pendek, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 9C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil dampak provisi lebih berat pada pinjaman tenor pendek konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Provisi 2% pada pinjaman 1 tahun menambah bunga riil lebih dari +2,2 poin persen.</p>
  <ul>
    <li>Uji 9C-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 9C-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 9C khusus biaya provisi dan administrasi; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 9C (Dampak provisi lebih berat pada pinjaman tenor pendek) menjembatani biaya provisi dan administrasi ke bab lanjutan. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan dua bank dengan kombinasi bunga &amp; provisi berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bank A (bunga rendah + provisi tinggi) vs Bank B (bunga sedang + bebas provisi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bank A (bunga rendah + provisi tinggi) vs Bank B (bunga sedang + bebas provisi).</li>
    <li>Bandingkan lewat persamaan nilai berbasis kas bersih yang benar-benar diterima.</li>
    <li>Fokus 9D: membandingkan dua bank dengan kombinasi bunga &amp; provisi berbeda dalam kerangka biaya provisi dan administrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 9.D (Membandingkan dua bank dengan kombinasi bunga &amp; provisi berbeda): Bank A (bunga rendah + provisi tinggi) vs Bank B (bunga sedang + bebas provisi). Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan parameter pada membandingkan dua bank dengan kombinasi bunga &amp; provisi berbeda, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 9D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil membandingkan dua bank dengan kombinasi bunga &amp; provisi berbeda konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kedua tawaran memakai satu i_riil tunggal untuk menentukan pemenang mutlak.</p>
  <ul>
    <li>Uji 9D-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 9D-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 9D khusus biaya provisi dan administrasi; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 9D (Membandingkan dua bank dengan kombinasi bunga &amp; provisi berbeda) menjembatani biaya provisi dan administrasi ke modul berikutnya. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Memasukkan biaya asuransi atau admin berkala tiap cicilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tambahkan biaya berkala c ke setiap angsuran menjadi R_total = R + c.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan biaya berkala c ke setiap angsuran menjadi R_total = R + c.</li>
    <li>Gunakan R_total dalam penghitungan i_riil.</li>
    <li>Fokus 9E: memasukkan biaya asuransi atau admin berkala tiap cicilan dalam kerangka biaya provisi dan administrasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 9.E (Memasukkan biaya asuransi atau admin berkala tiap cicilan): Tambahkan biaya berkala c ke setiap angsuran menjadi R_total = R + c. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi parameter pada memasukkan biaya asuransi atau admin berkala tiap cicilan, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 9E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil memasukkan biaya asuransi atau admin berkala tiap cicilan konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya admin tetap 100 per angsuran tampak kecil namun menggeser tarif efektif secara nyata pada pinjaman nominal kecil.</p>
  <ul>
    <li>Uji 9E-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 9E-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 9E khusus biaya provisi dan administrasi; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 9E (Memasukkan biaya asuransi atau admin berkala tiap cicilan) menjembatani biaya provisi dan administrasi ke bagian studi kasus. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pelunasan Akhir Drop dan Balloon Payment</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas skenario di mana pembayaran terakhir berbeda dari angsuran reguler R—baik lebih kecil (drop payment) maupun jauh lebih besar (balloon payment). Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Pengertian drop payment (pembayaran penutup lebih kecil)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Muncul saat debitur membayar cicilan bulat R sedikit di atas minimum sehingga sisa terakhir &lt; R.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Muncul saat debitur membayar cicilan bulat R sedikit di atas minimum sehingga sisa terakhir &lt; R.</li>
    <li>Selalu terjadi pada t = n + 1 (setelah k pembayaran penuh).</li>
    <li>Fokus 10A: pengertian drop payment (pembayaran penutup lebih kecil) dalam kerangka pelunasan akhir drop dan balloon payment.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 10.A (Pengertian drop payment (pembayaran penutup lebih kecil)): Muncul saat debitur membayar cicilan bulat R sedikit di atas minimum sehingga sisa terakhir &lt; R. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan parameter pada pengertian drop payment (pembayaran penutup lebih kecil), lalu selesaikan komponen kewajiban sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 10A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil pengertian drop payment (pembayaran penutup lebih kecil) konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sisa saldo tepat sesudah pembayaran penuh ke-k lalu majemukkan 1 periode: Drop = B_k(1+i).</p>
  <ul>
    <li>Uji 10A-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 10A-b: amati apakah kewajiban melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 10A khusus pelunasan akhir drop dan balloon payment; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 10A (Pengertian drop payment (pembayaran penutup lebih kecil)) menjembatani pelunasan akhir drop dan balloon payment ke bab lanjutan. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Pengertian balloon payment (pembayaran penutup lebih besar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sisa kecil yang digabung ke cicilan terakhir (R + sisa) atau skema sengaja bernilai besar di akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa kecil yang digabung ke cicilan terakhir (R + sisa) atau skema sengaja bernilai besar di akhir.</li>
    <li>Menekan cicilan reguler namun menciptakan risiko pembiayaan ulang di akhir.</li>
    <li>Fokus 10B: pengertian balloon payment (pembayaran penutup lebih besar) dalam kerangka pelunasan akhir drop dan balloon payment.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 10.B (Pengertian balloon payment (pembayaran penutup lebih besar)): Sisa kecil yang digabung ke cicilan terakhir (R + sisa) atau skema sengaja bernilai besar di akhir. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter pada pengertian balloon payment (pembayaran penutup lebih besar), lalu selesaikan komponen amortisasi sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 10B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil pengertian balloon payment (pembayaran penutup lebih besar) konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pinjaman 100.000 (i=8%, 4 cicilan 15.000 lalu balloon di t=4): B_3 = 100.000×1,08^3 - 15.000×3,2464 = 77.275,20 → balloon t=4 = 77.275,20×1,08 - 0 = 83.457,22.</p>
  <ul>
    <li>Uji 10B-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 10B-b: amati apakah amortisasi melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 10B khusus pelunasan akhir drop dan balloon payment; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 10B (Pengertian balloon payment (pembayaran penutup lebih besar)) menjembatani pelunasan akhir drop dan balloon payment ke modul berikutnya. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Menentukan nilai R bila balloon B sudah ditetapkan di kontrak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Persamaan nilai: L = R·a_{n,i} + B·v^n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan nilai: L = R·a_{n,i} + B·v^n.</li>
    <li>Isolasi R = (L - B·v^n) / a_{n,i}.</li>
    <li>Fokus 10C: menentukan nilai r bila balloon b sudah ditetapkan di kontrak dalam kerangka pelunasan akhir drop dan balloon payment.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 10.C (Menentukan nilai R bila balloon B sudah ditetapkan di kontrak): Persamaan nilai: L = R·a_{n,i} + B·v^n. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa parameter pada menentukan nilai r bila balloon b sudah ditetapkan di kontrak, lalu selesaikan komponen kredit sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 10C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menentukan nilai r bila balloon b sudah ditetapkan di kontrak konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman 100.000, i=8%, n=4 dengan target balloon B = 50.000 di t=4 memberi R = (100.000 - 36.751,49) / 3,312127 = 19.096,04/thn.</p>
  <ul>
    <li>Uji 10C-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 10C-b: amati apakah kredit melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 10C khusus pelunasan akhir drop dan balloon payment; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 10C (Menentukan nilai R bila balloon B sudah ditetapkan di kontrak) menjembatani pelunasan akhir drop dan balloon payment ke bagian studi kasus. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung selisih total bunga skema balloon vs amortisasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Karena pokok ditahan lama, skema balloon selalu membebankan total bunga jauh lebih tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena pokok ditahan lama, skema balloon selalu membebankan total bunga jauh lebih tinggi.</li>
    <li>Bandingkan total bayar n·R + B terhadap amortisasi normal.</li>
    <li>Fokus 10D: menghitung selisih total bunga skema balloon vs amortisasi penuh dalam kerangka pelunasan akhir drop dan balloon payment.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 10.D (Menghitung selisih total bunga skema balloon vs amortisasi penuh): Karena pokok ditahan lama, skema balloon selalu membebankan total bunga jauh lebih tinggi. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan parameter pada menghitung selisih total bunga skema balloon vs amortisasi penuh, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 10D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menghitung selisih total bunga skema balloon vs amortisasi penuh konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 10C, total pembayaran 4R + B = 126.384,16, lebih mahal daripada amortisasi 4 tahun penuh.</p>
  <ul>
    <li>Uji 10D-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 10D-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 10D khusus pelunasan akhir drop dan balloon payment; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 10D (Menghitung selisih total bunga skema balloon vs amortisasi penuh) menjembatani pelunasan akhir drop dan balloon payment ke tahap sintesis. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Strategi menyiapkan dana pelunasan balloon payment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan tabungan sinking fund terpisah agar debitur siap membayar B saat jatuh tempo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan tabungan sinking fund terpisah agar debitur siap membayar B saat jatuh tempo.</li>
    <li>Hitung setoran tabungan tahunan = B / s_{n, i_tab}.</li>
    <li>Fokus 10E: strategi menyiapkan dana pelunasan balloon payment dalam kerangka pelunasan akhir drop dan balloon payment.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 10.E (Strategi menyiapkan dana pelunasan balloon payment): Menggabungkan tabungan sinking fund terpisah agar debitur siap membayar B saat jatuh tempo. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi parameter pada strategi menyiapkan dana pelunasan balloon payment, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 10E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil strategi menyiapkan dana pelunasan balloon payment konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila i_tab = 5%, untuk menyiapkan balloon 50.000 di t = 4 diperlukan tabungan 11.600,59/thn.</p>
  <ul>
    <li>Uji 10E-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 10E-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 10E khusus pelunasan akhir drop dan balloon payment; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 10E (Strategi menyiapkan dana pelunasan balloon payment) menjembatani pelunasan akhir drop dan balloon payment ke penutup buku. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Refinancing dan Peralihan Pinjaman</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas analisis keputusan memindahkan sisa pinjaman lama ke bank baru berbunga lebih rendah dengan memperhitungkan biaya penalti dan admin. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Menghitung sisa saldo pelunasan pinjaman lama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Gunakan metode prospektif/retrospektif untuk memperoleh B_k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan metode prospektif/retrospektif untuk memperoleh B_k.</li>
    <li>Tambahkan penalti pelunasan dini (bila ada) sebagai biaya pindah.</li>
    <li>Fokus 11A: menghitung sisa saldo pelunasan pinjaman lama dalam kerangka refinancing dan peralihan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 11.A (Menghitung sisa saldo pelunasan pinjaman lama): Gunakan metode prospektif/retrospektif untuk memperoleh B_k. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi parameter pada menghitung sisa saldo pelunasan pinjaman lama, lalu selesaikan komponen pelunasan sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 11A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menghitung sisa saldo pelunasan pinjaman lama konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika B_k = 60.000 dan penalti 2% (1.200), total pokok baru = 61.200.</p>
  <ul>
    <li>Uji 11A-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 11A-b: amati apakah pelunasan melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 11A khusus refinancing dan peralihan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 11A (Menghitung sisa saldo pelunasan pinjaman lama) menjembatani refinancing dan peralihan pinjaman ke bagian studi kasus. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung cicilan baru dan penghematan per periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>R_baru = L_baru / a_{n-k, i_baru}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>R_baru = L_baru / a_{n-k, i_baru}.</li>
    <li>Penghematan per periode = R_lama − R_baru.</li>
    <li>Fokus 11B: menghitung cicilan baru dan penghematan per periode dalam kerangka refinancing dan peralihan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 11.B (Menghitung cicilan baru dan penghematan per periode): R_baru = L_baru / a_{n-k, i_baru}. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tafsirkan parameter pada menghitung cicilan baru dan penghematan per periode, lalu selesaikan komponen kewajiban sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 11B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menghitung cicilan baru dan penghematan per periode konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan selisih cicilan terhadap bunga lama dan bunga baru pada sisa tenor yang sama.</p>
  <ul>
    <li>Uji 11B-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 11B-b: amati apakah kewajiban melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 11B khusus refinancing dan peralihan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 11B (Menghitung cicilan baru dan penghematan per periode) menjembatani refinancing dan peralihan pinjaman ke tahap sintesis. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Titik impas biaya refinancing (break-even period)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung berapa periode penghematan cicilan menutup biaya pindah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung berapa periode penghematan cicilan menutup biaya pindah.</li>
    <li>T_impas = Biaya pindah / Penghematan bulanan.</li>
    <li>Fokus 11C: titik impas biaya refinancing (break-even period) dalam kerangka refinancing dan peralihan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 11.C (Titik impas biaya refinancing (break-even period)): Hitung berapa periode penghematan cicilan menutup biaya pindah. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas parameter pada titik impas biaya refinancing (break-even period), lalu selesaikan komponen amortisasi sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 11C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil titik impas biaya refinancing (break-even period) konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya pindah 2.000 dan hemat 200/bln, titik impas nominal tercapai di 10 bulan.</p>
  <ul>
    <li>Uji 11C-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 11C-b: amati apakah amortisasi melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 11C khusus refinancing dan peralihan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 11C (Titik impas biaya refinancing (break-even period)) menjembatani refinancing dan peralihan pinjaman ke penutup buku. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan PV seluruh sisa kewajiban lama vs baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keputusan objektif: refinancing layak bila PV_baru + Biaya &lt; PV_lama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan objektif: refinancing layak bila PV_baru + Biaya &lt; PV_lama.</li>
    <li>Evaluasi keduanya pada suku bunga pasar baru i_baru.</li>
    <li>Fokus 11D: perbandingan pv seluruh sisa kewajiban lama vs baru dalam kerangka refinancing dan peralihan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 11.D (Perbandingan PV seluruh sisa kewajiban lama vs baru): Keputusan objektif: refinancing layak bila PV_baru + Biaya &lt; PV_lama. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan parameter pada perbandingan pv seluruh sisa kewajiban lama vs baru, lalu selesaikan komponen kredit sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 11D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil perbandingan pv seluruh sisa kewajiban lama vs baru konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hindari jebakan memperpanjang tenor ulang yang tampak murah bulanan tapi membengkakkan total bunga.</p>
  <ul>
    <li>Uji 11D-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 11D-b: amati apakah kredit melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 11D khusus refinancing dan peralihan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 11D (Perbandingan PV seluruh sisa kewajiban lama vs baru) menjembatani refinancing dan peralihan pinjaman ke bab lanjutan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa sebelum menandatangani refinancing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Cek penalti lama, biaya provisi baru, sisa tenor, dan perubahan tipe bunga (tetap vs mengambang).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek penalti lama, biaya provisi baru, sisa tenor, dan perubahan tipe bunga (tetap vs mengambang).</li>
    <li>Pastikan tidak ada biaya tersembunyi.</li>
    <li>Fokus 11E: daftar periksa sebelum menandatangani refinancing dalam kerangka refinancing dan peralihan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 11.E (Daftar periksa sebelum menandatangani refinancing): Cek penalti lama, biaya provisi baru, sisa tenor, dan perubahan tipe bunga (tetap vs mengambang). Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter pada daftar periksa sebelum menandatangani refinancing, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 11E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil daftar periksa sebelum menandatangani refinancing konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan tabel perbandingan berdampingan dua kolom.</p>
  <ul>
    <li>Uji 11E-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 11E-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 11E khusus refinancing dan peralihan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 11E (Daftar periksa sebelum menandatangani refinancing) menjembatani refinancing dan peralihan pinjaman ke modul berikutnya. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Perhitungan Pinjaman</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengidentifikasi lima kesalahan fatal dalam penyusunan skedul angsuran beserta koreksinya agar hasil selalu seimbang. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Menghitung bunga dari pokok awal L alih-alih sisa saldo B_{t-1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bunga efektif selalu menyusut mengikuti sisa saldo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga efektif selalu menyusut mengikuti sisa saldo.</li>
    <li>Menghitung dari L mencampur definisi bunga flat ke dalam amortisasi.</li>
    <li>Fokus 12A: menghitung bunga dari pokok awal l alih-alih sisa saldo b_{t-1} dalam kerangka kesalahan umum perhitungan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 12.A (Menghitung bunga dari pokok awal L alih-alih sisa saldo B_{t-1}): Bunga efektif selalu menyusut mengikuti sisa saldo. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi parameter pada menghitung bunga dari pokok awal l alih-alih sisa saldo b_{t-1}, lalu selesaikan komponen skedul sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 12A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menghitung bunga dari pokok awal l alih-alih sisa saldo b_{t-1} konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 3B, bunga tahun ke-2 adalah 8% × 82.954,35 = 6.636,35, bukan 8.000 lagi.</p>
  <ul>
    <li>Uji 12A-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 12A-b: amati apakah skedul melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 12A khusus kesalahan umum perhitungan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 12A (Menghitung bunga dari pokok awal L alih-alih sisa saldo B_{t-1}) menjembatani kesalahan umum perhitungan pinjaman ke penutup buku. Sumber: Broverman (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Bunga efektif selalu dihitung dari sisa saldo B_{t-1}, bukan dikalikan terus terhadap pokok awal L.</p>

  </details>

  <details>
  <summary><h3>B. Salah memakai pangkat n vs (n - k) pada saldo prospektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Saldo B_k hanya memuat sisa (n - k) cicilan, bukan seluruh n cicilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo B_k hanya memuat sisa (n - k) cicilan, bukan seluruh n cicilan.</li>
    <li>Cek bahwa sisa periode selalu berkurang 1 di tiap pembayaran.</li>
    <li>Fokus 12B: salah memakai pangkat n vs (n - k) pada saldo prospektif dalam kerangka kesalahan umum perhitungan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 12.B (Salah memakai pangkat n vs (n - k) pada saldo prospektif): Saldo B_k hanya memuat sisa (n - k) cicilan, bukan seluruh n cicilan. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun parameter pada salah memakai pangkat n vs (n - k) pada saldo prospektif, lalu selesaikan komponen pelunasan sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 12B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil salah memakai pangkat n vs (n - k) pada saldo prospektif konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 5 dan k = 3, sisa tenor = 2 (gunakan a_2, bukan a_3!).</p>
  <ul>
    <li>Uji 12B-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 12B-b: amati apakah pelunasan melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 12B khusus kesalahan umum perhitungan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 12B (Salah memakai pangkat n vs (n - k) pada saldo prospektif) menjembatani kesalahan umum perhitungan pinjaman ke bab lanjutan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Lupa mengonversi bunga tahunan ke bulanan pada KPR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencampur i tahunan dengan N dalam bulan menghasilkan cicilan selangit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencampur i tahunan dengan N dalam bulan menghasilkan cicilan selangit.</li>
    <li>Bagi APR dengan 12 sebelum menghitung a_{N, i_m}.</li>
    <li>Fokus 12C: lupa mengonversi bunga tahunan ke bulanan pada kpr dalam kerangka kesalahan umum perhitungan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 12.C (Lupa mengonversi bunga tahunan ke bulanan pada KPR): Mencampur i tahunan dengan N dalam bulan menghasilkan cicilan selangit. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan parameter pada lupa mengonversi bunga tahunan ke bulanan pada kpr, lalu selesaikan komponen kewajiban sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 12C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil lupa mengonversi bunga tahunan ke bulanan pada kpr konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman 120.000 (12%/thn, 12 bln) memakai 1%/bln → 10.661,85, bukan 12% → 19.372!</p>
  <ul>
    <li>Uji 12C-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 12C-b: amati apakah kewajiban melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 12C khusus kesalahan umum perhitungan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 12C (Lupa mengonversi bunga tahunan ke bulanan pada KPR) menjembatani kesalahan umum perhitungan pinjaman ke modul berikutnya. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan biaya provisi dalam perbandingan tawaran bank</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hanya melirik bunga terendah tanpa menghitung i_riil menyesatkan keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya melirik bunga terendah tanpa menghitung i_riil menyesatkan keputusan.</li>
    <li>Selalu uji dengan kas bersih yang diterima debitur.</li>
    <li>Fokus 12D: mengabaikan biaya provisi dalam perbandingan tawaran bank dalam kerangka kesalahan umum perhitungan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 12.D (Mengabaikan biaya provisi dalam perbandingan tawaran bank): Hanya melirik bunga terendah tanpa menghitung i_riil menyesatkan keputusan. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi parameter pada mengabaikan biaya provisi dalam perbandingan tawaran bank, lalu selesaikan komponen amortisasi sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 12D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil mengabaikan biaya provisi dalam perbandingan tawaran bank konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bunga 7% + provisi 4% pada tenor 2 thn jauh lebih mahal dari 8% bebas provisi.</p>
  <ul>
    <li>Uji 12D-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 12D-b: amati apakah amortisasi melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 12D khusus kesalahan umum perhitungan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 12D (Mengabaikan biaya provisi dalam perbandingan tawaran bank) menjembatani kesalahan umum perhitungan pinjaman ke bagian studi kasus. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Tidak menyesuaikan baris terakhir sehingga B_n ≠ 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Selalu sesuaikan R_n sebesar selisih pembulatan agar saldo akhir nol mutlak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu sesuaikan R_n sebesar selisih pembulatan agar saldo akhir nol mutlak.</li>
    <li>Biarkan sisa ±0,02 diserap pembayaran terakhir.</li>
    <li>Fokus 12E: tidak menyesuaikan baris terakhir sehingga b_n ≠ 0 dalam kerangka kesalahan umum perhitungan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 12.E (Tidak menyesuaikan baris terakhir sehingga B_n ≠ 0): Selalu sesuaikan R_n sebesar selisih pembulatan agar saldo akhir nol mutlak. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tafsirkan parameter pada tidak menyesuaikan baris terakhir sehingga b_n ≠ 0, lalu selesaikan komponen kredit sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 12E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil tidak menyesuaikan baris terakhir sehingga b_n ≠ 0 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporkan penyesuaian tersebut dalam catatan kaki tabel.</p>
  <ul>
    <li>Uji 12E-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 12E-b: amati apakah kredit melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 12E khusus kesalahan umum perhitungan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 12E (Tidak menyesuaikan baris terakhir sehingga B_n ≠ 0) menjembatani kesalahan umum perhitungan pinjaman ke tahap sintesis. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>F. Menganggap total bunga sebanding linear dengan tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperpanjang tenor 2× lipat menaikkan total bunga jauh lebih dari 2× lipat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memperpanjang tenor 2× lipat menaikkan total bunga jauh lebih dari 2× lipat.</li>
    <li>Selalu hitung n·R - L eksplisit untuk tiap pilihan tenor.</li>
    <li>Fokus 12F: menganggap total bunga sebanding linear dengan tenor dalam kerangka kesalahan umum perhitungan pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 12.F (Menganggap total bunga sebanding linear dengan tenor): Memperpanjang tenor 2× lipat menaikkan total bunga jauh lebih dari 2× lipat. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas parameter pada menganggap total bunga sebanding linear dengan tenor, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 12F secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menganggap total bunga sebanding linear dengan tenor konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek kembali perbandingan tenor 5 vs 20 tahun di Bab 5E.</p>
  <ul>
    <li>Uji 12F-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 12F-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 12F khusus kesalahan umum perhitungan pinjaman; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 12F (Menganggap total bunga sebanding linear dengan tenor) menjembatani kesalahan umum perhitungan pinjaman ke penutup buku. Sumber: Vaaler dkk. (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Angsuran Tetap dan Skedul</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan paket latihan terstruktur untuk menghitung angsuran R, menyusun tabel amortisasi penuh, serta memeriksa identitas jumlah kolom. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Latihan angsuran tetap tahunan 4 tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>L = 50.000, i = 10%, n = 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L = 50.000, i = 10%, n = 4.</li>
    <li>Hitung a_{4,10%}, R, dan total bunga.</li>
    <li>Fokus 13A: latihan angsuran tetap tahunan 4 tahun dalam kerangka latihan angsuran tetap dan skedul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 13.A (Latihan angsuran tetap tahunan 4 tahun): L = 50.000, i = 10%, n = 4. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter pada latihan angsuran tetap tahunan 4 tahun, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 13A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil latihan angsuran tetap tahunan 4 tahun konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: a = 3,169865; R = 15.773,54; total bunga = 13.094,16.</p>
  <ul>
    <li>Uji 13A-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 13A-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 13A khusus latihan angsuran tetap dan skedul; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 13A (Latihan angsuran tetap tahunan 4 tahun) menjembatani latihan angsuran tetap dan skedul ke modul berikutnya. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Latihan tabel amortisasi lengkap 4 baris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Lanjutkan soal 13A hingga saldo tepat 0,00.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lanjutkan soal 13A hingga saldo tepat 0,00.</li>
    <li>Hitung I_t, P_t, B_t tiap baris.</li>
    <li>Fokus 13B: latihan tabel amortisasi lengkap 4 baris dalam kerangka latihan angsuran tetap dan skedul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 13.B (Latihan tabel amortisasi lengkap 4 baris): Lanjutkan soal 13A hingga saldo tepat 0,00. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa parameter pada latihan tabel amortisasi lengkap 4 baris, lalu selesaikan komponen skedul sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 13B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil latihan tabel amortisasi lengkap 4 baris konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek Σ P = 50.000,00 dan B_4 = 0,00.</p>
  <ul>
    <li>Uji 13B-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 13B-b: amati apakah skedul melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 13B khusus latihan angsuran tetap dan skedul; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 13B (Latihan tabel amortisasi lengkap 4 baris) menjembatani latihan angsuran tetap dan skedul ke bagian studi kasus. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Latihan angsuran bulanan 24 bulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>L = 60.000, APR = 12% nominal bulanan, N = 24.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L = 60.000, APR = 12% nominal bulanan, N = 24.</li>
    <li>Gunakan i_m = 1%/bln.</li>
    <li>Fokus 13C: latihan angsuran bulanan 24 bulan dalam kerangka latihan angsuran tetap dan skedul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 13.C (Latihan angsuran bulanan 24 bulan): L = 60.000, APR = 12% nominal bulanan, N = 24. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan parameter pada latihan angsuran bulanan 24 bulan, lalu selesaikan komponen pelunasan sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 13C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil latihan angsuran bulanan 24 bulan konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: R = 2.824,41/bln.</p>
  <ul>
    <li>Uji 13C-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 13C-b: amati apakah pelunasan melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 13C khusus latihan angsuran tetap dan skedul; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 13C (Latihan angsuran bulanan 24 bulan) menjembatani latihan angsuran tetap dan skedul ke tahap sintesis. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Latihan membandingkan pokok tetap vs amortisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Gunakan data soal 13A dengan pokok tetap 12.500/thn.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan data soal 13A dengan pokok tetap 12.500/thn.</li>
    <li>Bandingkan total bunganya.</li>
    <li>Fokus 13D: latihan membandingkan pokok tetap vs amortisasi dalam kerangka latihan angsuran tetap dan skedul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 13.D (Latihan membandingkan pokok tetap vs amortisasi): Gunakan data soal 13A dengan pokok tetap 12.500/thn. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi parameter pada latihan membandingkan pokok tetap vs amortisasi, lalu selesaikan komponen kewajiban sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 13D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil latihan membandingkan pokok tetap vs amortisasi konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: bunga pokok tetap = 12.500,00 (hemat 594,16!).</p>
  <ul>
    <li>Uji 13D-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 13D-b: amati apakah kewajiban melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 13D khusus latihan angsuran tetap dan skedul; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 13D (Latihan membandingkan pokok tetap vs amortisasi) menjembatani latihan angsuran tetap dan skedul ke penutup buku. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci seluruh latihan Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Verifikasi empat identitas tabel pada seluruh jawaban.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi empat identitas tabel pada seluruh jawaban.</li>
    <li>Pastikan seluruh selisih pembulatan &lt; 0,05.</li>
    <li>Fokus 13E: audit kunci seluruh latihan bab 13 dalam kerangka latihan angsuran tetap dan skedul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 13.E (Audit kunci seluruh latihan Bab 13): Verifikasi empat identitas tabel pada seluruh jawaban. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun parameter pada audit kunci seluruh latihan bab 13, lalu selesaikan komponen amortisasi sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 13E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil audit kunci seluruh latihan bab 13 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh kunci 13A–D terverifikasi akurat.</p>
  <ul>
    <li>Uji 13E-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 13E-b: amati apakah amortisasi melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 13E khusus latihan angsuran tetap dan skedul; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 13E (Audit kunci seluruh latihan Bab 13) menjembatani latihan angsuran tetap dan skedul ke bab lanjutan. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Saldo, Pokok, Bunga, dan Balloon</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pencarian cepat saldo prospektif/retrospektif, pemisahan bunga-pokok baris tertentu, serta perhitungan skema balloon. Rujukan utama bab: <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Latihan saldo prospektif &amp; retrospektif di k = 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>L = 100.000, i = 8%, n = 10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L = 100.000, i = 8%, n = 10.</li>
    <li>Hitung B_5 lewat kedua metode.</li>
    <li>Fokus 14A: latihan saldo prospektif &amp; retrospektif di k = 5 dalam kerangka latihan saldo, pokok, bunga, dan balloon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 14.A (Latihan saldo prospektif &amp; retrospektif di k = 5): L = 100.000, i = 8%, n = 10. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tafsirkan parameter pada latihan saldo prospektif &amp; retrospektif di k = 5, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 14A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil latihan saldo prospektif &amp; retrospektif di k = 5 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: R = 14.902,95; B_5 = 59.503,15 (identik kedua cara!).</p>
  <ul>
    <li>Uji 14A-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 14A-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 14A khusus latihan saldo, pokok, bunga, dan balloon; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 14A (Latihan saldo prospektif &amp; retrospektif di k = 5) menjembatani latihan saldo, pokok, bunga, dan balloon ke tahap sintesis. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>B. Latihan isolasi bunga dan pokok periode ke-6</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Gunakan data 14A untuk menghitung I_6 dan P_6 tanpa tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan data 14A untuk menghitung I_6 dan P_6 tanpa tabel.</li>
    <li>Gunakan B_5×i atau rumus cepat P_t.</li>
    <li>Fokus 14B: latihan isolasi bunga dan pokok periode ke-6 dalam kerangka latihan saldo, pokok, bunga, dan balloon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 14.B (Latihan isolasi bunga dan pokok periode ke-6): Gunakan data 14A untuk menghitung I_6 dan P_6 tanpa tabel. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas parameter pada latihan isolasi bunga dan pokok periode ke-6, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 14B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil latihan isolasi bunga dan pokok periode ke-6 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: I_6 = 4.760,25.</p>
  <ul>
    <li>Uji 14B-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 14B-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 14B khusus latihan saldo, pokok, bunga, dan balloon; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 14B (Latihan isolasi bunga dan pokok periode ke-6) menjembatani latihan saldo, pokok, bunga, dan balloon ke penutup buku. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Latihan total bunga tahun 6 sampai 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Gunakan rumus blok Bab 5C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan rumus blok Bab 5C.</li>
    <li>5R − B_5.</li>
    <li>Fokus 14C: latihan total bunga tahun 6 sampai 10 dalam kerangka latihan saldo, pokok, bunga, dan balloon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 14.C (Latihan total bunga tahun 6 sampai 10): Gunakan rumus blok Bab 5C. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan parameter pada latihan total bunga tahun 6 sampai 10, lalu selesaikan komponen skedul sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 14C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil latihan total bunga tahun 6 sampai 10 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: 15.011,59.</p>
  <ul>
    <li>Uji 14C-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 14C-b: amati apakah skedul melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 14C khusus latihan saldo, pokok, bunga, dan balloon; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 14C (Latihan total bunga tahun 6 sampai 10) menjembatani latihan saldo, pokok, bunga, dan balloon ke bab lanjutan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>D. Latihan balloon payment B = 40.000 di t = 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>L = 100.000, i = 8%, n = 5, balloon 40.000.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>L = 100.000, i = 8%, n = 5, balloon 40.000.</li>
    <li>Cari R tahunan.</li>
    <li>Fokus 14D: latihan balloon payment b = 40.000 di t = 5 dalam kerangka latihan saldo, pokok, bunga, dan balloon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 14.D (Latihan balloon payment B = 40.000 di t = 5): L = 100.000, i = 8%, n = 5, balloon 40.000. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter pada latihan balloon payment b = 40.000 di t = 5, lalu selesaikan komponen pelunasan sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 14D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil latihan balloon payment b = 40.000 di t = 5 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kunci: R = 18.227,39.</p>
  <ul>
    <li>Uji 14D-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 14D-b: amati apakah pelunasan melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 14D khusus latihan saldo, pokok, bunga, dan balloon; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 14D (Latihan balloon payment B = 40.000 di t = 5) menjembatani latihan saldo, pokok, bunga, dan balloon ke modul berikutnya. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Rekapitulasi audit dan kunci Bab 14</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Uji kembali saldo penutup seluruh soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kembali saldo penutup seluruh soal.</li>
    <li>Pastikan nol mutlak di akhir tenor.</li>
    <li>Fokus 14E: rekapitulasi audit dan kunci bab 14 dalam kerangka latihan saldo, pokok, bunga, dan balloon.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 14.E (Rekapitulasi audit dan kunci Bab 14): Uji kembali saldo penutup seluruh soal. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa parameter pada rekapitulasi audit dan kunci bab 14, lalu selesaikan komponen kewajiban sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 14E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil rekapitulasi audit dan kunci bab 14 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh kunci 14A–D lolos audit silang.</p>
  <ul>
    <li>Uji 14E-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 14E-b: amati apakah kewajiban melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 14E khusus latihan saldo, pokok, bunga, dan balloon; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 14E (Rekapitulasi audit dan kunci Bab 14) menjembatani latihan saldo, pokok, bunga, dan balloon ke bagian studi kasus. Sumber: Vaaler dkk. (2019).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita Kredit Rumah, Kendaraan, dan Modal Kerja</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario kredit nyata sehari-hari menjadi model amortisasi lengkap beserta interpretasi keputusan finansial. Rujukan utama bab: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Simulasi KPR dengan DP 20% dan bunga tetap 5 tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Harga rumah 500 juta, DP 100 juta, L = 400 juta, bunga 9%/thn efektif bulanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga rumah 500 juta, DP 100 juta, L = 400 juta, bunga 9%/thn efektif bulanan.</li>
    <li>Hitung cicilan tahunan setara dan saldo akhir tahun ke-5.</li>
    <li>Fokus 15A: simulasi kpr dengan dp 20% dan bunga tetap 5 tahun dalam kerangka soal cerita kredit rumah, kendaraan, dan modal kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 15.A (Simulasi KPR dengan DP 20% dan bunga tetap 5 tahun): Harga rumah 500 juta, DP 100 juta, L = 400 juta, bunga 9%/thn efektif bulanan. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun parameter pada simulasi kpr dengan dp 20% dan bunga tetap 5 tahun, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 15A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil simulasi kpr dengan dp 20% dan bunga tetap 5 tahun konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Memahami besar pokok yang sebenarnya baru sedikit berkurang di 5 tahun awal KPR.</p>
  <ul>
    <li>Uji 15A-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 15A-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 15A khusus soal cerita kredit rumah, kendaraan, dan modal kerja; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 15A (Simulasi KPR dengan DP 20% dan bunga tetap 5 tahun) menjembatani soal cerita kredit rumah, kendaraan, dan modal kerja ke bab lanjutan. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>B. Kredit kendaraan 3 tahun bunga flat vs efektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bandingkan penawaran dealer 6%/thn flat terhadap kredit bank 11%/thn efektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan penawaran dealer 6%/thn flat terhadap kredit bank 11%/thn efektif.</li>
    <li>Konversi keduanya ke total pembayaran dan i_riil.</li>
    <li>Fokus 15B: kredit kendaraan 3 tahun bunga flat vs efektif dalam kerangka soal cerita kredit rumah, kendaraan, dan modal kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 15.B (Kredit kendaraan 3 tahun bunga flat vs efektif): Bandingkan penawaran dealer 6%/thn flat terhadap kredit bank 11%/thn efektif. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan parameter pada kredit kendaraan 3 tahun bunga flat vs efektif, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 15B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil kredit kendaraan 3 tahun bunga flat vs efektif konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dealer flat 6% setara lebih dari 11% efektif — periksa angka total sebelum memilih.</p>
  <ul>
    <li>Uji 15B-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 15B-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 15B khusus soal cerita kredit rumah, kendaraan, dan modal kerja; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 15B (Kredit kendaraan 3 tahun bunga flat vs efektif) menjembatani soal cerita kredit rumah, kendaraan, dan modal kerja ke modul berikutnya. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>C. Kredit modal kerja musiman dengan grace period</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Usaha membutuhkan 3 bulan masa tenggang pokok lalu cicilan tetap 9 bulan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Usaha membutuhkan 3 bulan masa tenggang pokok lalu cicilan tetap 9 bulan.</li>
    <li>Hitung arus kas bulanan total.</li>
    <li>Fokus 15C: kredit modal kerja musiman dengan grace period dalam kerangka soal cerita kredit rumah, kendaraan, dan modal kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 15.C (Kredit modal kerja musiman dengan grace period): Usaha membutuhkan 3 bulan masa tenggang pokok lalu cicilan tetap 9 bulan. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi parameter pada kredit modal kerja musiman dengan grace period, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 15C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil kredit modal kerja musiman dengan grace period konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjaga likuiditas awal masa produksi tanpa kapitalisasi bunga berlebihan.</p>
  <ul>
    <li>Uji 15C-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 15C-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 15C khusus soal cerita kredit rumah, kendaraan, dan modal kerja; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 15C (Kredit modal kerja musiman dengan grace period) menjembatani soal cerita kredit rumah, kendaraan, dan modal kerja ke bagian studi kasus. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>D. Keputusan pelunasan dini memakai bonus tahunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai penghematan bunga jika bonus dipakai melunasi sebagian pokok KPR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai penghematan bunga jika bonus dipakai melunasi sebagian pokok KPR.</li>
    <li>Bandingkan bunga kredit vs bunga deposito bersih setelah pajak.</li>
    <li>Fokus 15D: keputusan pelunasan dini memakai bonus tahunan dalam kerangka soal cerita kredit rumah, kendaraan, dan modal kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 15.D (Keputusan pelunasan dini memakai bonus tahunan): Menilai penghematan bunga jika bonus dipakai melunasi sebagian pokok KPR. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tafsirkan parameter pada keputusan pelunasan dini memakai bonus tahunan, lalu selesaikan komponen skedul sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 15D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil keputusan pelunasan dini memakai bonus tahunan konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bunga KPR 9% dan deposito bersih 4%, menyetor bonus ke pokok menghemat 5%/thn pasti.</p>
  <ul>
    <li>Uji 15D-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 15D-b: amati apakah skedul melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 15D khusus soal cerita kredit rumah, kendaraan, dan modal kerja; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 15D (Keputusan pelunasan dini memakai bonus tahunan) menjembatani soal cerita kredit rumah, kendaraan, dan modal kerja ke tahap sintesis. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi batas asumsi risiko suku bunga mengambang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Uji dampak kenaikan bunga floating +2% di tahun ke-6 KPR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji dampak kenaikan bunga floating +2% di tahun ke-6 KPR.</li>
    <li>Laporkan skenario dasar dan skenario tekanan.</li>
    <li>Fokus 15E: evaluasi batas asumsi risiko suku bunga mengambang dalam kerangka soal cerita kredit rumah, kendaraan, dan modal kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 15.E (Evaluasi batas asumsi risiko suku bunga mengambang): Uji dampak kenaikan bunga floating +2% di tahun ke-6 KPR. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas parameter pada evaluasi batas asumsi risiko suku bunga mengambang, lalu selesaikan komponen pelunasan sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 15E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil evaluasi batas asumsi risiko suku bunga mengambang konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyiapkan dana cadangan cicilan melindungi arus kas keluarga.</p>
  <ul>
    <li>Uji 15E-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 15E-b: amati apakah pelunasan melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 15E khusus soal cerita kredit rumah, kendaraan, dan modal kerja; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 15E (Evaluasi batas asumsi risiko suku bunga mengambang) menjembatani soal cerita kredit rumah, kendaraan, dan modal kerja ke penutup buku. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Memeriksa Kebenaran Skedul Angsuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini meresmikan empat uji audit cepat agar setiap tabel amortisasi yang disusun dijamin akurat 100%. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Uji jumlah pokok Σ P_t sama dengan L</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jika meleset &gt; 0,05 berarti ada kesalahan aritmatika pokok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika meleset &gt; 0,05 berarti ada kesalahan aritmatika pokok.</li>
    <li>Verifikasi kembali tiap baris P_t = R - I_t.</li>
    <li>Fokus 16A: uji jumlah pokok σ p_t sama dengan l dalam kerangka memeriksa kebenaran skedul angsuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 16.A (Uji jumlah pokok Σ P_t sama dengan L): Jika meleset &gt; 0,05 berarti ada kesalahan aritmatika pokok. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa parameter pada uji jumlah pokok σ p_t sama dengan l, lalu selesaikan komponen kredit sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 16A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil uji jumlah pokok σ p_t sama dengan l konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit primer seluruh tabel.</p>
  <ul>
    <li>Uji 16A-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 16A-b: amati apakah kredit melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 16A khusus memeriksa kebenaran skedul angsuran; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 16A (Uji jumlah pokok Σ P_t sama dengan L) menjembatani memeriksa kebenaran skedul angsuran ke bagian studi kasus. Sumber: Broverman (2017).</p>

  <h4>Kesalahan umum</h4>
  <p>Saldo penutup B_n = 0 belum membuktikan ketiadaan kesalahan bila ada dua galat tengah yang saling menghapus.</p>

  </details>

  <details>
  <summary><h3>B. Uji rasio pertumbuhan pokok P_t / P_{t-1} = 1 + i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sifat geometrik ini langsung menangkap satu baris bunga yang salah hitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat geometrik ini langsung menangkap satu baris bunga yang salah hitung.</li>
    <li>Cek minimal dua pasangan baris berurutan.</li>
    <li>Fokus 16B: uji rasio pertumbuhan pokok p_t / p_{t-1} = 1 + i dalam kerangka memeriksa kebenaran skedul angsuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 16.B (Uji rasio pertumbuhan pokok P_t / P_{t-1} = 1 + i): Sifat geometrik ini langsung menangkap satu baris bunga yang salah hitung. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan parameter pada uji rasio pertumbuhan pokok p_t / p_{t-1} = 1 + i, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 16B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil uji rasio pertumbuhan pokok p_t / p_{t-1} = 1 + i konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 3B, P_3/P_2 = 1,0800 tepat.</p>
  <ul>
    <li>Uji 16B-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 16B-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 16B khusus memeriksa kebenaran skedul angsuran; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 16B (Uji rasio pertumbuhan pokok P_t / P_{t-1} = 1 + i) menjembatani memeriksa kebenaran skedul angsuran ke tahap sintesis. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Uji silang saldo B_k terhadap rumus prospektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Ambil satu baris acak di tengah tabel dan cocokkan terhadap R·a_{n-k}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil satu baris acak di tengah tabel dan cocokkan terhadap R·a_{n-k}.</li>
    <li>Menjamin ketiadaan galat kumulatif tersembunyi.</li>
    <li>Fokus 16C: uji silang saldo b_k terhadap rumus prospektif dalam kerangka memeriksa kebenaran skedul angsuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 16.C (Uji silang saldo B_k terhadap rumus prospektif): Ambil satu baris acak di tengah tabel dan cocokkan terhadap R·a_{n-k}. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi parameter pada uji silang saldo b_k terhadap rumus prospektif, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 16C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil uji silang saldo b_k terhadap rumus prospektif konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika B_3 tabel = B_3 prospektif, separuh atas dan bawah tabel keduanya sehat.</p>
  <ul>
    <li>Uji 16C-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 16C-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 16C khusus memeriksa kebenaran skedul angsuran; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 16C (Uji silang saldo B_k terhadap rumus prospektif) menjembatani memeriksa kebenaran skedul angsuran ke penutup buku. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Uji penutup B_n = 0,00 dan catatan pembulatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pastikan saldo akhir tepat nol setelah penyesuaian beberapa sen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan saldo akhir tepat nol setelah penyesuaian beberapa sen.</li>
    <li>Tandai jelas nilai R_n akhir yang disesuaikan.</li>
    <li>Fokus 16D: uji penutup b_n = 0,00 dan catatan pembulatan dalam kerangka memeriksa kebenaran skedul angsuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 16.D (Uji penutup B_n = 0,00 dan catatan pembulatan): Pastikan saldo akhir tepat nol setelah penyesuaian beberapa sen. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun parameter pada uji penutup b_n = 0,00 dan catatan pembulatan, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 16D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil uji penutup b_n = 0,00 dan catatan pembulatan konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjamin kesiapan pakai di pembukuan akuntansi.</p>
  <ul>
    <li>Uji 16D-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 16D-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 16D khusus memeriksa kebenaran skedul angsuran; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 16D (Uji penutup B_n = 0,00 dan catatan pembulatan) menjembatani memeriksa kebenaran skedul angsuran ke bab lanjutan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Checklist audit akhir empat langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Rangkuman empat gerbang mutu tabel amortisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkuman empat gerbang mutu tabel amortisasi.</li>
    <li>Centang satu per satu sebelum menyelesaikan kasus.</li>
    <li>Fokus 16E: checklist audit akhir empat langkah dalam kerangka memeriksa kebenaran skedul angsuran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 16.E (Checklist audit akhir empat langkah): Rangkuman empat gerbang mutu tabel amortisasi. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan parameter pada checklist audit akhir empat langkah, lalu selesaikan komponen skedul sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 16E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil checklist audit akhir empat langkah konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dipakai di akhir kajian kasus Bab 18.</p>
  <ul>
    <li>Uji 16E-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 16E-b: amati apakah skedul melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 16E khusus memeriksa kebenaran skedul angsuran; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 16E (Checklist audit akhir empat langkah) menjembatani memeriksa kebenaran skedul angsuran ke modul berikutnya. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan Amortisasi dan Pelunasan Alternatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan amortisasi biasa dengan perubahan bunga di tengah tenor, pembayaran ekstra, dan dana pelunasan terpisah (sinking fund). Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler dkk. (2019)</a>.</p>

  <details>
  <summary><h3>A. Amortisasi dengan reset suku bunga di tahun ke-k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung B_k dengan bunga lama i_1, lalu hitung ulang R_baru dengan i_2 pada sisa (n - k).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung B_k dengan bunga lama i_1, lalu hitung ulang R_baru dengan i_2 pada sisa (n - k).</li>
    <li>Pinjaman tetap lunas tepat di t = n.</li>
    <li>Fokus 17A: amortisasi dengan reset suku bunga di tahun ke-k dalam kerangka gabungan amortisasi dan pelunasan alternatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 17.A (Amortisasi dengan reset suku bunga di tahun ke-k): Hitung B_k dengan bunga lama i_1, lalu hitung ulang R_baru dengan i_2 pada sisa (n - k). Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas parameter pada amortisasi dengan reset suku bunga di tahun ke-k, lalu selesaikan komponen amortisasi sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 17A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil amortisasi dengan reset suku bunga di tahun ke-k konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>L=100.000, i_1=8% (thn 1–2), i_2=10% (thn 3–5): B_2 = 64.545,06 → R_baru = 25.954,52/thn.</p>
  <ul>
    <li>Uji 17A-a: ganti suku bunga menjadi 11% lalu catat perubahan cicilan.</li>
    <li>Uji 17A-b: amati apakah amortisasi melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 17A khusus gabungan amortisasi dan pelunasan alternatif; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 17A (Amortisasi dengan reset suku bunga di tahun ke-k) menjembatani gabungan amortisasi dan pelunasan alternatif ke penutup buku. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan biaya amortisasi vs sinking fund</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Saat bunga pinjaman i sama dengan bunga sinking fund j, kedua skema memiliki biaya total setara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat bunga pinjaman i sama dengan bunga sinking fund j, kedua skema memiliki biaya total setara.</li>
    <li>Bila j &lt; i, sinking fund lebih mahal.</li>
    <li>Fokus 17B: perbandingan biaya amortisasi vs sinking fund dalam kerangka gabungan amortisasi dan pelunasan alternatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 17.B (Perbandingan biaya amortisasi vs sinking fund): Saat bunga pinjaman i sama dengan bunga sinking fund j, kedua skema memiliki biaya total setara. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan parameter pada perbandingan biaya amortisasi vs sinking fund, lalu selesaikan komponen kredit sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 17B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil perbandingan biaya amortisasi vs sinking fund konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan pada L = 100.000, n = 5, i = j = 8% (total bayar tahunan identik 25.045,65!).</p>
  <ul>
    <li>Uji 17B-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 17B-b: amati apakah kredit melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 17B khusus gabungan amortisasi dan pelunasan alternatif; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 17B (Perbandingan biaya amortisasi vs sinking fund) menjembatani gabungan amortisasi dan pelunasan alternatif ke bab lanjutan. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan grace period dengan pembayaran ekstra</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Hitung dampak melunasi saldo kapitalisasi lebih cepat dari jadwal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung dampak melunasi saldo kapitalisasi lebih cepat dari jadwal.</li>
    <li>Gunakan metode retrospektif pada tanggal setoran ekstra.</li>
    <li>Fokus 17C: menggabungkan grace period dengan pembayaran ekstra dalam kerangka gabungan amortisasi dan pelunasan alternatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 17.C (Menggabungkan grace period dengan pembayaran ekstra): Hitung dampak melunasi saldo kapitalisasi lebih cepat dari jadwal. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung parameter pada menggabungkan grace period dengan pembayaran ekstra, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 17C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menggabungkan grace period dengan pembayaran ekstra konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan beban bunga atas bunga secara nyata.</p>
  <ul>
    <li>Uji 17C-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 17C-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 17C khusus gabungan amortisasi dan pelunasan alternatif; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 17C (Menggabungkan grace period dengan pembayaran ekstra) menjembatani gabungan amortisasi dan pelunasan alternatif ke modul berikutnya. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Menggabungkan dua pinjaman berbeda bunga menjadi satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tentukan total pokok gabungan dan bunga rata-rata tertimbang awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tentukan total pokok gabungan dan bunga rata-rata tertimbang awal.</li>
    <li>Bandingkan total cicilan baru terhadap jumlah kedua cicilan lama.</li>
    <li>Fokus 17D: menggabungkan dua pinjaman berbeda bunga menjadi satu dalam kerangka gabungan amortisasi dan pelunasan alternatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 17.D (Menggabungkan dua pinjaman berbeda bunga menjadi satu): Tentukan total pokok gabungan dan bunga rata-rata tertimbang awal. Rujukan: Vaaler dkk. (2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa parameter pada menggabungkan dua pinjaman berbeda bunga menjadi satu, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 17D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil menggabungkan dua pinjaman berbeda bunga menjadi satu konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Persiapan praktis bagi konsolidasi utang usaha.</p>
  <ul>
    <li>Uji 17D-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 17D-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 17D khusus gabungan amortisasi dan pelunasan alternatif; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 17D (Menggabungkan dua pinjaman berbeda bunga menjadi satu) menjembatani gabungan amortisasi dan pelunasan alternatif ke bagian studi kasus. Sumber: Vaaler dkk. (2019).</p>

  </details>

  <details>
  <summary><h3>E. Batas peralihan ke valuasi obligasi dan penyusutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan jembatan dari Buku 10 menuju metode penyusutan aset dan obligasi (rumpun 04).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menegaskan jembatan dari Buku 10 menuju metode penyusutan aset dan obligasi (rumpun 04).</li>
    <li>Skedul pinjaman selesai di Buku 10.</li>
    <li>Fokus 17E: batas peralihan ke valuasi obligasi dan penyusutan dalam kerangka gabungan amortisasi dan pelunasan alternatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 17.E (Batas peralihan ke valuasi obligasi dan penyusutan): Menegaskan jembatan dari Buku 10 menuju metode penyusutan aset dan obligasi (rumpun 04). Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan parameter pada batas peralihan ke valuasi obligasi dan penyusutan, lalu selesaikan komponen kontrak sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 17E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil batas peralihan ke valuasi obligasi dan penyusutan konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus utama Bab 18.</p>
  <ul>
    <li>Uji 17E-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 17E-b: amati apakah kontrak melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 17E khusus gabungan amortisasi dan pelunasan alternatif; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 17E (Batas peralihan ke valuasi obligasi dan penyusutan) menjembatani gabungan amortisasi dan pelunasan alternatif ke tahap sintesis. Sumber: Broverman (2017).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Pinjaman Usaha Lima Tahun</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menjalankan satu kajian kasus menyeluruh: merancang, mengaudit, dan membandingkan skema pinjaman modal kerja usaha sebesar Rp100.000 (i = 8%, n = 5) dengan opsi setoran ekstra dan reset bunga. Rujukan utama bab: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi kredit modal kerja dan pilihan skema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pokok L = 100.000, bunga efektif 8%/thn, tenor 5 tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok L = 100.000, bunga efektif 8%/thn, tenor 5 tahun.</li>
    <li>Bandingkan skema standar amortisasi tetap vs pokok tetap.</li>
    <li>Fokus 18A: spesifikasi kredit modal kerja dan pilihan skema dalam kerangka kajian kasus pinjaman usaha lima tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 18.A (Spesifikasi kredit modal kerja dan pilihan skema): Pokok L = 100.000, bunga efektif 8%/thn, tenor 5 tahun. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan parameter pada spesifikasi kredit modal kerja dan pilihan skema, lalu selesaikan komponen kewajiban sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 18A secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil spesifikasi kredit modal kerja dan pilihan skema konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh parameter didefinisikan jelas tanpa biaya tersembunyi.</p>
  <ul>
    <li>Uji 18A-a: ganti suku bunga menjadi 6% lalu catat perubahan cicilan.</li>
    <li>Uji 18A-b: amati apakah kewajiban melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 18A khusus kajian kasus pinjaman usaha lima tahun; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 18A (Spesifikasi kredit modal kerja dan pilihan skema) menjembatani kajian kasus pinjaman usaha lima tahun ke modul berikutnya. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>B. Penyusunan skedul amortisasi penuh dan audit 4 identitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Angsuran R = 25.045,65/thn, total bunga = 25.228,23.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Angsuran R = 25.045,65/thn, total bunga = 25.228,23.</li>
    <li>Gunakan kembali seluruh baris terverifikasi Bab 3B.</li>
    <li>Fokus 18B: penyusunan skedul amortisasi penuh dan audit 4 identitas dalam kerangka kajian kasus pinjaman usaha lima tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 18.B (Penyusunan skedul amortisasi penuh dan audit 4 identitas): Angsuran R = 25.045,65/thn, total bunga = 25.228,23. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi parameter pada penyusunan skedul amortisasi penuh dan audit 4 identitas, lalu selesaikan komponen amortisasi sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 18B secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil penyusunan skedul amortisasi penuh dan audit 4 identitas konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Σ P = 100.000,00; Σ I = 25.228,23; B_5 = 0,00.</p>
  <ul>
    <li>Uji 18B-a: ganti suku bunga menjadi 7% lalu catat perubahan cicilan.</li>
    <li>Uji 18B-b: amati apakah amortisasi melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 18B khusus kajian kasus pinjaman usaha lima tahun; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 18B (Penyusunan skedul amortisasi penuh dan audit 4 identitas) menjembatani kajian kasus pinjaman usaha lima tahun ke bagian studi kasus. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>C. Skenario intervensi: setoran ekstra Rp20.000 di akhir tahun ke-2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Saldo turun dari 64.545,06 menjadi 44.545,06.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo turun dari 64.545,06 menjadi 44.545,06.</li>
    <li>Hitung cicilan recasting baru (17.284,98/thn).</li>
    <li>Fokus 18C: skenario intervensi: setoran ekstra rp20.000 di akhir tahun ke-2 dalam kerangka kajian kasus pinjaman usaha lima tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 18.C (Skenario intervensi: setoran ekstra Rp20.000 di akhir tahun ke-2): Saldo turun dari 64.545,06 menjadi 44.545,06. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tafsirkan parameter pada skenario intervensi: setoran ekstra rp20.000 di akhir tahun ke-2, lalu selesaikan komponen kredit sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 18C secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil skenario intervensi: setoran ekstra rp20.000 di akhir tahun ke-2 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghemat total bunga signifikan dibanding jadwal dasar.</p>
  <ul>
    <li>Uji 18C-a: ganti suku bunga menjadi 8% lalu catat perubahan cicilan.</li>
    <li>Uji 18C-b: amati apakah kredit melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 18C khusus kajian kasus pinjaman usaha lima tahun; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 18C (Skenario intervensi: setoran ekstra Rp20.000 di akhir tahun ke-2) menjembatani kajian kasus pinjaman usaha lima tahun ke tahap sintesis. Sumber: Broverman (2017).</p>

  </details>

  <details>
  <summary><h3>D. Skenario tekanan: suku bunga naik menjadi 10% mulai tahun ke-3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tanpa setoran ekstra, cicilan tahun 3–5 naik menjadi 25.954,52/thn.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa setoran ekstra, cicilan tahun 3–5 naik menjadi 25.954,52/thn.</li>
    <li>Bandingkan ketahanan arus kas dengan skenario dasar.</li>
    <li>Fokus 18D: skenario tekanan: suku bunga naik menjadi 10% mulai tahun ke-3 dalam kerangka kajian kasus pinjaman usaha lima tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 18.D (Skenario tekanan: suku bunga naik menjadi 10% mulai tahun ke-3): Tanpa setoran ekstra, cicilan tahun 3–5 naik menjadi 25.954,52/thn. Rujukan: Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas parameter pada skenario tekanan: suku bunga naik menjadi 10% mulai tahun ke-3, lalu selesaikan komponen pinjaman sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 18D secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil skenario tekanan: suku bunga naik menjadi 10% mulai tahun ke-3 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggambarkan pentingnya cadangan kas menghadapi kenaikan bunga.</p>
  <ul>
    <li>Uji 18D-a: ganti suku bunga menjadi 9% lalu catat perubahan cicilan.</li>
    <li>Uji 18D-b: amati apakah pinjaman melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 18D khusus kajian kasus pinjaman usaha lima tahun; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 18D (Skenario tekanan: suku bunga naik menjadi 10% mulai tahun ke-3) menjembatani kajian kasus pinjaman usaha lima tahun ke penutup buku. Sumber: Zutter &amp; Smart (2022).</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi akhir dan penutup Buku 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Rangkuman perbandingan ketiga skenario beserta batas asumsi model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangkuman perbandingan ketiga skenario beserta batas asumsi model.</li>
    <li>Semua angka lulus audit saldo nol.</li>
    <li>Fokus 18E: rekomendasi akhir dan penutup buku 10 dalam kerangka kajian kasus pinjaman usaha lima tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi 18.E (Rekomendasi akhir dan penutup Buku 10): Rangkuman perbandingan ketiga skenario beserta batas asumsi model. Rujukan: Broverman (2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan parameter pada rekomendasi akhir dan penutup buku 10, lalu selesaikan komponen angsuran sesuai ketentuan.</p>
  <ul>
    <li>Tandai angka input 18E secara terpisah sebelum kalkulasi.</li>
    <li>Pastikan hasil rekomendasi akhir dan penutup buku 10 konsisten terhadap saldo berjalan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Buku 10 tuntas; siap melangkah ke buku penyusutan dan amortisasi lanjutan.</p>
  <ul>
    <li>Uji 18E-a: ganti suku bunga menjadi 10% lalu catat perubahan cicilan.</li>
    <li>Uji 18E-b: amati apakah angsuran melunasi pokok lebih cepat saat tenor dipersingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup 18E khusus kajian kasus pinjaman usaha lima tahun; instrumen pasar modal dan pajak dikecualikan.</p>

  <h4>Keterkaitan</h4>
  <p>Bagian 18E (Rekomendasi akhir dan penutup Buku 10) menjembatani kajian kasus pinjaman usaha lima tahun ke bab lanjutan. Sumber: Broverman (2017).</p>

  </details>

</details>
