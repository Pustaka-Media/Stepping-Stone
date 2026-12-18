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

<p><strong>Catatan:</strong> Bab ini memodelkan peran uang muka (down payment) terhadap pokok pinjaman efektif, rasio loan-to-value (LTV), efisiensi bunga, dan likuiditas debitur. Rujukan: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Menghitung pokok efektif setelah dikurangi uang muka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan besarnya pokok pinjaman efektif L yang benar-benar dibebani bunga setelah harga aset dikurangi uang muka (DP).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga perolehan aset (V) terdiri dari ekuitas awal (DP) dan utang bank (L).</li>
    <li>DP dibayarkan di t = 0 sehingga tidak ikut terakumulasi bunga sepanjang tenor.</li>
    <li>Persentase DP dihitung dari harga transaksi, bukan dari plafon pinjaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L = V - DP = V(1 - d), dengan V harga aset, DP uang muka nominal, dan d rasio DP terhadap harga (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan DP = d · V ke dalam persamaan pokok efektif L = V - DP sebelum menghitung angsuran R = L / a_{n,i}.</p>
  <ul>
    <li>Pisahkan biaya transaksi tidak dibiayai (pajak, notaris) dari V agar pokok L tidak meleset.</li>
    <li>Hitung R menggunakan pokok efektif L, bukan harga kotor V.</li>
    <li>Verifikasi bahwa DP + L sama persis dengan harga aset V.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Aset bernilai V = 200.000 dengan d = 20% memberi DP = 40.000 dan pokok efektif L = 160.000. Pada i = 8% dan n = 10 tahun, cicilan tahunan adalah R = 160.000 / a_{10, 0,08} = 23.844,72.</p>
  <ul>
    <li>Jika DP dinaikkan menjadi 30% (60.000), buktikan pokok turun ke 140.000 dan R = 20.864,13.</li>
    <li>Hitung selisih cicilan tahunan bila DP dikurangi dari 20% menjadi 10%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengurangan pokok di t = 0 tanpa melibatkan biaya provisi atau asuransi kredit.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai L hasil subbab ini menjadi input langsung untuk perhitungan rasio risiko LTV di subbab 6B.</p>

  </details>

  <details>
  <summary><h3>B. Rasio Loan-to-Value (LTV) dan dampaknya pada risiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai tingkat eksposur risiko kredit pemberi pinjaman menggunakan rasio LTV = L / V.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>LTV mengukur porsi harga aset yang dibiayai melalui utang.</li>
    <li>Semakin tinggi DP, semakin rendah LTV dan semakin besar bantalan ekuitas awal debitur.</li>
    <li>Bank sering menetapkan batas LTV maksimum (misalnya 80%) atau mengenakan premi risiko pada LTV tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LTV = L / V = 1 - d, dinyatakan dalam persentase (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi pokok pinjaman L dengan nilai pasar atau nilai taksiran (appraisal) terendah antara harga beli dan taksiran bank: LTV = L / min(V_beli, V_taksir).</p>
  <ul>
    <li>Tentukan nilai agunan yang diakui bank sebagai penyebut LTV.</li>
    <li>Bandingkan LTV debitur terhadap ambang kebijakan kredit (misalnya 80%).</li>
    <li>Catat potensi selisih DP wajib bila nilai taksiran lebih rendah daripada harga jual.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V = 200.000, pinjaman L = 180.000 menghasilkan LTV = 90%, sedangkan L = 160.000 menghasilkan LTV = 80%, dan L = 140.000 menurunkan LTV menjadi 70%.</p>
  <ul>
    <li>Sebuah properti dihargai 250.000 tetapi ditaksir bank 230.000; hitung DP minimum agar LTV ≤ 80%.</li>
    <li>Jelaskan mengapa LTV 95% rawan menimbulkan ekuitas negatif ketika harga aset turun 10%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas LTV awal pada t = 0; dinamika LTV berjalan mengikuti saldo amortisasi B_t dibahas lintas bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan ekuitas awal dengan tingkat risiko kredit sebelum mengukur penghematan bunga di 6C.</p>

  </details>

  <details>
  <summary><h3>C. Penghematan total bunga akibat menaikkan DP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur penurunan total beban bunga sepanjang tenor saat uang muka diperbesar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total bunga berubah proporsional terhadap pokok efektif L untuk nilai (n, i) tetap.</li>
    <li>Setiap tambahan DP sebesar ΔDP mengurangi total bunga sebesar ΔDP · (n / a_{n,i} - 1).</li>
    <li>Persentase penghematan bunga selalu sama dengan persentase penurunan pokok L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔI_tot = (L_1 - L_2) · (n / a_{n,i} - 1) = ΔDP · (n / a_{n,i} - 1) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor beban bunga per satuan pokok k = n / a_{n,i} - 1, lalu kalikan dengan kenaikan DP (ΔDP) untuk memperoleh penghematan total bunga tanpa membangun dua tabel penuh.</p>
  <ul>
    <li>Hitung a_{n,i} dengan ketelitian minimal enam desimal.</li>
    <li>Tentukan rasio beban bunga total terhadap pokok k = n / a_{n,i} - 1.</li>
    <li>Kalikan k dengan ΔDP dan silang periksa terhadap selisih (nR_1 - L_1) - (nR_2 - L_2).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V = 200.000, n = 10, i = 8%: DP 10% memberi total bunga 88.253,08, DP 20% memberi 78.447,18, dan DP 30% memberi 68.641,28. Menaikkan DP dari 20% ke 30% (ΔDP = 20.000) menghemat bunga 9.805,90.</p>
  <ul>
    <li>Verifikasi faktor k = 10 / a_{10, 0,08} - 1 ≈ 0,490295 dan kalikan dengan 20.000 untuk mencocokkan 9.805,90.</li>
    <li>Ulangi perhitungan penghematan untuk tenor 20 tahun dengan tingkat bunga tetap 8%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan suku bunga i tidak berubah saat DP dinaikkan; diskon bunga akibat LTV rendah dapat menambah penghematan riil.</p>

  <h4>Keterkaitan</h4>
  <p>Angka penghematan bunga menjadi pembanding langsung dengan biaya peluang dana darurat di subbab 6D.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan opsi DP tinggi vs simpanan darurat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan keuntungan penghematan bunga dari DP tinggi terhadap kebutuhan likuiditas dana darurat debitur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uang yang ditanam sebagai DP bersifat tidak likuid hingga aset dijual atau diagunkan ulang.</li>
    <li>Biaya peluang dana DP diukur dari selisih bunga pinjaman i terhadap imbal hasil bersih simpanan aman r_s.</li>
    <li>Jika i &gt; r_s, tambahan DP memberi keuntungan bunga positif tetapi mengurangi penyangga kas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai bersih biaya peluang tahunan per satuan tambahan DP: spread = i - r_s (setelah pajak bunga simpanan) (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tingkat bunga efektif pinjaman i dengan imbal hasil bersih tabungan darurat r_s, serta pastikan sisa kas setelah DP masih menutup minimal 3–6 bulan pengeluaran wajib.</p>
  <ul>
    <li>Tetapkan batas minimum dana darurat likuid yang tidak boleh diganggu.</li>
    <li>Hitung kelebihan kas yang tersedia untuk tambahan DP.</li>
    <li>Evaluasi spread (i - r_s) untuk menilai apakah pelunasan pokok awal unggul secara finansial.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan i = 8% dan deposito bersih r_s = 4%, menyisihkan tambahan DP 20.000 (di luar dana darurat) memberi keuntungan spread bersih 4% per tahun atau sekitar 800 per tahun pada saldo awal, dibanding menguras seluruh kas darurat.</p>
  <ul>
    <li>Jika r_s naik menjadi 6% setelah pajak sementara bunga pinjaman 8%, jelaskan apakah argumen menambah DP melemah.</li>
    <li>Susun kriteria keputusan sederhana untuk debitur dengan dana tunai 70.000 dan target dana darurat 30.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menilai profil risiko investasi bergejolak (saham/kripto); perbandingan dibatasi pada instrumen kas aman setara likuiditas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi kuantitatif di 6C dengan pertimbangan kehati-hatian arus kas sebelum audit biaya kepemilikan di 6E.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi total biaya kepemilikan (DP + n·R)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan merekonsiliasi total arus kas keluar debitur dari pembelian hingga pelunasan penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total biaya kepemilikan finansial adalah TCO = DP + n · R.</li>
    <li>Secara identitas akuntansi, TCO harus selalu sama dengan V + I_tot.</li>
    <li>Peningkatan DP memang menurunkan n·R, tetapi menaikkan DP; hanya selisih bunga yang berubah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TCO = DP + n · R = DP + L + I_tot = V + I_tot (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan DP dengan hasil kali tenor dan angsuran (n·R), kemudian bandingkan terhadap harga aset ditambah total bunga (V + I_tot) untuk memastikan tidak ada arus kas yang terlewat.</p>
  <ul>
    <li>Catat seluruh aliran keluar kas: DP pada t = 0 dan n cicilan R pada t = 1..n.</li>
    <li>Hitung selisih TCO − V untuk mengisolasi biaya pembiayaan murni.</li>
    <li>Pastikan kesetaraan TCO_1 − TCO_2 = I_tot,1 − I_tot,2 saat membandingkan dua skenario DP.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk V = 200.000, n = 10, i = 8%: pada DP 20%, TCO = 40.000 + 10 × 23.844,72 = 278.447,18; pada DP 30%, TCO = 60.000 + 10 × 20.864,13 = 268.641,28. Selisih TCO tepat sebesar 9.805,90.</p>
  <ul>
    <li>Tunjukkan secara aljabar bahwa menaikkan DP sebesar ΔDP selalu menurunkan TCO sebesar ΔI_tot, bukan sebesar ΔDP.</li>
    <li>Lanjutkan ke Bab 7 untuk menganalisis dampak penundaan pembayaran pokok (grace period).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>TCO di sini hanya mencakup komponen harga dan bunga kontrak, belum mencakup biaya perawatan aset atau pajak tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian Bab 6 dengan verifikasi neraca kas sebelum memasuki skema penundaan pembayaran pada Bab 7.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pinjaman dengan Masa Tenggang (Grace Period)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis penyesuaian skedul amortisasi akibat masa tenggang pokok, kapitalisasi bunga penuh, dan pembayaran parsial. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019)</a>.</p>

  <details>
  <summary><h3>A. Masa tenggang pokok (interest-only grace period)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung cicilan selama masa tenggang ketika debitur hanya membayar bunga berjalan tanpa menyicil pokok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selama g periode awal, pembayaran tiap periode sebesar R_t = L · i.</li>
    <li>Saldo pokok tetap konstan pada B_g = L karena tidak ada porsi pokok yang dibayar.</li>
    <li>Amortisasi penuh dimulai pada t = g + 1 menggunakan sisa tenor m = n - g.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_t = L · i untuk t = 1..g; R_t = L / a_{m,i} untuk t = g+1..n (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan garis waktu menjadi segmen bunga saja (1..g) dan segmen amortisasi (g+1..n), lalu hitung angsuran tetap pada segmen kedua menggunakan pokok awal L.</p>
  <ul>
    <li>Hitung bunga berkala L · i untuk setiap periode masa tenggang.</li>
    <li>Pastikan saldo akhir masa tenggang B_g tetap sama dengan L.</li>
    <li>Terapkan rumus R = L / a_{m,i} pada sisa m periode pelunasan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L = 100.000, i = 8%, masa tenggang bunga saja g = 2 tahun lalu amortisasi 5 tahun: pembayaran t = 1..2 adalah 8.000 per tahun; pembayaran t = 3..7 adalah R = 25.045,65. Total bunga = 16.000 + 25.228,23 = 41.228,23.</p>
  <ul>
    <li>Hitung total bunga bila masa tenggang diperpanjang dari 2 menjadi 3 tahun dengan segmen amortisasi tetap 5 tahun.</li>
    <li>Jelaskan mengapa beban bunga per tahun selama masa tenggang tidak pernah menurun.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penalti penundaan pokok atau penyesuaian suku bunga mengambang setelah masa tenggang berakhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur perbandingan terhadap masa tenggang penuh dengan kapitalisasi bunga di subbab 7B.</p>

  </details>

  <details>
  <summary><h3>B. Masa tenggang penuh dengan kapitalisasi bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lonjakan pokok dan cicilan baru ketika debitur tidak membayar apa pun selama masa tenggang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada masa tenggang penuh, R_t = 0 selama g periode awal.</li>
    <li>Bunga yang tidak dibayar ditambahkan ke pokok (kapitalisasi), sehingga saldo tumbuh majemuk.</li>
    <li>Pada akhir masa tenggang, pokok baru menjadi L* = L · (1 + i)^g.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L* = L(1 + i)^g dan angsuran pasca-tenggang R* = L* / a_{m,i} (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Akumulasikan pokok awal selama g periode menggunakan faktor (1 + i)^g, lalu hitung angsuran amortisasi penuh atas saldo L* selama m periode tersisa.</p>
  <ul>
    <li>Verifikasi apakah kontrak menggunakan bunga majemuk atau bunga sederhana selama masa tenggang.</li>
    <li>Hitung saldo terkapitalisasi L* = L(1 + i)^g tepat di t = g.</li>
    <li>Hitung R* = L* / a_{m,i} dan catat kenaikan cicilan dibanding masa tenggang pokok.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk L = 100.000, i = 8%, g = 2 tahun tanpa pembayaran: saldo membengkak menjadi L* = 116.640,00. Saat amortisasi 5 tahun dimulai, cicilan naik menjadi R* = 29.213,24 dan total bunga mencapai 46.066,20.</p>
  <ul>
    <li>Hitung berapa persen kenaikan cicilan R* dibanding R tanpa kapitalisasi.</li>
    <li>Ulangi perhitungan bila bunga dikapitalisasi pada i = 10% selama 2 tahun.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan tidak ada denda keterlambatan karena penundaan bersifat kontraktual sejak awal perjanjian.</p>

  <h4>Keterkaitan</h4>
  <p>Angka L* dan total bunga di sini langsung dibandingkan dengan opsi interest-only di subbab 7C.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan total bunga kedua jenis masa tenggang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi tambahan biaya bunga akibat kapitalisasi dibanding pembayaran bunga rutin selama masa tenggang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapitalisasi menimbulkan bunga atas bunga (compound interest on unpaid interest).</li>
    <li>Selisih total bunga berasal dari faktor (1 + i)^g - 1 yang diamortisasi selama m periode.</li>
    <li>Bagi arus kas jangka pendek, kapitalisasi meringankan kas awal tetapi membebani sisa tenor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔI_tot = (L* - L) · (m / a_{m,i}) - g · L · i = m · (R* - R_std) - g · L · i (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih total kas keluar dari kedua skema, lalu uraikan apakah tambahan biaya tersebut sepadan dengan penghematan likuiditas sebesar g · L · i di tahun awal.</p>
  <ul>
    <li>Susun total pembayaran untuk skema interest-only dan skema kapitalisasi.</li>
    <li>Kurangkan pokok awal L dari masing-masing total pembayaran.</li>
    <li>Hitung selisih absolut dan selisih relatifnya dalam persen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh L = 100.000, i = 8%, g = 2, m = 5: total bunga interest-only adalah 41.228,23, sedangkan kapitalisasi penuh menghasilkan 46.066,20. Selisih tambahan beban bunga akibat kapitalisasi adalah 4.837,98.</p>
  <ul>
    <li>Jelaskan mengapa selisih tersebut tepat sama dengan bunga majemuk atas pembayaran bunga yang tertunda di t = 1 dan t = 2.</li>
    <li>Tentukan nilai sekarang (PV) kedua skema pada i = 8% untuk membuktikan keduanya tetap ekuivalen secara nilai waktu uang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi dilakukan dari sisi biaya bunga nominal; keuntungan likuiditas bisnis selama masa tenggang dianalisis secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan pemilihan segmen skedul yang akan dirakit pada tabel amortisasi subbab 7D.</p>

  </details>

  <details>
  <summary><h3>D. Menyesuaikan tabel amortisasi dengan segmen masa tenggang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel amortisasi kontinu lima kolom yang menggabungkan baris masa tenggang dan baris amortisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom pembayaran R_t, bunga I_t, pokok P_t, dan saldo akhir B_t tetap berlaku sama.</li>
    <li>Pada masa tenggang penuh, kolom P_t bernilai negatif karena bunga ditambahkan ke saldo.</li>
    <li>Baris terakhir B_n tetap wajib berakhir pada 0,00.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_t = B_{t-1}(1 + i) - R_t berlaku seragam untuk semua t, termasuk ketika R_t = 0 (negatif amortisasi) (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun tabel t = 1..g dengan aturan R_t yang sesuai kontrak, teruskan saldo B_g sebagai saldo pembuka baris g + 1, lalu selesaikan m baris amortisasi tersisa hingga B_n = 0.</p>
  <ul>
    <li>Beri label jelas pada baris g sebagai titik transisi segmen masa tenggang ke amortisasi.</li>
    <li>Biarkan kolom pokok P_t bertanda minus saat terjadi kapitalisasi agar identitas B_t = B_{t-1} - P_t tetap konsisten.</li>
    <li>Audit total ΣP_t agar tetap sama dengan pokok awal L = 100.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada skema kapitalisasi (L = 100.000, i = 8%, g = 2): baris 1 mencatat R = 0, I = 8.000, P = -8.000, B_1 = 108.000; baris 2 mencatat R = 0, I = 8.640, P = -8.640, B_2 = 116.640,00; baris 3..7 melunasi 116.640,00 dengan R = 29.213,24.</p>
  <ul>
    <li>Lengkapi baris ke-3 tabel di atas (bunga, pokok, dan saldo akhir B_3).</li>
    <li>Periksa bahwa ΣP_t untuk baris 1..7 sama dengan 100.000,00.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas penyusunan hanya pada skema dua segmen sederhana dengan satu tingkat suku bunga konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pokok negatif P_t &lt; 0 pada tabel ini membuka pemahaman untuk pembayaran parsial di subbab 7E.</p>

  </details>

  <details>
  <summary><h3>E. Masa tenggang parsial (pembayaran di bawah bunga berjalan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung saldo setelah masa tenggang ketika debitur membayar cicilan tetap R_p yang lebih kecil daripada bunga L·i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Amortisasi negatif parsial terjadi bila 0 &lt; R_p &lt; L · i.</li>
    <li>Pertumbuhan saldo tidak secepat kapitalisasi penuh, namun saldo tetap melebihi L.</li>
    <li>Rumus retrospektif berlaku langsung untuk mencari B_g.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_g = L(1 + i)^g - R_p · s_{g,i} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode retrospektif pada akhir masa tenggang untuk menghitung saldo B_g, kemudian hitung angsuran normal R_baru = B_g / a_{m,i} untuk sisa m periode.</p>
  <ul>
    <li>Pastikan kondisi 0 &lt; R_p &lt; L · i agar analisis tidak tertukar dengan amortisasi normal.</li>
    <li>Hitung saldo akhir tenggang B_g dengan s_{g,i}.</li>
    <li>Terapkan rumus anuitas standar pada sisa tenor m untuk melunasi B_g.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 8%, g = 2 dengan pembayaran parsial R_p = 5.000/tahun: saldo akhir tahun ke-2 menjadi B_2 = 106.240,00. Cicilan pada 5 tahun berikutnya naik ke 26.608,49, dengan total bunga keseluruhan 43.042,47.</p>
  <ul>
    <li>Buktikan bahwa nilai total bunga parsial berada tepat di antara skema interest-only dan kapitalisasi penuh.</li>
    <li>Hitung berapa minimal R_p agar saldo B_2 tidak melampaui 100.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan ketentuan regulator tentang batas maksimal amortisasi negatif pada kredit konsumtif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menyiapkan dasar peralihan ke intervensi pelunasan pokok tambahan pada Bab 8.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pembayaran Tambahan (Extra Principal Payment)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menganalisis strategi percepatan pelunasan melalui setoran pokok ekstra tunggal maupun rutin. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Efek setoran pokok ekstra tunggal E di t = k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung saldo pinjaman tepat setelah debitur menyetor pembayaran ekstra E bersamaan dengan angsuran ke-k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Seluruh setoran ekstra E yang bebas penalti langsung memotong sisa pokok B_k.</li>
    <li>Saldo efektif baru menjadi B_k* = B_k - E.</li>
    <li>Setoran ekstra mengurangi dasar perhitungan bunga untuk seluruh periode k+1 hingga akhir tenor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_k* = B_k - E, dengan syarat E positif dan tidak melebihi B_k (Rujukan: Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung saldo reguler B_k segera sesudah cicilan ke-k, lalu kurangkan E secara langsung tanpa membebankan bunga tambahan atas E.</p>
  <ul>
    <li>Pastikan dalam perjanjian kredit bahwa E dialokasikan ke pokok, bukan ditahan sebagai cicilan dimuka.</li>
    <li>Cek potensi biaya penalti pelunasan dipercepat sebelum menyetor E.</li>
    <li>Catat B_k* sebagai titik awal perhitungan ulang tenor atau cicilan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 8%, n = 10 tahun (R = 14.902,95), saldo reguler setelah cicilan ke-3 adalah B_3 = 77.590,27. Setoran ekstra E = 20.000 menurunkan saldo menjadi B_3* = 57.590,27.</p>
  <ul>
    <li>Jika E = 15.000 dilakukan pada t = 3, hitung B_3* yang baru.</li>
    <li>Jelaskan perbedaan akuntansi antara memotong pokok B_k vs menaruh dana pada akun penampungan cicilan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tidak ada denda pelunasan sebagian (prepayment penalty).</p>

  <h4>Keterkaitan</h4>
  <p>Saldo B_k* menjadi titik bercabang antara dua pilihan pasca-setoran: memperpendek tenor (8B) atau mengecilkan cicilan (8C).</p>

  </details>

  <details>
  <summary><h3>B. Opsi 1: cicilan tetap, tenor memendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisa tenor baru ketika debitur mempertahankan besar cicilan R setelah menyetor pokok ekstra E.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mempertahankan R setelah saldo turun ke B_k* akan mempercepat pelunasan.</li>
    <li>Jumlah sisa periode baru m* umumnya bukan bilangan bulat sehingga pembayaran terakhir berupa drop payment.</li>
    <li>Opsi ini memberi penghematan total bunga terbesar dibanding opsi cicilan mengecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m* = -ln(1 - B_k* · i / R) / ln(1 + i) (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan saldo baru B_k*, tingkat bunga i, dan cicilan lama R ke rumus logaritma tenor, lalu bulatkan ke atas bila menghitung jumlah periode sampai drop payment.</p>
  <ul>
    <li>Pastikan kondisi B_k* · i &lt; R terpenuhi agar argumen logaritma positif.</li>
    <li>Hitung m* dalam satuan periode pembayaran.</li>
    <li>Tentukan sisa bulan yang terpangkas dibanding sisa tenor semula (n - k).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan contoh 8A (B_3* = 57.590,27, R = 14.902,95, i = 8%): sisa tenor turun dari 7 tahun menjadi m* = 4,81 tahun, atau memendek sekitar 2,19 tahun.</p>
  <ul>
    <li>Hitung besarnya drop payment pada akhir tahun ke-8 setelah 4 kali cicilan penuh R pasca-intervensi.</li>
    <li>Bandingkan kecepatan pelunasan jika E dinaikkan menjadi 25.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi bank mengizinkan pemotongan tenor otomatis tanpa biaya administrasi revisi kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil penghematan tenor ini dibandingkan langsung dengan strategi cicilan mengecil (recasting) pada subbab 8C.</p>

  </details>

  <details>
  <summary><h3>C. Opsi 2: tenor tetap, cicilan mengecil (recasting)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ulang angsuran tetap baru R_baru ketika sisa tenor (n - k) dipertahankan tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Recasting menyebarkan manfaat penurunan saldo B_k* ke sisa (n - k) periode.</li>
    <li>Cicilan bulanan/tahunan turun, sehingga memberi ruang arus kas lebih lega.</li>
    <li>Penghematan total bunga tetap signifikan tetapi lebih kecil dibanding Opsi 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_baru = B_k* / a_{n-k, i} (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi saldo baru B_k* dengan faktor nilai sekarang anuitas sisa tenor a_{n-k, i} untuk mendapatkan angsuran revisi R_baru.</p>
  <ul>
    <li>Hitung a_{n-k, i} tepat untuk sisa periode yang tidak diubah.</li>
    <li>Tentukan penurunan cicilan per periode ΔR = R - R_baru.</li>
    <li>Hitung total bunga baru: k·R + E + (n-k)·R_baru - L.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada B_3* = 57.590,27, sisa 7 tahun, dan i = 8%, recasting menurunkan cicilan dari 14.902,95 menjadi R_baru = 11.061,50 (turun 3.841,45/tahun). Total bunga turun dari 49.029,49 menjadi 42.139,35, hemat 6.890,14.</p>
  <ul>
    <li>Buktikan bahwa ΔR tepat sama dengan E / a_{7, 0,08}.</li>
    <li>Jelaskan situasi keuangan keluarga mana yang lebih cocok memilih recasting daripada memperpendek tenor.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya tetap recasting yang kadang dikenakan bank komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pilihan intervensi tunggal sebelum membahas kebiasaan setoran rutin pada subbab 8D.</p>

  </details>

  <details>
  <summary><h3>D. Menambah setoran ekstra rutin ΔR setiap bulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan dampak penambahan cicilan tetap ΔR di atas angsuran wajib R sejak awal atau periode tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total pembayaran per periode menjadi R' = R + ΔR.</li>
    <li>Setiap tambahan ΔR secara otomatis mengurangi saldo dan menaikkan porsi pokok pada periode berikutnya.</li>
    <li>Makin besar ΔR, makin curam penurunan sisa tenor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>n' = -ln(1 - L · i / (R + ΔR)) / ln(1 + i) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan setoran ekstra rutin ΔR ke cicilan kontrak R, lalu gunakan rumus tenor logaritmik untuk mendapatkan lama pelunasan baru n' dan penghematan bunga.</p>
  <ul>
    <li>Hitung R' = R + ΔR dan pastikan ΔR tidak mengganggu kebutuhan likuiditas rutin.</li>
    <li>Gunakan rumus tenor n' untuk mengetahui jumlah periode baru.</li>
    <li>Bandingkan total pembayaran n' · R' terhadap n · R untuk mengukur bunga yang dihemat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 8%, n = 10 (R = 14.902,95), menambah ΔR = 2.000 setiap tahun (R' = 16.902,95) memangkas tenor menjadi 8,33 tahun — lebih cepat hampir 2 tahun.</p>
  <ul>
    <li>Hitung penghematan total bunga dari skema R' = R + 2.000 di atas.</li>
    <li>Apa yang terjadi bila setoran ekstra setara satu cicilan ekstra per tahun dibagi rata ke 12 bulan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan variasi nominal bunga atau perubahan ΔR di tengah tenor.</p>

  <h4>Keterkaitan</h4>
  <p>Efek waktu dari setoran ekstra tersebut dipertajam melalui perbandingan awal vs akhir tenor di subbab 8E.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan setoran ekstra di awal vs akhir tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa setoran ekstra E yang sama menghasilkan penghematan bunga jauh lebih besar di awal tenor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu rupiah ekstra pada periode k menghindari bunga majemuk selama (n - k) periode tersisa.</li>
    <li>Bunga yang dihindari tumbuh eksponensial sebesar E[(1 + i)^{n-k} - 1] pada opsi tahan tenor atau sebanding nilai waktu sisa tenor.</li>
    <li>Menunda setoran ekstra berarti membayar bunga atas saldo yang seharusnya sudah hilang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan akumulasi kasar bila ditahan hingga t = n: Δ = E · [(1 + i)^{n-k} - 1] (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan faktor (1 + i)^{n-k} - 1 pada dua titik waktu intervensi k_awal dan k_akhir untuk memvisualisasikan daya ungkit waktu.</p>
  <ul>
    <li>Tentukan sisa periode (n - k) untuk masing-masing skenario waktu.</li>
    <li>Hitung faktor penghematan (1 + i)^{n-k} - 1.</li>
    <li>Simpulkan kapan waktu optimal menempatkan surplus kas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk E = 20.000 pada tenor 10 tahun dan i = 8%: jika disetor di t = 1 (sisa 9 tahun), nilai hindaran bunganya sekitar 19.980,09; jika baru disetor di t = 8 (sisa 2 tahun), nilainya hanya 3.328,00.</p>
  <ul>
    <li>Hitung rasio penghematan waktu t = 1 dibanding t = 8.</li>
    <li>Mengapa dalam praktik kredit properti, tambahan pokok 5 tahun pertama sangat menentukan total biaya kredit?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis mengabaikan biaya peluang investasi alternatif atas dana E sebelum disetorkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mengantarkan pembahasan ke biaya tersembunyi di muka pada Bab 9.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Biaya Provisi dan Administrasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penghitungan dana bersih diterima dan suku bunga efektif riil akibat biaya provisi serta administrasi. Rujukan: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Dana bersih diterima (net proceeds) vs pokok kontrak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan antara pokok kontrak L yang menjadi dasar cicilan dan kas bersih yang benar-benar diterima debitur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya provisi dipotong di muka (upfront fee) dari plafon pinjaman saat pencairan.</li>
    <li>Cicilan R tetap dihitung menggunakan pokok kontrak kotor L.</li>
    <li>Akibat pemotongan ini, debitur membayar bunga atas uang yang tidak pernah diterimanya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NP = L - F = L(1 - f), dengan NP net proceeds, F biaya provisi nominal, dan f persentase provisi (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan seluruh biaya awal wajib (provisi, administrasi pencairan, biaya appraisal yang dipotong) dari pokok kontrak L untuk menentukan dana bersih NP.</p>
  <ul>
    <li>Daftarkan setiap komponen potongan pencairan yang bersifat wajib.</li>
    <li>Hitung dana bersih NP = L - F.</li>
    <li>Pertahankan L (bukan NP) saat menghitung cicilan R = L / a_{n,i}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L = 100.000 dengan biaya provisi 3% (F = 3.000) hanya memberikan dana bersih NP = 97.000 kepada debitur, sementara cicilan 5 tahun pada bunga 10% tetap dihitung atas dasar 100.000.</p>
  <ul>
    <li>Jika selain provisi 2% ada biaya administrasi tetap 1.500 yang dipotong langsung, hitung NP dari plafon 100.000.</li>
    <li>Jelaskan apakah uang muka (DP) termasuk biaya provisi atau bukan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya opsional yang dapat dibayar terpisah atau dihindari oleh debitur.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai NP menjadi ruas kiri persamaan nilai untuk mencari bunga efektif riil di subbab 9B.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung bunga efektif riil termasuk provisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan suku bunga efektif riil i_eff (internal rate of return dari arus kas debitur) setelah memperhitungkan provisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga efektif riil selalu lebih tinggi daripada bunga kontrak i apabila F &gt; 0.</li>
    <li>Tidak ada rumus tertutup aljabar untuk i_eff pada n &gt; 2; nilai dicari secara numerik (bisection/Newton/fungsi RATE).</li>
    <li>i_eff menyamakan nilai sekarang seluruh cicilan R dengan dana bersih NP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NP = R · a_{n, i_eff} = (L / a_{n,i}) · a_{n, i_eff} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan nilai f(r) = R · a_{n,r} - NP = 0, lalu lakukan interpolasi linear atau iterasi numerik hingga menemukan r = i_eff.</p>
  <ul>
    <li>Hitung cicilan kontrak R menggunakan L dan i kontrak.</li>
    <li>Uji dua tebakan bunga r_1 &gt; i dan r_2 &gt; r_1 untuk mengurung nilai NP.</li>
    <li>Selesaikan dengan metode bagi dua (bisection) atau fungsi spreadsheet RATE(n, -R, NP).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 10%, n = 5, provisi 3% (NP = 97.000): cicilan R = 26.379,75. Penyelesaian numerik 97.000 = 26.379,75 · a_{5, i_eff} menghasilkan bunga efektif riil i_eff = 11,20% per tahun.</p>
  <ul>
    <li>Verifikasi hasil i_eff dengan menghitung nilai sekarang cicilan 5 tahun pada suku bunga tersebut.</li>
    <li>Jika provisi naik menjadi 5%, periksa apakah kenaikan i_eff bersifat proporsional atau lebih curam.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan seluruh cicilan dibayar tepat waktu sampai lunas tanpa pelunasan dipercepat.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini menjelaskan fenomena beratnya beban provisi pada tenor pendek di subbab 9C.</p>

  </details>

  <details>
  <summary><h3>C. Dampak provisi lebih berat pada pinjaman tenor pendek</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa biaya provisi tetap F melonjakkan bunga efektif jauh lebih tajam pada pinjaman jangka pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada tenor pendek, biaya F diamortisasi dalam lebih sedikit periode pembayaran.</li>
    <li>Pendekatan kasar tambahan bunga tahunan mendekati F / (L · n_rata-rata).</li>
    <li>Untuk tenor 1–2 tahun, provisi 3% dapat mengerek bunga efektif hingga lebih dari 200 bps.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih bunga efektif Δi = i_eff - i meningkat tajam saat n → 1 untuk f konstan (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai i_eff untuk persentase provisi f yang sama pada dua tenor berbeda (misalnya 2 tahun vs 5 tahun) guna memetakan sensitivitas biaya awal.</p>
  <ul>
    <li>Hitung R dan i_eff untuk tenor pendek n_1.</li>
    <li>Hitung R dan i_eff untuk tenor panjang n_2 dengan provisi f yang sama.</li>
    <li>Bandingkan selisih (i_eff - i) pada kedua kasus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Masih dengan L = 100.000, i = 10%, dan provisi 3% (NP = 97.000): pada tenor 5 tahun, i_eff = 11,20% (+1,20%); pada tenor 2 tahun, cicilan R = 57.619,05 dan i_eff melonjak ke 12,30% (+2,30%).</p>
  <ul>
    <li>Hitung i_eff untuk tenor 1 tahun dengan bunga kontrak 10% dan provisi 3%.</li>
    <li>Mengapa kredit modal kerja berputar 6–12 bulan wajib menyoroti provisi dibanding bunga nominal?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan keringanan pajak atas biaya provisi pada laporan keuangan perusahaan.</p>

  <h4>Keterkaitan</h4>
  <p>Prinsip ini menjadi aturan utama saat membandingkan tawaran dua bank di subbab 9D.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan dua bank dengan kombinasi bunga &amp; provisi berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan penawaran kredit termurah secara objektif menggunakan tolok ukur tunggal i_eff.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga kontrak lebih rendah belum tentu lebih murah jika provisinya jauh lebih tinggi.</li>
    <li>Perbandingan hanya adil bila kedua penawaran diubah ke satuan bunga efektif riil pada tenor dan dana bersih setara.</li>
    <li>Untuk menilai biaya nominal, bandingkan total arus kas bersih (n·R - NP).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih tawaran dengan nilai i_eff terkecil ketika plafon dan tenor setara (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R dan NP untuk masing-masing bank, selesaikan i_eff masing-masing menggunakan fungsi RATE, lalu urutkan penawaran dari biaya efektif terendah.</p>
  <ul>
    <li>Catat bunga kontrak, persentase provisi, dan tenor kedua penawaran.</li>
    <li>Hitung dana bersih NP dan angsuran R untuk Bank A dan Bank B.</li>
    <li>Hitung i_eff kedua bank untuk menghindari jebakan angka bunga pemasaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tenor 4 tahun, L = 100.000: Bank A (9,5%, provisi 3%, R = 31.206,30) menghasilkan i_eff = 10,91%. Bank B (10,2%, provisi 0,5%, R = 31.683,77) menghasilkan i_eff = 10,43%. Meski bunga Bank B tampak lebih tinggi 0,7%, Bank B lebih murah secara riil!</p>
  <ul>
    <li>Hitung selisih total kas bersih (4R - NP) antara Bank A dan Bank B.</li>
    <li>Berapa persen maksimum provisi Bank A agar kedua penawaran menjadi impas?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan mengasumsikan fleksibilitas pelunasan dipercepat kedua bank sama.</p>

  <h4>Keterkaitan</h4>
  <p>Pengembangan model serupa untuk biaya admin yang dipungut setiap bulan dibahas di subbab 9E.</p>

  </details>

  <details>
  <summary><h3>E. Memasukkan biaya asuransi atau admin berkala tiap cicilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan biaya rutin per periode c ke dalam perhitungan suku bunga efektif riil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya administrasi bulanan atau premi asuransi kredit berkala berfungsi identik dengan tambahan angsuran.</li>
    <li>Arus kas keluar debitur tiap periode menjadi R_tot = R + c.</li>
    <li>Menyertakan c bersama provisi awal menghasilkan indikator biaya kredit paling lengkap (all-in effective rate).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NP = (R + c) · a_{n, i_all-in} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan biaya berkala c ke angsuran pokok-bunga R, lalu selesaikan suku bunga i_all-in yang menyamakan nilai sekarang arus kas keluar total dengan dana bersih NP.</p>
  <ul>
    <li>Pisahkan biaya berkala wajib (admin, asuransi kredit wajib) dari premi proteksi sukarela.</li>
    <li>Hitung total arus kas keluar per periode R_tot = R + c.</li>
    <li>Selesaikan persamaan NP = R_tot · a_{n, i_all-in} secara numerik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 9B (L = 100.000, i = 10%, n = 5, NP = 97.000, R = 26.379,75), tambahan biaya admin tahunan c = 1.500 menaikkan beban ke 27.879,75/tahun dan mendorong bunga efektif total menjadi 13,45%.</p>
  <ul>
    <li>Hitung kenaikan poin persentase (bps) akibat biaya admin 1.500 per tahun tersebut.</li>
    <li>Susun ringkasan tiga lapis bunga: bunga kontrak, i_eff provisi, dan i_all-in dengan admin.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Premi asuransi jiwa/kebakaran yang memberi nilai perlindungan riil dipisah bila ingin mengukur biaya murni pendanaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; selanjutnya Bab 10 membahas struktur pembayaran penutup non-seragam (drop &amp; balloon payment).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pelunasan Akhir Drop dan Balloon Payment</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan pembayaran penutup lebih kecil (drop payment) dan lebih besar (balloon payment) beserta strategi penyiapan dananya. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019)</a>.</p>

  <details>
  <summary><h3>A. Pengertian drop payment (pembayaran penutup lebih kecil)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pembayaran terakhir D &lt; R ketika cicilan tetap R sedikit melebihi jumlah yang dibutuhkan untuk tenor bulat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketika n hasil perhitungan logaritma bukan bilangan bulat (misal n = k + f), pembayaran k kali sebesar R menyisakan saldo kecil.</li>
    <li>Drop payment dibayar tepat satu periode setelah cicilan penuh terakhir (di t = k + 1).</li>
    <li>Besarnya drop payment selalu lebih kecil daripada cicilan reguler R.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D = B_k · (1 + i) = [L(1 + i)^k - R · s_{k,i}] · (1 + i), dengan D positif dan lebih kecil daripada R (Rujukan: Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil k = floor(n_eksak) sebagai jumlah cicilan penuh, hitung saldo B_k sesudah cicilan ke-k, lalu akrual satu periode bunga untuk memperoleh drop payment D di t = k + 1.</p>
  <ul>
    <li>Hitung n_eksak = -ln(1 - Li/R) / ln(1+i).</li>
    <li>Gunakan bilangan bulat bawah k = ⌊n_eksak⌋ untuk cicilan penuh.</li>
    <li>Hitung D = B_k · (1 + i) dan pastikan D &lt; R.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L = 100.000, i = 8%, cicilan tetap R = 20.000 memberi n_eksak = 6,64 tahun. Setelah k = 6 pembayaran penuh 20.000, debitur menutup pinjaman di tahun ke-7 dengan drop payment D = 12.926,36.</p>
  <ul>
    <li>Verifikasi bahwa nilai sekarang 6 cicilan 20.000 ditambah PV(D) pada i = 8% sama dengan 100.000.</li>
    <li>Jika R dinaikkan menjadi 22.000, hitung nilai k dan D yang baru.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas pembayaran penutup hanya satu periode setelah cicilan reguler terakhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan simetris dari pembayaran penutup besar (balloon payment) yang dibahas di subbab 10B.</p>

  </details>

  <details>
  <summary><h3>B. Pengertian balloon payment (pembayaran penutup lebih besar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pembayaran penutup besar B &gt; R ketika sisa saldo yang tersisa digabungkan pada periode ke-k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Balloon payment muncul bila debitur ingin menutup pinjaman lebih cepat atau kontrak membatasi cicilan rutin rendah.</li>
    <li>Dalam konvensi standar (Broverman), balloon dibayar bersamaan dengan cicilan terakhir di t = k (total bayar = R + B) atau sebagai pembayaran tunggal lebih besar di t = k+1.</li>
    <li>Nilai balloon selalu lebih besar daripada R.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_total(t=k+1) = [L(1 + i)^k - R · s_{k,i}] · (1 + i), dengan B_total &gt; R (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode retrospektif pada t = k untuk mencari sisa pokok setelah k kali cicilan R, lalu bawa ke tanggal jatuh tempo balloon.</p>
  <ul>
    <li>Tetapkan secara tegas tanggal jatuh tempo balloon (t = k atau t = k + 1).</li>
    <li>Hitung akumulasi pokok L(1 + i)^k dikurangi nilai masa depan cicilan R · s_{k,i}.</li>
    <li>Pastikan konvensi tidak menggandakan cicilan R jika balloon sudah mencakup angsuran terakhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh L = 100.000, i = 8%, R = 20.000, bila debitur hanya melakukan 5 kali cicilan reguler lalu melunasi seluruh sisa pokok bersama bunganya di t = 6, nilai balloon tunggal adalah 31.968,85.</p>
  <ul>
    <li>Bandingkan besar balloon bila pelunasan dilakukan di t = 5 tepat bersamaan dengan cicilan ke-5.</li>
    <li>Jelaskan mengapa balloon payment sering digunakan dalam kredit properti komersial atau pembiayaan kendaraan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan risiko gagal bayar refinancing pada saat jatuh tempo balloon.</p>

  <h4>Keterkaitan</h4>
  <p>Bila nilai balloon ditetapkan di depan dalam kontrak, besar angsuran rutin R dihitung dengan metode di subbab 10C.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan nilai R bila balloon B sudah ditetapkan di kontrak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan besar angsuran reguler R jika plafon L, tenor n, bunga i, dan nilai balloon B di t = n telah disepakati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai sekarang seluruh pembayaran (n cicilan R ditambah 1 balloon B) harus sama dengan L.</li>
    <li>Dengan memindahkan PV(B) ke ruas kiri, bagian pokok yang diamortisasi oleh R adalah L - B · v^n.</li>
    <li>Semakin besar B yang disepakati, semakin ringan cicilan rutin R.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L = R · a_{n,i} + B · v^n  ⇒  R = (L - B · v^n) / a_{n,i} (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diskontokan balloon B ke t = 0 menjadi B · v^n, kurangkan dari pokok pinjaman L, lalu bagi sisanya dengan a_{n,i} untuk mendapatkan R.</p>
  <ul>
    <li>Pastikan B dibayar sebagai tambahan di luar angsuran ke-n (atau sesuaikan eksponen bila menggantikan R ke-n).</li>
    <li>Hitung PV(B) = B(1 + i)^{-n}.</li>
    <li>Selesaikan R = (L - PV(B)) / a_{n,i}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L = 100.000, i = 8%, n = 5 tahun dengan balloon tambahan B = 40.000 di t = 5: PV(B) = 27.223,33, sehingga pokok teramortisasi = 72.776,67 dan cicilan rutin R = 18.227,39.</p>
  <ul>
    <li>Verifikasi dengan skedul 5 baris bahwa saldo tepat sebelum pembayaran balloon di t = 5 sama dengan 40.000,00.</li>
    <li>Hitung R bila B diperbesar menjadi 60.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan balloon B bersifat tetap tanpa opsi perpanjangan kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Angsuran R hasil subbab ini digunakan untuk menghitung selisih total bunga di subbab 10D.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung selisih total bunga skema balloon vs amortisasi penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan total beban bunga antara skema balloon payment dan amortisasi penuh pada plafon serta tenor sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena pokok dilunasi lebih lambat pada skema balloon, saldo rata-rata B_t lebih tinggi.</li>
    <li>Total bunga skema balloon selalu melebihi total bunga amortisasi penuh.</li>
    <li>Cicilan bulanan ringan dibayar dengan harga total bunga lebih besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_tot,balloon = n · R_bal + B - L; I_tot,standar = n · R_std - L (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan total pembayaran amortisasi penuh dari total pembayaran skema balloon untuk mengisolasi biaya tambahan bunga murni.</p>
  <ul>
    <li>Hitung I_tot untuk kedua skema menggunakan pokok L yang identik.</li>
    <li>Catat selisih absolut ΔI = I_tot,balloon - I_tot,standar.</li>
    <li>Evaluasi apakah penurunan cicilan rutin sebanding dengan kenaikan total bunga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 8%, n = 5 tahun: amortisasi penuh membebankan total bunga 25.228,23, sedangkan skema balloon B = 40.000 membebankan total bunga 31.136,94 — lebih mahal 5.908,71.</p>
  <ul>
    <li>Jelaskan hubungan antara selisih bunga tersebut dengan bunga 8% atas porsi pokok yang tertahan selama 5 tahun.</li>
    <li>Tentukan nilai PV kedua skema pada i = 8% sebagai uji konsistensi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan keuntungan investasi atau arus kas usaha dari selisih cicilan rutin.</p>

  <h4>Keterkaitan</h4>
  <p>Membawa kebutuhan perencanaan pelunasan nilai B melalui dana cadangan di subbab 10E.</p>

  </details>

  <details>
  <summary><h3>E. Strategi menyiapkan dana pelunasan balloon payment</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tabungan berkala (sinking fund) untuk menghindari tekanan likuiditas saat balloon B jatuh tempo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyiapkan dana B secara bertahap mencegah gagal bayar atau refinancing terpaksa di suku bunga tinggi.</li>
    <li>Setoran sinking fund D dihitung pada tingkat imbal hasil simpanan s (biasanya s &lt; i).</li>
    <li>Kombinasi cicilan R_bal + D memastikan debitur mandiri tanpa perlu mencari utang baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D = B / s_{n, s}, dengan s tingkat bunga simpanan bersih (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor nilai masa depan anuitas s_{n,s} untuk membagi target balloon B menjadi setoran tahunan/bulanan teratur.</p>
  <ul>
    <li>Tetapkan imbal hasil bersih instrumen likuid aman (deposito/obligasi pendek) sebagai s.</li>
    <li>Hitung setoran rutin D = B / s_{n,s}.</li>
    <li>Bandingkan total beban kas tahunan R_bal + D terhadap angsuran amortisasi penuh R_std.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menyiapkan balloon B = 40.000 di akhir tahun ke-5 pada tabungan berbunga s = 5%, debitur perlu menyetor D = 7.238,99 per tahun. Total kas keluar tahunan menjadi 18.227,39 + 7.238,99 = 25.466,38.</p>
  <ul>
    <li>Bandingkan angka total kas tahunan tersebut terhadap angsuran amortisasi penuh {fmt(pmt(100000, 5, 0.08))}.</li>
    <li>Mengapa amortisasi penuh biasanya lebih murah daripada skema balloon + sinking fund bila s &lt; i?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan risiko inflasi biaya transaksi refinancing apabila debitur memilih opsi menggulirkan utang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; selanjutnya Bab 11 membahas opsi pelunasan pinjaman lama lewat peralihan (refinancing).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Refinancing dan Peralihan Pinjaman</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun analisis keputusan peralihan pinjaman (refinancing) dari bunga lama ke bunga baru beserta titik impas biaya. Rujukan: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Menghitung sisa saldo pelunasan pinjaman lama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pokok tepat B_k yang harus dilunasi ke pemberi pinjaman lama saat refinancing dilakukan di t = k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai pelunasan awal (payoff amount) didasarkan pada sisa pokok B_k, bukan jumlah nominal sisa cicilan.</li>
    <li>Penalti pelunasan awal (bila ada) dan biaya pencairan baru dimasukkan sebagai biaya refinancing C.</li>
    <li>Sisa tenor pinjaman baru biasanya disesuaikan sama dengan (n - k) agar perbandingan adil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_k = R_lama · a_{n-k, i_lama} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus prospektif untuk menghitung B_k, lalu tambahkan biaya penutupan dan provisi bank baru ke dalam total biaya transaksi C.</p>
  <ul>
    <li>Pastikan tanggal pelaksanaan refinancing bertepatan dengan tanggal pembayaran cicilan (atau tambahkan bunga berjalan).</li>
    <li>Hitung B_k dengan teliti menggunakan suku bunga efektif lama.</li>
    <li>Catat seluruh biaya C secara terpisah dari pokok B_k.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman lama L = 500.000, bunga nominal 12%/tahun (i_b = 1%/bulan), tenor 120 bulan (R_lama = 7.173,55). Pada bulan ke-36 (sisa 84 bulan), saldo pelunasan adalah B_36 = 406.370,36.</p>
  <ul>
    <li>Hitung selisih antara total sisa cicilan nominal (84 × R_lama) dan saldo pelunasan B_36.</li>
    <li>Apa dampaknya bila biaya refinancing 12.000 ikut dibiayai ke dalam plafon pinjaman baru?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan bunga harian berjalan (per-diem interest) bila refinancing dilakukan di tengah bulan.</p>

  <h4>Keterkaitan</h4>
  <p>Saldo B_36 menjadi pokok awal untuk menghitung cicilan baru di subbab 11B.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung cicilan baru dan penghematan per periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan angsuran baru R_baru pada suku bunga lebih rendah dan mengisolasi penghematan kas per periode ΔR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyamakan sisa tenor m = n - k memastikan penurunan cicilan berasal murni dari turunnya bunga, bukan pemanjangan tenor.</li>
    <li>Penghematan arus kas tiap periode adalah ΔR = R_lama - R_baru.</li>
    <li>Bila bank baru memperpanjang tenor, evaluasi wajib dilakukan dengan NPV (subbab 11D).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_baru = B_k / a_{m, i_baru};  ΔR = R_lama - R_baru (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R_baru atas saldo B_k menggunakan sisa tenor m dan bunga baru i_baru, lalu hitung selisihnya terhadap R_lama.</p>
  <ul>
    <li>Tetapkan m = n - k sebagai tenor pembanding baku.</li>
    <li>Hitung R_baru = B_k / a_{m, i_baru}.</li>
    <li>Catat ΔR = R_lama - R_baru sebagai penghematan bulanan/tahunan kotor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan contoh 11A (B_36 = 406.370,36, m = 84 bulan), jika bunga turun menjadi 9% nominal/tahun (0,75%/bulan), cicilan baru menjadi R_baru = 6.538,12. Penghematan kas per bulan adalah ΔR = 635,42.</p>
  <ul>
    <li>Hitung total penghematan kotor selama 84 bulan tersisa sebelum dikurangi biaya transaksi.</li>
    <li>Berapa cicilan baru bila bank baru hanya menawarkan bunga 10,5%/tahun?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Asumsi kedua pinjaman memiliki struktur suku bunga tetap sepanjang sisa tenor m.</p>

  <h4>Keterkaitan</h4>
  <p>Angka penghematan bulanan ΔR menjadi pembagi biaya transaksi C dalam perhitungan titik impas di subbab 11C.</p>

  </details>

  <details>
  <summary><h3>C. Titik impas biaya refinancing (break-even period)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung berapa periode waktu yang dibutuhkan agar penghematan cicilan menutupi seluruh biaya refinancing C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik impas sederhana mengabaikan nilai waktu uang: T_be = C / ΔR.</li>
    <li>Refinancing hanya menguntungkan jika debitur berencana mempertahankan pinjaman melewati T_be.</li>
    <li>Titik impas terdiskonto memberi estimasi lebih konservatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_be,sederhana = C / ΔR;  T_be,diskonto memenuhi C = ΔR · a_{T, i_baru} (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi total biaya transaksi C (penalti lama + provisi + notaris/appraisal baru) dengan penghematan bulanan ΔR untuk memperoleh jumlah bulan pengembalian biaya.</p>
  <ul>
    <li>Jumlahkan seluruh biaya keluar tunai satu kali ke dalam C.</li>
    <li>Hitung T_be = C / ΔR dan bulatkan ke atas.</li>
    <li>Bandingkan T_be terhadap rencana kepemilikan aset dan sisa tenor m.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan biaya refinancing C = 12.000 dan penghematan bulanan ΔR = 635,42, titik impas sederhana adalah T_be = 18,89 bulan (sekitar 20 bulan). Bila debitur berencana menjual properti dalam 1 tahun, refinancing justru merugikan.</p>
  <ul>
    <li>Hitung titik impas terdiskonto menggunakan suku bunga 0,75%/bulan.</li>
    <li>Berapa biaya transaksi maksimum agar refinancing impas tepat dalam 12 bulan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan faktor penghematan pajak bunga kredit korporasi atau perubahan nilai agunan.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis payback sederhana ini disempurnakan dengan kriteria nilai bersih sekarang (NPV) pada subbab 11D.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan PV seluruh sisa kewajiban lama vs baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelayakan refinancing secara eksak menggunakan metode Net Present Value (NPV).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>NPV membandingkan nilai sekarang sisa cicilan lama terhadap nilai sekarang kewajiban baru ditambah biaya C.</li>
    <li>Pada tingkat diskonto i_baru, nilai sekarang sisa cicilan baru tepat sama dengan B_k.</li>
    <li>Refinancing layak dilakukan apabila NPV_refi &gt; 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NPV_refi = R_lama · a_{m, i_baru} - (B_k + C) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diskontokan seluruh sisa cicilan lama (R_lama selama m periode) memakai bunga pasar baru i_baru, lalu kurangkan saldo pelunasan B_k dan biaya transaksi C.</p>
  <ul>
    <li>Hitung PV sisa kewajiban lama = R_lama · a_{m, i_baru}.</li>
    <li>Tambahkan saldo pelunasan B_k dengan seluruh biaya transaksi C.</li>
    <li>Hitung NPV_refi = PV_lama - (B_k + C) dan periksa tandanya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 11A–C: PV 84 cicilan lama (7.173,55) pada 0,75%/bulan adalah 445.864,41. Dikurangi (B_36 + C) = 418.370,36, diperoleh NPV_refi = 27.494,05 (positif, sehingga refinancing layak secara ekonomi).</p>
  <ul>
    <li>Jelaskan mengapa metode NPV tetap akurat meskipun bank baru menawarkan tenor yang berbeda dari 84 bulan.</li>
    <li>Berapa nilai NPV jika biaya transaksi C melonjak menjadi 30.000?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan suku bunga pinjaman baru sebagai tingkat diskonto; analis konservatif dapat menambahkan penyesuaian risiko.</p>

  <h4>Keterkaitan</h4>
  <p>Temuan kuantitatif dirangkum menjadi daftar periksa praktis sebelum tanda tangan kontrak di subbab 11E.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa sebelum menandatangani refinancing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur verifikasi akhir agar keputusan refinancing bebas dari biaya tersembunyi atau jebakan tenor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan membandingkan skenario pada sisa tenor sama (apples-to-apples).</li>
    <li>Verifikasi klausul suku bunga tetap vs mengambang (floating) sesudah masa promo.</li>
    <li>Hitung ulang seluruh biaya pihak ketiga: notaris, APHT, asuransi, dan penalti pelunasan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan akhir valid jika NPV_refi positif, T_be di bawah rencana kepemilikan, dan i_all-in,baru di bawah i_lama (Rujukan: Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji lima langkah sebelum eksekusi: (1) pastikan payoff letter resmi, (2) hitung C penuh, (3) uji i_eff baru, (4) periksa risiko bunga floating, dan (5) simpan bukti pelunasan jaminan lama.</p>
  <ul>
    <li>Minta surat pelunasan resmi (payoff statement) tertulis dari kreditur lama.</li>
    <li>Periksa jadwal reset bunga jika penawaran baru hanya menawarkan bunga promo 1–2 tahun.</li>
    <li>Pastikan NPV tetap positif pada skenario kenaikan bunga moderat +1%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tawaran KPR dengan bunga promo 6% selama 2 tahun lalu floating 12% dapat menghasilkan NPV negatif dibanding bertahan di bunga tetap 9% apabila tidak dihitung melampaui masa promo.</p>
  <ul>
    <li>Susun tabel banding dua opsi: promo 2 tahun + floating vs tetap 5 tahun untuk pinjaman 400.000.</li>
    <li>Lanjutkan ke Bab 12 untuk meninjau enam kesalahan perhitungan paling sering terjadi pada pinjaman.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada verifikasi kuantitatif dan syarat finansial utama, bukan nasihat hukum kenotariatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian strategi lanjutan pinjaman sebelum masuk ke audit kesalahan umum pada Bab 12.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum Perhitungan Pinjaman</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan enam kekeliruan teknis paling sering muncul saat menghitung cicilan, saldo, dan total bunga pinjaman. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Menghitung bunga dari pokok awal L alih-alih sisa saldo B_{t-1}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoreksi kesalahan mencampuradukkan konsep bunga flat dengan bunga efektif dalam skedul amortisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada pinjaman amortisasi, bunga tiap periode I_t hanya dikenakan pada sisa saldo B_{t-1}.</li>
    <li>Mengalikan L · i di setiap baris menghasilkan bunga flat yang melebih-lebihkan beban bunga.</li>
    <li>Akibat kesalahan ini, total pokok ΣP_t tidak akan pernah menutup L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Benar: I_t = B_{t-1} · i; Salah: I_t = L · i untuk t &gt; 1 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kolom bunga pada tabel: nilai I_t wajib menurun seiring turunnya saldo B_{t-1}. Bila I_t konstan, koreksi segera rumus menjadi referensi sel saldo baris sebelumnya.</p>
  <ul>
    <li>Bandingkan I_2 terhadap I_1; pada amortisasi standar wajib berlaku I_2 &lt; I_1.</li>
    <li>Hitung selisih bunga I_1 - I_2 dan pastikan sama dengan P_1 · i.</li>
    <li>Gunakan uji jumlah kolom ΣP_t = L sebagai jaring pengaman akhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pinjaman L = 100.000, i = 8%, n = 5 (R = 25.045,65): bunga benar tahun ke-2 adalah 82.954,35 × 8% = 6.636,35; menggunakan L · i keliru memberi 8.000,00 (lebih catat 1.363,65 dalam satu tahun saja).</p>
  <ul>
    <li>Hitung akumulasi kesalahan selama 5 tahun bila bunga selalu dihitung dari pokok awal L.</li>
    <li>Jelaskan mengapa bank tetap wajib menginformasikan suku bunga efektif di samping angka bunga flat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas koreksi pada skema amortisasi efektif; bunga flat hanya dibahas sebagai pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kesalahan formula saldo prospektif yang dibahas pada subbab 12B.</p>

  </details>

  <details>
  <summary><h3>B. Salah memakai pangkat n vs (n - k) pada saldo prospektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari penggunaan sisa jumlah pembayaran yang keliru saat mencari saldo B_k secara prospektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode prospektif mendiskontokan sisa cicilan masa depan, bukan seluruh cicilan awal.</li>
    <li>Pada akhir periode ke-k dari total n periode, jumlah cicilan tersisa adalah n - k.</li>
    <li>Memakai pangkat n akan selalu mengembalikan pokok awal L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Benar: B_k = R · a_{n-k, i}; Salah: R · a_{n, i} atau R · a_{k, i} (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis waktu dari t = 0 sampai n, tandai titik evaluasi k, lalu hitung secara visual jumlah panah cicilan di sebelah kanan k sebagai eksponen negatif pada v^{n-k}.</p>
  <ul>
    <li>Tentukan total tenor n dan titik evaluasi k secara eksplisit.</li>
    <li>Hitung selisih m = n - k sebelum menulis rumus anuitas.</li>
    <li>Uji silang hasil prospektif terhadap rumus retrospektif B_k = L(1+i)^k - R · s_{k,i}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 8%, n = 10 (R = 14.902,95), saldo benar setelah k = 4 adalah R · a_{6, 0,08} = 68.894,54. Kesalahan memakai k = 4 menghasilkan 49.360,46 yang keliru hampir 20.000.</p>
  <ul>
    <li>Buktikan secara numerik bahwa B_4 retrospektif juga tepat sama dengan 68.894,54.</li>
    <li>Mengapa kesalahan ini makin mencolok pada k kecil di awal tenor?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pinjaman angsuran tetap dengan suku bunga konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Kesalahan umum berikutnya terkait konversi satuan waktu tahunan ke bulanan pada subbab 12C.</p>

  </details>

  <details>
  <summary><h3>C. Lupa mengonversi bunga tahunan ke bulanan pada KPR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah ketidakcocokan unit waktu antara suku bunga tahunan i dan cicilan bulanan n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam rumus R = L / a_{n,i}, satuan waktu i dan n wajib identik.</li>
    <li>Memakai bunga tahunan 9% langsung untuk n = 120 bulan akan menghasilkan cicilan raksasa.</li>
    <li>Untuk bunga nominal majemuk bulanan (j_12), gunakan i_b = j_12 / 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi nominal: i_b = j_12 / 12; Konversi efektif: i_b = (1 + i_eff)^{1/12} - 1 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua atribut input sebelum memasukkan angka ke rumus: apakah bunga yang dikutip bersifat nominal atau efektif, dan berapa frekuensi pembayaran per tahun m.</p>
  <ul>
    <li>Bagi suku bunga nominal dengan 12 untuk cicilan bulanan, atau gunakan akar pangkat 12 untuk bunga efektif.</li>
    <li>Kalikan jumlah tahun tenor dengan 12 untuk mendapatkan n bulanan.</li>
    <li>Lakukan uji kewajaran: cicilan bulanan wajar selalu sedikit di atas L/n + L·i_b/2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>KPR L = 500.000, 10 tahun (120 bulan), j_12 = 12% (i_b = 1%): cicilan benar R = 7.173,55. Jika keliru memakai i = 12% per bulan, rumus memberi 60.000,07/bulan — hampir 9 kali lipat!</p>
  <ul>
    <li>Hitung perbedaan cicilan bulanan antara i_b = 0,12/12 = 1% dan i_b = (1,12)^{1/12} - 1 ≈ 0,9489%.</li>
    <li>Susun tabel konversi cepat untuk pembayaran kuartalan dan semesteran.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keselarasan unit waktu nominal/efektif; tidak membahas konvensi hari actual/360.</p>

  <h4>Keterkaitan</h4>
  <p>Selain kesalahan parameter bunga, kesalahan perbandingan antarbank karena mengabaikan provisi dibahas di 12D.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan biaya provisi dalam perbandingan tawaran bank</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingatkan risiko bias keputusan ketika hanya membandingkan suku bunga brosur tanpa menghitung i_eff.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya provisi awal mengurangi dana bersih NP tetapi tidak mengurangi cicilan R.</li>
    <li>Bunga kontrak lebih rendah sering disertai provisi atau admin lebih tinggi.</li>
    <li>Pada tenor pendek, efek provisi melampaui perbedaan bunga kontrak kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan i_eff yang memenuhi NP = R · a_{n, i_eff}, bukan suku bunga kontrak nominal (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan seluruh biaya wajib awal dan rutin ke dalam perhitungan arus kas debitur sebelum memilih pemberi pinjaman.</p>
  <ul>
    <li>Tanyakan rincian tertulis provisi, admin, dan biaya appraisal dari setiap bank.</li>
    <li>Hitung dana bersih NP = L - F untuk masing-masing tawaran.</li>
    <li>Hitung dan urutkan penawaran berdasarkan i_eff terendah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pinjaman 4 tahun sebesar 100.000, tawaran 9,5% dengan provisi 3% ternyata lebih mahal secara efektif (11,17%) daripada tawaran 10,2% dengan provisi 0,5% (10,48%) — menghemat hampir 0,69% per tahun.</p>
  <ul>
    <li>Sebutkan dua skenario ketika biaya provisi 2% dapat diabaikan atau menjadi kurang menentukan.</li>
    <li>Jelaskan bagaimana menyertakan biaya asuransi kredit wajib dalam evaluasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada perbandingan biaya pembiayaan murni tanpa menilai kecepatan layanan atau layanan digital.</p>

  <h4>Keterkaitan</h4>
  <p>Kesalahan mekanis pada penutupan tabel amortisasi diulas pada subbab 12E.</p>

  </details>

  <details>
  <summary><h3>E. Tidak menyesuaikan baris terakhir sehingga B_n ≠ 0</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi sisa saldo beberapa sen akibat pembulatan dua desimal pada angsuran dan bunga tiap baris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan R, I_t, dan P_t ke dua desimal menimbulkan galat kumulatif kecil.</li>
    <li>Tanpa penyesuaian baris terakhir, tabel dapat berakhir pada saldo 0,03 atau -0,02.</li>
    <li>Praktik baku menetapkan P_n = B_{n-1} dan R_n = B_{n-1} + I_n agar B_n = 0,00.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baris penutup: P_n = B_{n-1},  I_n = B_{n-1} · i,  R_n = P_n + I_n  ⇒  B_n = 0,00 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan paksakan R_n sama persis dengan R bila saldo B_{n-1} setelah pembulatan berbeda beberapa sen; catat selisih pembulatan pada keterangan bawah tabel.</p>
  <ul>
    <li>Periksa saldo akhir B_n setelah seluruh baris diisi.</li>
    <li>Jika |B_n| kecil (misal ≤ 0,10), sesuaikan P_n dan R_n di baris terakhir.</li>
    <li>Verifikasi kembali ΣP_t = L setelah penyesuaian.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebelum penyesuaian baris ke-5 menyisakan B_5 = 0,02 karena pembulatan ke bawah pada R, maka pada baris ke-5 cicilan dinaikkan sebesar 0,02 agar B_5 tepat menjadi 0,00.</p>
  <ul>
    <li>Mengapa galat pembulatan membesar pada KPR 240 atau 360 bulan?</li>
    <li>Tunjukkan cara membedakan selisih pembulatan (beberapa sen) dari kesalahan rumus (ratusan atau ribuan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penyesuaian hanya sah untuk galat pembulatan kecil, bukan untuk menutupi salah rumus.</p>

  <h4>Keterkaitan</h4>
  <p>Kesalahan konseptual keenam mengenai hubungan nonlinear bunga dan tenor dibahas di subbab 12F.</p>

  </details>

  <details>
  <summary><h3>F. Menganggap total bunga sebanding linear dengan tenor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan anggapan keliru bahwa menggandakan tenor akan menggandakan total bunga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat tenor n diperpanjang, cicilan R turun tetapi saldo berkurang jauh lebih lambat.</li>
    <li>Pada tenor panjang, porsi awal cicilan hampir seluruhnya habis untuk membayar bunga.</li>
    <li>Akibatnya, total bunga tumbuh lebih cepat daripada linear (cembung terhadap n).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi I_tot(n) = L(n / a_{n,i} - 1) bersifat naik dan cembung untuk i &gt; 0 (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total bunga untuk n, 2n, dan 3n pada plafon serta suku bunga konstan untuk melihat rasio pertumbuhannya yang melampaui 2 kali lipat.</p>
  <ul>
    <li>Pilih pasangan (L, i) tetap.</li>
    <li>Hitung I_tot pada tenor 5, 10, dan 20 tahun.</li>
    <li>Hitung rasio I_tot(20) / I_tot(10) untuk membuktikan ketidaklinearan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada L = 100.000, i = 8%: tenor 5 tahun membayar bunga 25.228,23; tenor 10 tahun membayar 49.029,49; tenor 20 tahun membayar 103.704,42 — menggandakan tenor dari 10 ke 20 tahun menaikkan bunga lebih dari 2,11 kali lipat!</p>
  <ul>
    <li>Hitung rasio total bunga terhadap pokok untuk tenor 30 tahun pada bunga 8%.</li>
    <li>Lanjutkan ke Bab 13 untuk mempraktikkan soal perhitungan angsuran tetap dan skedul.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan tingkat suku bunga i tidak berubah antar pilihan tenor.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebagai bekal audit sebelum masuk ke rangkaian latihan berhitung di Bab 13.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Angsuran Tetap dan Skedul</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi latihan terhitung bertahap untuk menguasai rumus angsuran tetap, konversi bulanan, dan skedul perbandingan. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019)</a>.</p>

  <details>
  <summary><h3>A. Latihan angsuran tetap tahunan 4 tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung angsuran tetap tahunan R dan total bunga dari pinjaman 4 tahun tanpa kalkulator finansial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan parameter L = 80.000, i = 9%/tahun, n = 4 tahun.</li>
    <li>Hitung v = 1 / 1,09 dan a_{4, 0,09} secara bertahap.</li>
    <li>Periksa kewajaran: R harus berada sedikit di atas L/4 = 20.000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R = L / a_{4, 0,09} = 80.000 · 0,09 / (1 - 1,09^{-4}) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor diskonto 1,09^{-4}, kurangkan dari 1, bagi dengan 0,09 untuk mendapatkan a_{4, 0,09}, lalu bagi 80.000 dengan nilai tersebut.</p>
  <ul>
    <li>Hitung 1,09^4 = 1,41158161 dan kebalikannya v^4 = 0,70842521.</li>
    <li>Peroleh a_{4, 0,09} = (1 - 0,70842521) / 0,09 = 3,23971988.</li>
    <li>Hitung R = 80.000 / 3,23971988.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil eksak: R = 24.693,49 per tahun. Total pembayaran 4 tahun = 98.773,97, sehingga total bunga adalah 18.773,97.</p>
  <ul>
    <li>Ulangi perhitungan dengan suku bunga turun ke 8% dan catat penghematan bunga totalnya.</li>
    <li>Pastikan total bunga tidak meleset lebih dari 0,05 akibat pembulatan tengah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Latihan dibatasi pada pembayaran tahunan di akhir periode (ordinary annuity).</p>

  <h4>Keterkaitan</h4>
  <p>Nilai R ini langsung diisikan ke skedul amortisasi 4 baris pada subbab 13B.</p>

  </details>

  <details>
  <summary><h3>B. Latihan tabel amortisasi lengkap 4 baris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel amortisasi penuh t = 1..4 dari soal 13A dan memverifikasi saldo akhir nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo pembuka baris 1 adalah 80.000,00.</li>
    <li>Setiap baris menghitung I_t = B_{t-1} · 0,09, P_t = R - I_t, dan B_t = B_{t-1} - P_t.</li>
    <li>Lakukan penyesuaian pembulatan bila diperlukan pada baris ke-4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_t = B_{t-1} - (R - B_{t-1} · 0,09) (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi berurutan baris t = 1 hingga t = 4 tanpa melompati baris, lalu jumlahkan seluruh kolom pokok dan bunga untuk audit.</p>
  <ul>
    <li>Baris 1: I_1 = 80.000 × 0,09 = 7.200,00.</li>
    <li>Baris 2–3: gunakan saldo akhir baris sebelumnya sebagai dasar bunga baru.</li>
    <li>Baris 4: pastikan B_4 = 0,00 dan ΣP_t = 80.000,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan 4 baris: t=1 (I=7.200,00, P=17.493,49, B=62.506,51); t=2 (I=5.625,59, P=19.067,91, B=43.438,60); t=3 (I=3.909,47, P=20.784,02, B=22.654,58); t=4 (I=2.038,91, P=22.654,58, B=0,00).</p>
  <ul>
    <li>Periksa rasio P_2 / P_1 dan pastikan nilainya mendekati 1,09.</li>
    <li>Jumlahkan kolom bunga I_1 + I_2 + I_3 + I_4 dan cocokkan dengan 13A.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembulatan tampilan ke dua desimal dengan perhitungan internal presisi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke latihan frekuensi bulanan 24 periode di subbab 13C.</p>

  </details>

  <details>
  <summary><h3>C. Latihan angsuran bulanan 24 bulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan konversi bunga nominal tahunan ke bulanan pada kredit berdurasi 2 tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter: L = 120.000, j_12 = 12% (bunga bulanan i_b = 1%), n = 24 bulan.</li>
    <li>Gunakan faktor a_{24, 0,01} untuk memperoleh R bulanan.</li>
    <li>Hitung total bunga 24 bulan sebagai 24R - L.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R = 120.000 / a_{24, 0,01} = 120.000 · 0,01 / (1 - 1,01^{-24}) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi j_12 = 12% menjadi i_b = 0,01 terlebih dahulu, lalu hitung faktor anuitas 24 bulan.</p>
  <ul>
    <li>Hitung 1,01^{-24} ≈ 0,78756613.</li>
    <li>Hitung a_{24, 0,01} ≈ 21,24338726.</li>
    <li>Bagi 120.000 dengan a_{24, 0,01} dan hitung 24R - 120.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cicilan bulanan tepat sebesar R = 5.648,82. Total pembayaran selama 24 bulan adalah 135.571,60, sehingga total bunga adalah 15.571,60.</p>
  <ul>
    <li>Hitung porsi bunga dan pokok pada bulan pertama (t = 1).</li>
    <li>Ulangi perhitungan bila tenor diperpanjang menjadi 36 bulan dengan i_b tetap 1%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan biaya administrasi atau asuransi kredit.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan efisiensi amortisasi tetap terhadap pokok tetap di subbab 13D.</p>

  </details>

  <details>
  <summary><h3>D. Latihan membandingkan pokok tetap vs amortisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan beban bunga total antara skema angsuran pokok tetap (equal principal) dan amortisasi tetap pada soal 13A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada pokok tetap 4 tahun: P_t = 80.000 / 4 = 20.000/tahun.</li>
    <li>Bunga tiap tahun turun secara aritmetika: 7.200, 5.400, 3.600, 1.800.</li>
    <li>Total bunga pokok tetap selalu lebih rendah daripada amortisasi tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_tot,EP = i · L · (n + 1) / 2 (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah deret aritmetika bunga skema pokok tetap, lalu kurangkan dari total bunga skema amortisasi tetap soal 13A.</p>
  <ul>
    <li>Hitung cicilan tahun ke-1 (20.000 + 7.200) sampai tahun ke-4 (20.000 + 1.800).</li>
    <li>Jumlahkan seluruh bunga pokok tetap.</li>
    <li>Hitung selisih bunga terhadap skema amortisasi tetap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Skema pokok tetap membebankan total bunga tepat 18.000,00, sedangkan amortisasi tetap pada 13A membebankan 18.773,97. Pokok tetap menghemat bunga 773,97.</p>
  <ul>
    <li>Jelaskan mengapa cicilan awal pokok tetap (27.200) lebih berat daripada R amortisasi ({fmt(p13_R)}).</li>
    <li>Tentukan pada tahun ke berapa angsuran pokok tetap mulai lebih ringan dari amortisasi tetap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan dilakukan pada tingkat bunga dan pokok awal identik.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh jawaban Bab 13 dirangkum dan diaudit secara silang pada subbab 13E.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci seluruh latihan Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan konsistensi empat identitas utama pada seluruh jawaban latihan 13A–13D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocokkan ΣP_t = L pada tabel 13B.</li>
    <li>Cocokkan ΣI_t = 4R - L pada 13A dan 13B.</li>
    <li>Verifikasi rumus singkat deret bunga pada 13D.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat cek: (1) ΣP_t = L; (2) ΣI_t = nR - L; (3) P_t/P_{t-1} = 1+i; (4) B_n = 0 (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan keluaran rumus cepat dengan jumlah baris tabel manual; selisih absolut wajib ≤ 0,05.</p>
  <ul>
    <li>Audit 13A–B: 80.000,00 pokok dan total bunga 18.774,00 (cocok).</li>
    <li>Audit 13C: 24 × 5.648,82 - 120.000 = 15.571,61 (cocok).</li>
    <li>Audit 13D: selisih bunga 774,00 berasal dari pelunasan pokok lebih awal pada t = 1..2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh hasil Bab 13 lolos audit: R(13A) = 24.693,49, ΣI(13B) = 18.773,97, R(13C) = 5.648,82, dan I_tot,EP(13D) = 18.000,00.</p>
  <ul>
    <li>Tuliskan ulang satu kesalahan paling mudah terjadi saat mengerjakan soal 13C tanpa kalkulator.</li>
    <li>Lanjutkan ke Bab 14 untuk latihan saldo, isolasi pokok/bunga, dan balloon payment.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit latihan internal Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan kunci jawaban terverifikasi sebelum latihan tingkat menengah di Bab 14.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Saldo, Pokok, Bunga, dan Balloon</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih isolasi saldo tengah tenor, pemisahan bunga-pokok periode tertentu, serta penentuan cicilan dengan balloon payment. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019)</a>.</p>

  <details>
  <summary><h3>A. Latihan saldo prospektif &amp; retrospektif di k = 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kesamaan hasil metode prospektif dan retrospektif pada tengah tenor k = 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter: L = 200.000, i = 7%/tahun, n = 10 tahun.</li>
    <li>Hitung angsuran R terlebih dahulu.</li>
    <li>Bandingkan hasil R · a_{5, 0,07} dengan L(1,07)^5 - R · s_{5, 0,07}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_5 = R · a_{5, 0,07} = L(1,07)^5 - R · s_{5, 0,07} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kedua sisi secara independen tanpa saling menyalin angka tengah untuk memastikan ketepatan hitung.</p>
  <ul>
    <li>Hitung R = 200.000 / a_{10, 0,07}.</li>
    <li>Hitung prospektif: R · a_{5, 0,07}.</li>
    <li>Hitung retrospektif: 200.000(1,07)^5 - R · s_{5, 0,07}.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh R = 28.475,50. Metode prospektif memberi B_5 = 116.755,17, dan metode retrospektif juga tepat memberi B_5 = 116.755,17.</p>
  <ul>
    <li>Hitung berapa persen pokok awal yang belum lunas setelah setengah masa tenor berjalan.</li>
    <li>Mengapa B_5 selalu lebih besar daripada 100.000 (50% dari L)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan perubahan suku bunga di tengah tenor.</p>

  <h4>Keterkaitan</h4>
  <p>Saldo B_5 langsung dipakai untuk mengisolasi komponen bunga dan pokok tahun ke-6 di subbab 14B.</p>

  </details>

  <details>
  <summary><h3>B. Latihan isolasi bunga dan pokok periode ke-6</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P_6 dan I_6 secara langsung tanpa menyusun lima baris tabel sebelumnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan rumus cepat P_t = R · v^{n-t+1} untuk t = 6, n = 10.</li>
    <li>Hitung I_6 = R - P_6.</li>
    <li>Silang periksa I_6 dengan B_5 × 0,07.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_6 = R · (1,07)^{-5};  I_6 = R - P_6 = B_5 · 0,07 (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sisa periode inklusif (n - t + 1) = 5, lalu hitung P_6 dan I_6; verifikasi penjumlahannya sama dengan R.</p>
  <ul>
    <li>Pastikan eksponen v adalah 10 - 6 + 1 = 5 (bukan 4).</li>
    <li>Hitung P_6 = R / 1,07^5.</li>
    <li>Cocokkan I_6 terhadap B_5 × 0,07 dari subbab 14A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk periode ke-6: P_6 = 20.302,64 dan I_6 = 8.172,86. Uji silang B_5 × 0,07 = 8.172,86 — cocok sempurna.</p>
  <ul>
    <li>Hitung P_10 dan I_10 pada tahun terakhir tanpa membuat tabel penuh.</li>
    <li>Hitung rasio P_6 / P_5 untuk memverifikasi faktor 1,07.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk skema cicilan konstan R.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan untuk menjumlahkan seluruh bunga lima tahun terakhir di subbab 14C.</p>

  </details>

  <details>
  <summary><h3>C. Latihan total bunga tahun 6 sampai 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total bunga pada paruh kedua pinjaman tanpa menjumlahkan lima baris bunga satu per satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Total kas keluar pada periode 6..10 adalah 5 · R.</li>
    <li>Total pokok yang dilunasi pada periode 6..10 tepat sama dengan saldo B_5.</li>
    <li>Selisih keduanya adalah total bunga periode 6..10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_{t=6}^{10} I_t = 5 · R - B_5 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan saldo awal periode ke-6 (B_5) dari total pembayaran pada segmen tersebut (5R).</p>
  <ul>
    <li>Hitung 5 · R untuk paruh kedua tenor.</li>
    <li>Kurangkan B_5 = 116.819,70.</li>
    <li>Bandingkan beban bunga paruh kedua terhadap total bunga paruh pertama (5R - (L - B_5)).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Total pembayaran tahun 6..10 sebesar 142.377,50, dikurangi pokok lunas B_5 = 116.755,17, menghasilkan total bunga paruh kedua tepat 25.622,33.</p>
  <ul>
    <li>Hitung total bunga paruh pertama (tahun 1..5) dan buktikan jauh lebih besar daripada paruh kedua.</li>
    <li>Jelaskan implikasi temuan ini bagi strategi refinancing di paruh kedua tenor.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas perhitungan pada rentang tahun penuh 6 hingga 10.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke soal latihan balloon payment di subbab 14D.</p>

  </details>

  <details>
  <summary><h3>D. Latihan balloon payment B = 40.000 di t = 5</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung angsuran tahunan R bila terdapat balloon payment tetap B = 40.000 pada akhir tahun ke-5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter: L = 100.000, i = 8%, n = 5, balloon tambahan B = 40.000 di t = 5.</li>
    <li>Kurangkan PV(B) = 40.000 / 1,08^5 dari 100.000.</li>
    <li>Bagi sisa pokok teramortisasi dengan a_{5, 0,08}.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R = (100.000 - 40.000 · 1,08^{-5}) / a_{5, 0,08} (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode penguraian pokok teramortisasi dan pokok balloon untuk menyelesaikan R dalam dua langkah aritmetika.</p>
  <ul>
    <li>Hitung 40.000 × 0,68058320 = 27.223,33.</li>
    <li>Hitung pokok teramortisasi = 72.776,67.</li>
    <li>Bagi dengan a_{5, 0,08} = 3,99271004.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cicilan reguler tahun 1..5 adalah R = 18.227,39. Di akhir tahun ke-5 debitur membayar R + 40.000 = 58.227,39, sehingga saldo menutup pada 0,00.</p>
  <ul>
    <li>Susun baris ke-1 dan ke-5 tabel amortisasi soal ini untuk memverifikasi saldo akhir tepat 40.000 sebelum balloon dibayar.</li>
    <li>Hitung total bunga keseluruhan skema ini.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan balloon dibayar sebagai tambahan terpisah di atas R ke-5.</p>

  <h4>Keterkaitan</h4>
  <p>Rekapitulasi seluruh kunci jawaban Bab 14 dilakukan di subbab 14E.</p>

  </details>

  <details>
  <summary><h3>E. Rekapitulasi audit dan kunci Bab 14</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi silang seluruh angka kunci 14A–14D agar bebas dari salah pangkat atau salah tanda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kesetaraan prospektif vs retrospektif di 14A.</li>
    <li>Cek P_6 + I_6 = R di 14B.</li>
    <li>Cek total bunga paruh 1 + paruh 2 = 10R - L di 14C.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kunci integritas: (I_{1..5} + I_{6..10}) = 10 · R - 200.000 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan setiap angka hasil rumus cepat terhadap saldo berjalan dan pastikan selisih pembulatan berada dalam batas wajar.</p>
  <ul>
    <li>Audit 14A: B_5 prospektif dan retrospektif sama di 116.819,70.</li>
    <li>Audit 14B: P_6 + I_6 = 20.300,32 + 8.177,38 = 28.477,70 = R.</li>
    <li>Audit 14D: PV(5R) + PV(40.000) = 100.000,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua latihan Bab 14 terverifikasi: B_5 = 116.755,17, P_6 = 20.302,64, I_6 = 8.172,86, ΣI(6..10) = 25.622,33, dan R_bal(14D) = 18.227,39.</p>
  <ul>
    <li>Catatan diri: bagian mana yang paling rentan salah eksponen (n-k vs n-t+1)?</li>
    <li>Lanjut ke Bab 15 untuk soal cerita dunia nyata (KPR, kendaraan, modal kerja).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan audit terbatas pada soal latihan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka penerapan kontekstual di Bab 15.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita Kredit Rumah, Kendaraan, dan Modal Kerja</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan rumus amortisasi ke dalam skenario kredit rumah (KPR), kredit kendaraan bermotor, dan modal kerja usaha. Rujukan: <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>; <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>.</p>

  <details>
  <summary><h3>A. Simulasi KPR dengan DP 20% dan bunga tetap 5 tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung cicilan bulanan KPR dan sisa pokok saat masa bunga tetap berakhir di bulan ke-60.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga rumah 1.000.000, DP 20% (200.000), pokok KPR L = 800.000.</li>
    <li>Tenor 15 tahun (180 bulan), bunga tetap 5 tahun pertama j_12 = 6% (i_b = 0,5%/bulan).</li>
    <li>Saldo B_60 menjadi dasar penyesuaian saat bunga mulai mengambang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R = 800.000 / a_{180, 0,005};  B_60 = R · a_{120, 0,005} (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung R bulanan atas tenor penuh 180 bulan, lalu gunakan rumus prospektif untuk mengetahui sisa pokok tepat pada bulan ke-60.</p>
  <ul>
    <li>Konversi bunga tetap 6%/tahun menjadi 0,5%/bulan.</li>
    <li>Hitung cicilan bulanan selama 60 bulan pertama.</li>
    <li>Cari sisa saldo B_60 untuk menyiapkan simulasi risiko suku bunga floating.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cicilan bulanan KPR selama 5 tahun pertama adalah R = 6.750,85. Setelah 60 bulan mencicil, sisa pokok pinjaman masih B_60 = 608.072,79 (sekitar 76,01% dari pokok awal).</p>
  <ul>
    <li>Hitung kenaikan cicilan bulanan di tahun ke-6 bila suku bunga mengambang melonjak menjadi 10%/tahun.</li>
    <li>Susun strategi apakah bonus tahunan sebaiknya dialokasikan ke pokok KPR pada masa bunga tetap.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan biaya notaris, pajak pembeli (BPHTB), dan asuransi jiwa kredit.</p>

  <h4>Keterkaitan</h4>
  <p>Mengilustrasikan risiko perubahan bunga setelah masa promo yang dievaluasi ulang di subbab 15E.</p>

  </details>

  <details>
  <summary><h3>B. Kredit kendaraan 3 tahun bunga flat vs efektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi penawaran kredit kendaraan bunga flat menjadi suku bunga efektif riil yang setara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kendaraan L = 180.000, tenor 36 bulan, bunga flat 6%/tahun.</li>
    <li>Total bunga flat = 180.000 × 6% × 3 = 32.400; cicilan R = (180.000 + 32.400) / 36.</li>
    <li>Suku bunga efektif hampir dua kali lipat dari angka bunga flat yang diiklankan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_flat = L(1 + r_flat · t_thn) / n;  cari i_b dari L = R_flat · a_{36, i_b} (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung cicilan bulanan R dari rumus bunga flat, lalu cari i_b secara numerik menggunakan fungsi RATE(36, -R, 180.000) untuk mendapatkan j_12 dan EAR.</p>
  <ul>
    <li>Hitung total bunga flat dan cicilan bulanan tetap.</li>
    <li>Gunakan metode iterasi numerik untuk memperoleh suku bunga bulanan efektif i_b.</li>
    <li>Hitung j_12 = 12 · i_b dan EAR = (1 + i_b)^{12} - 1.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Cicilan bulanan adalah R = 5.900,00. Suku bunga efektif bulanan yang tersembunyi mencapai 0,92%, setara j_12 = 11,08%/tahun (EAR 11,66%) — hampir 2× angka brosur 6%!</p>
  <ul>
    <li>Hitung ulang jika bunga flat naik menjadi 8%/tahun selama 48 bulan.</li>
    <li>Mengapa aturan praktis 'bunga efektif ≈ 1,8 × bunga flat' cukup akurat untuk kredit 3–5 tahun?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan premi asuransi kendaraan (all-risk/TLO) yang umumnya dibundel dalam cicilan dealer.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat literasi konsumen di samping kasus modal kerja musiman pada subbab 15C.</p>

  </details>

  <details>
  <summary><h3>C. Kredit modal kerja musiman dengan grace period</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jadwal cicilan usaha musiman yang membutuhkan masa tenggang pokok selama masa produksi awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plafon 300.000, i_b = 1%/bulan, masa tenggang bunga saja 3 bulan sebelum panen/penjualan.</li>
    <li>Setelah bulan ke-3, pokok dilunasi merata selama 9 bulan (total siklus 12 bulan).</li>
    <li>Total pembayaran bunga lebih ringan dibanding kapitalisasi penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bulan 1..3: R = 300.000 × 0,01 = 3.000; Bulan 4..12: R = 300.000 / a_{9, 0,01} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan segmen arus kas awal (bunga saja) dari segmen arus kas pelunasan setelah pendapatan usaha masuk.</p>
  <ul>
    <li>Hitung beban bunga bulanan selama masa tenggang 3 bulan.</li>
    <li>Hitung angsuran bulanan 9 bulan terakhir.</li>
    <li>Verifikasi total bunga keseluruhan dibanding opsi amortisasi 12 bulan sejak awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama 3 bulan awal usaha hanya membayar bunga 3.000/bulan. Mulai bulan ke-4 hingga ke-12, cicilan pelunasan menjadi 35.022,11/bulan.</p>
  <ul>
    <li>Bandingkan skema di atas dengan masa tenggang penuh (kapitalisasi 3 bulan).</li>
    <li>Kapan kredit musiman memerlukan cadangan kas tambahan jika masa panen mundur 1 bulan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Skenario tidak memasukkan fluktuasi harga komoditas atau pendapatan usaha.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan aplikasi praktis ke keputusan pelunasan dini dengan bonus tahunan di subbab 15D.</p>

  </details>

  <details>
  <summary><h3>D. Keputusan pelunasan dini memakai bonus tahunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pilihan memakai bonus tahunan 25.000 untuk melunasi sebagian pokok KPR vs menaruh di deposito bersih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan suku bunga efektif KPR (misal 9%) terhadap hasil bersih deposito setelah pajak (misal 4,5%).</li>
    <li>Jika dana darurat sudah aman, melunasi pokok KPR memberi imbal hasil bebas risiko setara 9% bersih.</li>
    <li>Jika bunga KPR sedang promo rendah (4%), menaruh bonus di deposito berpotensi lebih fleksibel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keuntungan bersih tahun pertama ≈ E · (i_pinjaman - r_simpanan_bersih) (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga gerbang keputusan: (1) kecukupan dana darurat, (2) penalti pelunasan dipercepat, dan (3) spread (i_pinjaman - r_simpanan_bersih).</p>
  <ul>
    <li>Hitung penalti pelunasan sebagian (bila ada) dan kurangkan dari penghematan bunga.</li>
    <li>Hitung selisih bunga bersih per tahun.</li>
    <li>Simpulkan alokasi optimal bonus antara dana darurat dan pokok pinjaman.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bonus 25.000 yang dipakai memotong pokok KPR berbunga 9% (bebas penalti) menghemat bunga sekitar 2.250 di tahun pertama — jauh di atas bunga bersih deposito 4,5% (1.125).</p>
  <ul>
    <li>Berapa batas penalti maksimum (dalam persen) agar pelunasan dini masih menguntungkan jika sisa tenor 3 tahun?</li>
    <li>Susun skenario terbalik saat bunga promo KPR hanya 3,75%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi investasi ekuitas berisiko tinggi sebagai pembanding bonus.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis kewaspadaan suku bunga mengambang di subbab 15E.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi batas asumsi risiko suku bunga mengambang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketahanan arus kas debitur apabila suku bunga mengambang naik +1% hingga +3% setelah masa bunga tetap berakhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan suku bunga pada saldo besar di awal tenor memicu lonjakan cicilan signifikan.</li>
    <li>Uji tekanan (stress test) wajib dilakukan sebelum menandatangani plafon maksimum.</li>
    <li>Menjaga rasio cicilan terhadap pendapatan ≤ 30% memberi ruang aman terhadap kenaikan bunga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji tekanan: hitung R_stress = B_k / a_{n-k, i_base + Δi} untuk Δi ∈ {+1%, +2%, +3%} (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil saldo proyeksi B_60 dari skenario 15A, hitung ulang angsuran untuk 120 bulan tersisa pada tiga tingkat kenaikan bunga, lalu bandingkan dengan pendapatan rumah tangga.</p>
  <ul>
    <li>Hitung B_k tepat pada akhir masa bunga tetap.</li>
    <li>Hitung R pada skenario dasar, +1%, +2%, dan +3%.</li>
    <li>Tentukan plafon aman bila rasio cicilan maksimum adalah 30% dari penghasilan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari saldo KPR B_60 = 608.072,79 (sisa 120 bulan), cicilan dasar pada 6% adalah 6.750,85. Jika bunga naik ke 9% (+3%), cicilan melonjak menjadi 7.702,81 (+951,95/bulan).</p>
  <ul>
    <li>Hitung lonjakan cicilan pada skenario bunga 11% (+5%).</li>
    <li>Lanjutkan ke Bab 16 untuk mempelajari prosedur audit kebenaran skedul angsuran.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan produk hedging suku bunga (interest rate cap/swap).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian studi kasus konsumen dan membuka kerangka audit matematis pada Bab 16.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Memeriksa Kebenaran Skedul Angsuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun empat pengujian audit matematis untuk memvalidasi setiap skedul amortisasi sebelum dipakai atau diterbitkan. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019)</a>.</p>

  <details>
  <summary><h3>A. Uji jumlah pokok Σ P_t sama dengan L</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada pokok pinjaman yang hilang atau terhitung ganda di sepanjang tabel amortisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan seluruh kolom porsi pokok P_1 sampai P_n harus tepat sama dengan pokok awal L.</li>
    <li>Uji ini langsung menangkap kesalahan rumus saldo atau salah tanda plus/minus.</li>
    <li>Pada spreadsheet, buat baris Total di bawah tabel menggunakan SUM().</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ_{t=1}^{n} P_t = L (toleransi pembulatan maksimal ±0,01 setelah penyesuaian baris akhir) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah kolom P_t, kurangkan dari L, dan pastikan selisihnya nol sebelum menerbitkan tabel.</p>
  <ul>
    <li>Masukkan rumus =SUM(P1:Pn) pada kaki kolom pokok.</li>
    <li>Bandingkan hasil terhadap sel plafon awal L.</li>
    <li>Lacak baris pertama yang menyebabkan selisih bila ≠ 0.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel 4 tahun Bab 13B (L = 80.000,00), penjumlahan kolom pokok memberikan 80.000,00 — selisih tepat 0,00.</p>
  <ul>
    <li>Jika jumlah pokok tercatat 80.000,04, apa langkah koreksi standar pada baris ke-4?</li>
    <li>Mengapa uji ini tetap penting meskipun tabel dibuat otomatis oleh rumus spreadsheet?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mendeteksi kesalahan suku bunga selama konsisten secara internal (perlu uji silang 16B).</p>

  <h4>Keterkaitan</h4>
  <p>Uji integritas pertama ini dipadukan dengan uji rasio pertumbuhan pokok di subbab 16B.</p>

  </details>

  <details>
  <summary><h3>B. Uji rasio pertumbuhan pokok P_t / P_{t-1} = 1 + i</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan rumus bunga atau salah referensi sel pada tabel angsuran tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada amortisasi angsuran tetap berbunga konstan, porsi pokok tumbuh secara geometris dengan rasio (1 + i).</li>
    <li>Satu sel bunga yang keliru diketik langsung mematahkan rasio P_t / P_{t-1}.</li>
    <li>Berlaku untuk seluruh baris reguler sebelum baris penyesuaian pembulatan akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P_t / P_{t-1} = 1 + i untuk t = 2..n-1 (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom bantu rasio P_t / P_{t-1} selama proses audit dan pastikan nilainya konstan sebesar 1 + i di setiap baris.</p>
  <ul>
    <li>Hitung P_2 / P_1 dan P_3 / P_2.</li>
    <li>Bandingkan hasilnya dengan faktor 1 + i.</li>
    <li>Periksa ulang baris di mana rasio menyimpang lebih dari 0,001.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel Bab 13B (i = 9%), rasio P_2 / P_1 = 1,09 dan P_3 / P_2 = 1,09 — keduanya konstan di 1,09.</p>
  <ul>
    <li>Jelaskan mengapa rasio ini tidak berlaku pada skema angsuran pokok tetap (equal principal).</li>
    <li>Apa yang terjadi pada rasio bila ada setoran pokok ekstra E di baris ke-k?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk segmen angsuran tetap dengan suku bunga konstan dan tanpa intervensi ekstra.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemeriksaan lintas waktu menuju uji silang saldo B_k di subbab 16C.</p>

  </details>

  <details>
  <summary><h3>C. Uji silang saldo B_k terhadap rumus prospektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keakuratan saldo berjalan di tengah tabel tanpa perlu mengecek ulang setiap baris di atasnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil satu atau dua titik tengah k (misal k = n/2).</li>
    <li>Hitung B_k independen memakai R · a_{n-k, i}.</li>
    <li>Bandingkan hasil terhadap angka saldo B_k pada tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_k(tabel) ≈ R · a_{n-k, i} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih baris acak di tengah skedul panjang (seperti bulan ke-60 pada KPR 180 bulan) dan uji silang terhadap nilai sekarang sisa cicilan.</p>
  <ul>
    <li>Catat sisa baris m = n - k dari titik uji.</li>
    <li>Hitung R · a_{m, i} menggunakan kalkulator/rumus PV.</li>
    <li>Pastikan selisihnya hanya sebesar efek pembulatan kecil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel 4 tahun Bab 13B di k = 2: saldo tabel tercatat 43.438,60, sedangkan uji prospektif R · a_{2, 0,09} menghasilkan 43.438,60 — cocok sempurna.</p>
  <ul>
    <li>Lakukan uji silang pada k = 3 tabel 13B.</li>
    <li>Bagaimana uji prospektif disesuaikan bila terdapat balloon payment B di t = n?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pada skema dengan balloon B, tambahkan B · v^{n-k} pada rumus uji prospektif.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke pemeriksaan penutup saldo akhir nol di subbab 16D.</p>

  </details>

  <details>
  <summary><h3>D. Uji penutup B_n = 0,00 dan catatan pembulatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan saldo akhir tepat nol dan mendokumentasikan penyesuaian sen pada catatan kaki tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel amortisasi profesional wajib menutup di B_n = 0,00.</li>
    <li>Jika baris terakhir disesuaikan untuk menyerap pembulatan, cantumkan selisihnya secara transparan.</li>
    <li>Hindari menyisakan saldo -0,01 atau +0,03 tanpa penjelasan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_n = 0,00;  selisih pembulatan δ = R_n - R dicatat bila δ ≠ 0 (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sel terakhir kolom saldo, lakukan penyesuaian kecil bila perlu, dan tulis catatan kaki mengenai besar pembulatan.</p>
  <ul>
    <li>Verifikasi nilai B_n tepat nol.</li>
    <li>Catat jika R_n berbeda dari R standar karena pembulatan dua desimal.</li>
    <li>Pastikan ulang identitas ΣI_t = ΣR_t - L.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Skedul yang baik menampilkan catatan: 'Cicilan baris ke-n disesuaikan sebesar +0,01 akibat pembulatan dua desimal bunga berjalan, sehingga saldo akhir tepat 0,00.'</p>
  <ul>
    <li>Berapa batas toleransi selisih pembulatan wajar untuk tabel 120 bulan?</li>
    <li>Apa tanda bahwa selisih B_n ≠ 0 berasal dari kesalahan rumus, bukan pembulatan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk pinjaman yang sengaja menyisakan balloon payment.</p>

  <h4>Keterkaitan</h4>
  <p>Keempat uji dirangkum ke dalam daftar periksa cepat di subbab 16E.</p>

  </details>

  <details>
  <summary><h3>E. Checklist audit akhir empat langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan seluruh pengujian Bab 16 menjadi daftar periksa baku satu menit sebelum tabel digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: ΣP_t = L.</li>
    <li>Langkah 2: ΣI_t = ΣR_t - L.</li>
    <li>Langkah 3: P_t / P_{t-1} = 1 + i (segmen tetap).</li>
    <li>Langkah 4: B_k(tabel) = PV sisa kewajiban dan B_n = 0,00.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prosedur kendali mutu tabel amortisasi empat gerbang (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat pemeriksaan secara berurutan pada setiap tabel baru maupun tabel modifikasi pasca-intervensi.</p>
  <ul>
    <li>Centang ΣP_t dan ΣI_t di baris total bawah tabel.</li>
    <li>Centang rasio 1 + i pada minimal dua pasang baris berurutan.</li>
    <li>Centang B_k tengah dan B_n akhir.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel yang lulus keempat gerbang audit dijamin konsisten secara akuntansi dan matematis tanpa risiko selisih tersembunyi.</p>
  <ul>
    <li>Terapkan daftar periksa ini pada tabel KPR 10 tahun buatan sendiri.</li>
    <li>Lanjutkan ke Bab 17 untuk menggabungkan amortisasi dengan pelunasan alternatif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dikhususkan bagi audit aritmetika skedul, bukan audit kepatuhan hukum perjanjian kredit.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka variasi gabungan lintas metode di Bab 17.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan Amortisasi dan Pelunasan Alternatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan amortisasi klasik dengan reset suku bunga, sinking fund, grace period, dan konsolidasi pinjaman. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019)</a>.</p>

  <details>
  <summary><h3>A. Amortisasi dengan reset suku bunga di tahun ke-k</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ulang cicilan R_2 ketika suku bunga berubah dari i_1 menjadi i_2 mulai periode k+1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Segmen pertama (1..k) dihitung memakai i_1 dan tenor penuh n.</li>
    <li>Saldo tepat saat reset adalah B_k = R_1 · a_{n-k, i_1}.</li>
    <li>Segmen kedua (k+1..n) mengamortisasi B_k memakai suku bunga baru i_2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_1 = L / a_{n, i_1};  B_k = R_1 · a_{n-k, i_1};  R_2 = B_k / a_{n-k, i_2} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi waktu menjadi dua rezim bunga, bawa saldo akhir rezim pertama sebagai pokok pembuka rezim kedua, lalu hitung R_2.</p>
  <ul>
    <li>Hitung R_1 menggunakan n penuh dan i_1.</li>
    <li>Hitung saldo B_k di titik reset.</li>
    <li>Hitung R_2 menggunakan sisa tenor (n - k) dan i_2.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L = 150.000, n = 6 tahun, i_1 = 7% (tahun 1–2) lalu reset menjadi i_2 = 9% (tahun 3–6): R_1 = 31.469,37, saldo B_2 = 106.593,40, dan cicilan baru tahun 3–6 melonjak menjadi R_2 = 32.902,04.</p>
  <ul>
    <li>Hitung kenaikan cicilan R_2 - R_1 dalam nominal dan persen.</li>
    <li>Ulangi bila bunga reset turun dari 7% menjadi 6%.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Satu kali reset suku bunga terjadwal; reset berulang tiap tahun menggunakan pola rekursif sama.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan perbandingan skema ke pelunasan alternatif sinking fund di subbab 17B.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan biaya amortisasi vs sinking fund</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan total beban tahunan antara amortisasi standar dan kombinasi bunga saja + dana pelunasan (sinking fund).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada sinking fund, debitur membayar bunga tetap L·i ke kreditur dan menyetor D = L / s_{n,s} ke rekening cadangan.</li>
    <li>Jika suku bunga tabungan s sama dengan bunga pinjaman i, kedua skema memiliki pembayaran tahunan identik.</li>
    <li>Dalam praktik nyata s &lt; i sehingga amortisasi standar hampir selalu lebih murah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_am = L / a_{n,i};  Total_SF = L · i + L / s_{n,s} (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total kas keluar tahunan kedua metode, lalu bandingkan selisihnya terhadap spread (i - s).</p>
  <ul>
    <li>Hitung R_am = L / a_{n,i}.</li>
    <li>Hitung setoran dana cadangan D = L / s_{n,s} dan tambahkan bunga L · i.</li>
    <li>Simpulkan metode termurah berdasar tanda (Total_SF - R_am).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman L = 100.000, n = 5, bunga pinjaman i = 10%, imbal hasil sinking fund s = 6%: amortisasi menuntut 26.379,75/tahun. Sinking fund menuntut bunga 10.000 + setoran 17.739,64 = 27.739,64/tahun — lebih mahal 1.359,89 setiap tahun.</p>
  <ul>
    <li>Buktikan secara numerik bahwa bila s = 10%, Total_SF tepat sama dengan R_am.</li>
    <li>Kapan perusahaan tetap memilih struktur mirip sinking fund (misal untuk obligasi)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan risiko gagal bayar atau pajak bunga rekening sinking fund.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya pilihan struktur pelunasan sebelum menggabungkan grace period dan setoran ekstra di 17C.</p>

  </details>

  <details>
  <summary><h3>C. Menggabungkan grace period dengan pembayaran ekstra</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan strategi mitigasi beban bunga setelah masa tenggang berakhir melalui setoran ekstra E.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masa tenggang (terutama kapitalisasi) memperbesar saldo B_g.</li>
    <li>Setoran ekstra E saat bisnis kembali pulih dapat langsung memangkas kelebihan pokok akibat kapitalisasi.</li>
    <li>Menyetor tepat sebesar bunga yang terkapitalisasi (L* - L) mengembalikan saldo ke pokok awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>B_g* = L(1 + i)^g - E (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung saldo pasca-tenggang L*, kurangkan setoran pemulihan E, lalu tentukan ulang cicilan atau sisa tenor.</p>
  <ul>
    <li>Hitung selisih kapitalisasi ΔL = L(1 + i)^g - L.</li>
    <li>Evaluasi opsi melunasi ΔL sekaligus saat usaha mulai menghasilkan kas.</li>
    <li>Hitung sisa bunga yang dapat dihemat selama sisa tenor m.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 7B (L = 100.000, i = 8%, g = 2 kapitalisasi → L* = 116.640,00), jika debitur langsung menyetor ekstra E = 16.640 di t = 2, saldo kembali tepat ke 100.000 dan cicilan turun kembali ke 25.045,65.</p>
  <ul>
    <li>Hitung penghematan total bunga dari tindakan pemulihan E = 16.640 di atas.</li>
    <li>Bandingkan efeknya jika dana 16.640 baru disetorkan 2 tahun kemudian (t = 4).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Diasumsikan dana E tersedia tunai saat periode tenggang selesai.</p>

  <h4>Keterkaitan</h4>
  <p>Strategi penataan utang berlanjut ke konsolidasi dua pinjaman berbeda bunga di subbab 17D.</p>

  </details>

  <details>
  <summary><h3>D. Menggabungkan dua pinjaman berbeda bunga menjadi satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suku bunga efektif ekuivalen hasil penggabungan (konsolidasi) dua utang berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjumlahkan dua pokok menjadi L_tot = L_1 + L_2 dan dua cicilan menjadi R_tot = R_1 + R_2.</li>
    <li>Suku bunga efektif gabungan i_eq bukan rata-rata aritmetika sederhana, melainkan rata-rata tertimbang melalui persamaan anuitas.</li>
    <li>Berguna sebagai patokan saat mencari satu pinjaman konsolidasi baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L_1 + L_2 = (R_1 + R_2) · a_{n, i_eq} (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total pokok dan total angsuran saat ini, lalu selesaikan i_eq secara numerik; setiap tawaran konsolidasi baru wajib memberi bunga di bawah i_eq.</p>
  <ul>
    <li>Hitung R_1 dan R_2 untuk masing-masing pinjaman pada tenor pembanding sama.</li>
    <li>Jumlahkan L_tot dan R_tot.</li>
    <li>Cari i_eq dengan interpolasi atau fungsi RATE(n, -R_tot, L_tot).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman 1: 60.000 (10%, 4 thn) + Pinjaman 2: 40.000 (12%, 4 thn) memberi total cicilan 32.097,63/tahun. Suku bunga efektif gabungan adalah i_eq = 10,80%.</p>
  <ul>
    <li>Bandingkan i_eq tersebut dengan rata-rata tertimbang sederhana (0,6×10% + 0,4×12% = 10,80%).</li>
    <li>Apakah tawaran konsolidasi satu bank berbunga 10,5% tanpa provisi layak diambil?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menyederhanakan kedua utang agar memiliki sisa tenor n yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca beralih dari topik pinjaman ke valuasi obligasi dan penyusutan di subbab 17E.</p>

  </details>

  <details>
  <summary><h3>E. Batas peralihan ke valuasi obligasi dan penyusutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterkaitan matematika amortisasi pinjaman dengan valuasi obligasi dan jadwal penyusutan aset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Amortisasi premi/diskonto obligasi memakai prinsip bunga efektif yang identik dengan amortisasi utang.</li>
    <li>Perbedaannya terletak pada arus kas: obligasi membayar kupon tetap lalu melunasi nominal di akhir (mirip balloon).</li>
    <li>Jadwal penyusutan (depreciation) membagi harga perolehan aset tetap sebagai beban akuntansi, bukan arus kas utang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Obligasi: P = Fr · a_{n,i} + C · v^n (identik struktur dengan persamaan balloon Bab 10C) (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai perbedaan istilah: pokok pinjaman menjadi nilai buku obligasi, bunga menjadi kupon/biaya bunga efektif, dan sisa saldo nol menjadi penebusan nominal.</p>
  <ul>
    <li>Petakan variabel (L, R, i, B_t) ke konteks obligasi (P, Fr, y, BV_t).</li>
    <li>Pisahkan laporan arus kas utang dari beban penyusutan non-kas pada analisis pajak.</li>
    <li>Rujuk buku lanjutan cabang 03 untuk pendalaman obligasi dan penyusutan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Struktur obligasi 5 tahun kupon 8% (nilai nominal 100.000) sama persis secara matematis dengan pinjaman balloon 100.000 dengan bunga saja.</p>
  <ul>
    <li>Identifikasi satu perbedaan utama antara jadwal penyusutan garis lurus dan skedul pokok tetap.</li>
    <li>Lanjutkan ke Bab 18 untuk kajian kasus terpadu lima tahun.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Batas cakupan berakhir pada pengantar konseptual; perhitungan obligasi &amp; penyusutan penuh berada di Buku 11–12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai jembatan terakhir menuju kajian kasus menyeluruh pada Bab 18.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Pinjaman Usaha Lima Tahun</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh keterampilan Buku 10 dalam satu kajian kasus kredit modal kerja usaha lima tahun beserta skenario intervensi dan uji tekanan. Rujukan: <a href="https://www.actexmadriver.com/samples/ACTEX_2FM-ACT-882216_sample_12-18-17.pdf">Broverman (2017)</a>; <a href="https://jzhong-csula.github.io/math4050/">Vaaler, Harper, &amp; Daniel (2019)</a>; <a href="https://api.pageplace.de/preview/DT0400.9781292400549_A41609095/preview-9781292400549_A41609095.pdf">Zutter &amp; Smart (2022)</a>.</p>

  <details>
  <summary><h3>A. Spesifikasi kredit modal kerja dan pilihan skema</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter kontrak kredit modal kerja 5 tahun dan memilih skema amortisasi dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Plafon pinjaman L = 100.000, suku bunga efektif tahunan i = 8%, tenor n = 5 tahun.</li>
    <li>Pembayaran dilakukan tahunan di akhir periode (ordinary annuity).</li>
    <li>Skema dasar menggunakan amortisasi angsuran tetap agar beban arus kas usaha mudah diprediksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R = 100.000 / a_{5, 0,08} = 25.045,65 (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tidak ada provisi pemotongan awal sehingga dana bersih NP = L = 100.000 sebelum menyusun skedul.</p>
  <ul>
    <li>Tetapkan tujuan penggunaan dana modal kerja dan kapasitas bayar usaha.</li>
    <li>Pilih skema angsuran tetap sebagai skenario dasar (baseline).</li>
    <li>Catat parameter lengkap untuk diuji terhadap intervensi ekstra (18C) dan kenaikan bunga (18D).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan L = 100.000, i = 8%, dan n = 5, cicilan tahunan tetap sebesar R = 25.045,65 dan total bunga dasar diproyeksikan sebesar 25.228,23.</p>
  <ul>
    <li>Hitung rasio total bunga terhadap pokok awal (25,23%).</li>
    <li>Siapkan templat lima kolom kosong untuk diisi pada subbab 18B.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu fasilitas kredit tunggal dalam mata uang rupiah.</p>

  <h4>Keterkaitan</h4>
  <p>Spesifikasi dasar ini menjadi fondasi penyusunan tabel penuh di subbab 18B.</p>

  </details>

  <details>
  <summary><h3>B. Penyusunan skedul amortisasi penuh dan audit 4 identitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan tabel amortisasi lengkap t = 0..5 dan memverifikasi keempat gerbang audit Bab 16.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung berturut-turut I_t, P_t, dan B_t dari baris 1 hingga baris 5.</li>
    <li>Sesuaikan baris ke-5 bila timbul galat pembulatan sen.</li>
    <li>Audit jumlah pokok, jumlah bunga, rasio pertumbuhan pokok, dan saldo penutup.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit wajib: ΣP_t = 100.000,00; ΣI_t = 5R - 100.000; P_t/P_{t-1} = 1,08; B_5 = 0,00 (Vaaler, Harper, &amp; Daniel, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris t = 1..5 lengkap, lalu isi baris total di kaki tabel untuk menguji keempat identitas secara bersamaan.</p>
  <ul>
    <li>Baris 1: I_1 = 8.000,00; P_1 = 17.045,65; B_1 = 82.954,35.</li>
    <li>Baris 2: I_2 = 6.636,35; P_2 = 18.409,30; B_2 = 64.545,05.</li>
    <li>Baris 5: tutup saldo tepat pada B_5 = 0,00.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada akhir tahun ke-2 saldo tepat B_2 = 64.545,06. Total pokok ΣP_t = 100.000,00 dan total bunga ΣI_t = 25.228,23 — lulus penuh 4 identitas audit.</p>
  <ul>
    <li>Verifikasi rasio P_2 / P_1 = 18.409,30 / 17.045,65 = 1,0800.</li>
    <li>Periksa saldo prospektif B_2 = R · a_{3, 0,08}.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan skenario dasar tanpa gangguan arus kas maupun perubahan bunga.</p>

  <h4>Keterkaitan</h4>
  <p>Saldo B_2 dari tabel teraudit ini dipakai pada kedua skenario perubahan di 18C dan 18D.</p>

  </details>

  <details>
  <summary><h3>C. Skenario intervensi: setoran ekstra Rp20.000 di akhir tahun ke-2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi dampak penyetoran surplus usaha 20.000 pada t = 2 dengan opsi recasting (tenor tetap 5 tahun).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo reguler B_2 berkurang langsung menjadi B_2* = B_2 - 20.000.</li>
    <li>Sisa tenor 3 tahun dipertahankan sehingga cicilan tahun 3–5 turun.</li>
    <li>Mengurangi beban bunga sekaligus memperlonggar likuiditas usaha.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_baru = (B_2 - 20.000) / a_{3, 0,08} (Zutter &amp; Smart, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan 20.000 dari saldo B_2 hasil 18B, lalu hitung ulang cicilan tetap untuk 3 tahun tersisa dan hitung total bunga baru.</p>
  <ul>
    <li>Hitung B_2* = B_2 - 20.000.</li>
    <li>Hitung R_baru untuk tahun ke-3, ke-4, dan ke-5.</li>
    <li>Hitung total bunga skenario intervensi dan bandingkan terhadap baseline 18B.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saldo turun dari 64.545,06 menjadi B_2* = 44.545,06. Cicilan tahun 3–5 turun tajam menjadi 17.284,98/tahun. Total bunga keseluruhan turun menjadi 21.946,22, menghemat 3.282,01.</p>
  <ul>
    <li>Hitung perkiraan penghematan waktu bila cicilan lama 25.045,65 dipertahankan tetap setelah setoran 20.000.</li>
    <li>Jelaskan syarat dana darurat usaha sebelum memutuskan menyetor ekstra 20.000.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya penalti pelunasan sebagian.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kontras positif terhadap skenario tekanan kenaikan bunga pada subbab 18D.</p>

  </details>

  <details>
  <summary><h3>D. Skenario tekanan: suku bunga naik menjadi 10% mulai tahun ke-3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur dampak kenaikan suku bunga +2% pada tahun 3–5 terhadap cicilan tahunan dan total bunga pinjaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi bunga mengambang naik dari 8% menjadi 10% mulai t = 3.</li>
    <li>Saldo awal rezim bunga baru adalah B_2 dari skedul dasar 18B.</li>
    <li>Kenaikan cicilan harus dapat diserap oleh margin laba usaha.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_stress = B_2 / a_{3, 0,10} (Broverman, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang anuitas untuk sisa 3 tahun menggunakan saldo B_2 dan bunga 10%, lalu hitung tambahan total biaya bunga.</p>
  <ul>
    <li>Gunakan B_2 = 64.545,05 sebagai saldo pembuka tahun ke-3.</li>
    <li>Hitung R_stress = B_2 / a_{3, 0,10}.</li>
    <li>Bandingkan total bunga skenario tekanan terhadap baseline 18B.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan bunga menjadi 10% mendorong cicilan tahun 3–5 naik dari 25.045,65 menjadi R_stress = 25.954,52 (+908,88/tahun). Total bunga keseluruhan membengkak menjadi 27.954,86 (+2.726,63).</p>
  <ul>
    <li>Hitung bagaimana setoran ekstra 20.000 di t = 2 (seperti 18C) mampu meredam dampak kenaikan bunga 10%.</li>
    <li>Tentukan berapa margin cadangan kas tahunan minimum yang harus disiapkan pemilik usaha.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kenaikan bunga hanya dimodelkan satu kali di awal tahun ke-3.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh temuan skenario dasar, intervensi, dan tekanan dirangkum pada subbab penutup 18E.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi akhir dan penutup Buku 10</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyintesis pembelajaran seluruh 18 bab menjadi panduan keputusan kredit praktis yang dapat langsung diterapkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baseline: total bunga 25.228,23 dengan cicilan stabil 25.045,65.</li>
    <li>Intervensi ekstra: menghemat bunga 3.249,21 sekaligus menurunkan cicilan tahun 3–5.</li>
    <li>Tekanan bunga: menaikkan total bunga 2.617,32 dan cicilan tahun 3–5 menjadi 25.954,53.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan kredit sehat bertumpu pada tiga pilar: audit skedul (Bab 16), bunga efektif riil (Bab 9), dan uji tekanan bunga (Bab 15 &amp; 18). Rujukan: Broverman (2017); Vaaler, Harper, &amp; Daniel (2019); Zutter &amp; Smart (2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan evaluasi: (1) pastikan biaya efektif all-in, (2) bangun &amp; audit skedul penuh, (3) siapkan cadangan kas untuk skenario tekanan +2%, dan (4) lakukan pelunasan ekstra saat likuiditas berlebih.</p>
  <ul>
    <li>Simpan tabel amortisasi teraudit sebagai acuan pemantauan saldo tiap tahun.</li>
    <li>Prioritaskan dana darurat usaha sebelum menyetorkan ekstra pokok.</li>
    <li>Lakukan tinjauan opsi refinancing setiap kali suku bunga pasar turun ≥ 1,5%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekap kajian kasus 5 tahun: baseline total bunga 25.228,23; intervensi ekstra Rp20.000 di t = 2 menurunkan total bunga ke 21.946,22; tekanan bunga 10% menaikkan total bunga ke 27.954,86.</p>
  <ul>
    <li>Refleksi penutup: susun rencana evaluasi untuk satu pinjaman aktif Anda menggunakan keempat gerbang audit Buku 10.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian materi Buku 10 (Pinjaman dan Skedul Angsuran).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup tuntas sebelum melangkah ke Buku 11 (Dana Pelunasan dan Penyusutan) pada cabang 03.</p>

  </details>

</details>
