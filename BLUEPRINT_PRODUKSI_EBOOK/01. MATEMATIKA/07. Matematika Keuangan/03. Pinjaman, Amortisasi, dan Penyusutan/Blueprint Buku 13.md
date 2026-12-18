<h1>Asuransi dan Penerapan Anuitas dalam Asuransi</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> penerapan nilai waktu uang dan anuitas pada asuransi jiwa dasar, meliputi konsep dana risiko bersama, premi bersih tunggal dan tahunan, anuitas hidup sementara, cadangan premi, perbandingan berjangka, seumur hidup, dan endowmen, evaluasi brosur polis, studi kasus perencanaan proteksi keluarga, serta nilai serah polis. Derivasi teori probabilitas formal dan sebaran acak dibahas pada cabang Probabilitas, konstruksi tabel mortalitas industri berada pada ilmu aktuaria lanjut di luar cakupan repositori ini, dan rumus dasar anuitas pasti mengikuti Buku 06 sampai Buku 08.</p>


<details>
<summary><h2>Bab 1: Gagasan asuransi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun intuisi pengumpulan dana risiko bersama, posisi premi sebagai harga perlindungan, serta pemisahan antara nilai sekarang manfaat dan hasil tabungan biasa tanpa masuk ke derivasi teori probabilitas formal.</p>

  <details>
  <summary><h3>A. Risiko dibagi bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme penyatuan dana oleh sekelompok peserta untuk menutup kerugian finansial yang hanya menimpa sebagian anggota pada satu periode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dana bersama (<em>risk pooling</em>) pada sekelompok peserta homogen.</li>
    <li>Perbedaan beban risiko individu vs beban rata-rata dalam kelompok.</li>
    <li>Syarat keberlangsungan dana: jumlah peserta memadai dan klaim tidak terjadi serentak.</li>
    <li>Kaitan langsung dengan ilustrasi kohort tetap <em>l</em><sub>0</sub> = 1.000 jiwa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dana bersama menghimpun kontribusi dari <em>l</em><sub>0</sub> peserta agar tersedia cadangan bagi <em>d</em><sub>0</sub> peserta yang mengalami peristiwa risiko pada tahun pertama. Peluang peristiwa dalam kohort dihitung sebagai rasio <em>q</em><sub>0</sub> = <em>d</em><sub>0</sub> / <em>l</em><sub>0</sub> dan peluang bertahan sebagai <em>p</em><sub>0</sub> = <em>l</em><sub>1</sub> / <em>l</em><sub>0</sub>, sehingga <em>p</em><sub>0</sub> + <em>q</em><sub>0</sub> = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika setiap peserta menanggung klaim sebesar <em>U</em> apabila peristiwa terjadi, maka kebutuhan total kelompok pada tahun pertama adalah <em>d</em><sub>0</sub> &times; <em>U</em>. Tanpa memperhitungkan bunga, iuran adil per peserta adalah (<em>d</em><sub>0</sub> / <em>l</em><sub>0</sub>) &times; <em>U</em> = <em>q</em><sub>0</sub> &times; <em>U</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kohort <em>l</em><sub>0</sub> = 1.000 orang menghadapi <em>d</em><sub>0</sub> = 10 klaim sebesar <em>U</em> = Rp100.000.000 pada tahun pertama. Total klaim mencapai Rp1.000.000.000, sehingga iuran dasar tanpa bunga sebesar Rp1.000.000 per peserta. Latihan: jika <em>d</em><sub>0</sub> = 15 dan <em>U</em> = Rp80.000.000, hitung iuran dasar per peserta (jawaban: Rp1.200.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Materi dibatasi pada mekanisme alokasi kas kelompok sesuai ilustrasi pedagogis CEPAR (2013) dan SOA; penurunan hukum bilangan besar serta sebaran acak tetap berada pada cabang Probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan sebelum membahas premi sebagai biaya (Bab 1B) dan penyetaraan nilai waktu uang (Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap iuran dasar dikembalikan kepada peserta yang tidak mengalami klaim; dalam skema proteksi murni, iuran peserta bertahan menutup klaim peserta yang terdampak.</p>

  </details>

  <details>
  <summary><h3>B. Premi sebagai biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan premi bersih (<em>net premium</em>) yang murni mendanai manfaat dari premi kotor (<em>gross premium</em>) yang memuat biaya operasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen premi murni sebagai biaya risiko dan nilai waktu uang.</li>
    <li>Komponen beban tambahan (<em>loading</em>) untuk administrasi, komisi, dan margin.</li>
    <li>Perbedaan sifat premi asuransi murni dengan setoran tabungan berjangka.</li>
    <li>Hubungan antara frekuensi bayar premi dan nilai sekarang kewajiban.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premi bersih <em>P</em> adalah pembayaran yang nilai sekarangnya tepat sama dengan nilai sekarang manfaat yang dijanjikan. Premi kotor <em>P</em><sub>g</sub> = <em>P</em> + <em>P</em><sub>e</sub>, dengan <em>P</em><sub>e</sub> menyatakan beban biaya pengelolaan sesuai notasi Society of Actuaries (SOA, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemisahan: (1) tetapkan manfaat <em>U</em> dan tingkat bunga evaluasi <em>i</em>; (2) hitung premi bersih <em>P</em> dari persamaan nilai; (3) tambahkan beban biaya tetap maupun persentase untuk memperoleh <em>P</em><sub>g</sub>; (4) bandingkan rasio beban terhadap premi kotor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah polis berjangka 5 tahun menetapkan premi bersih tahunan <em>P</em> = Rp1.328.683 dan beban biaya Rp171.317 per tahun. Premi kotor yang dibayar pemegang polis menjadi Rp1.500.000 per tahun, sehingga porsi biaya sebesar 11,42% dari premi kotor. Latihan: jika premi bersih Rp2.400.000 dan biaya 20% dari premi kotor, hitung premi kotor (jawaban: Rp3.000.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus buku ini berada pada premi bersih berbasis anuitas dan diskonto; penetapan tarif komersial dan aturan modal perusahaan mengikuti regulasi industri serta panduan OJK (2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan gagasan dana bersama (Bab 1A) dengan perhitungan nilai sekarang manfaat tunggal pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung beban biaya 20% dari premi bersih lalu menganggapnya sama dengan 20% dari premi kotor; basis persentase harus selalu dinyatakan jelas.</p>

  </details>

  <details>
  <summary><h3>C. Contoh asuransi sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun perhitungan lengkap satu tahun pertama dengan menggabungkan rasio klaim dan faktor diskonto <em>v</em> = (1 + <em>i</em>)<sup>&minus;1</sup>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasukan premi di awal tahun (<em>t</em> = 0) dan pembayaran klaim di akhir tahun (<em>t</em> = 1).</li>
    <li>Pengaruh bunga investasi terhadap penurunan premi yang dibutuhkan.</li>
    <li>Pemeriksaan neraca dana kelompok pada akhir tahun pertama.</li>
    <li>Interpretasi saldo akhir nol sebagai kondisi impas premi bersih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor diskonto satu periode ditulis <em>v</em> = 1 / (1 + <em>i</em>). Bila klaim dibayar di akhir tahun pertama, premi bersih tunggal satu tahun adalah <em>P</em><sub>0</sub> = <em>v</em> &times; <em>q</em><sub>0</sub> &times; <em>U</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: (1) hitung <em>q</em><sub>0</sub> = <em>d</em><sub>0</sub> / <em>l</em><sub>0</sub>; (2) kalikan dengan <em>U</em> untuk memperoleh total klaim akhir tahun per peserta; (3) diskontokan dengan <em>v</em> = 1 / (1 + <em>i</em>); (4) verifikasi dengan mengalikan total premi terkumpul dengan (1 + <em>i</em>) lalu kurangi total klaim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <em>l</em><sub>0</sub> = 1.000, <em>d</em><sub>0</sub> = 10, <em>U</em> = Rp100.000.000, dan <em>i</em> = 6%, diperoleh <em>v</em> = 0,943396 dan <em>P</em><sub>0</sub> = 0,943396 &times; 0,01 &times; Rp100.000.000 = Rp943.396. Total premi awal tahun Rp943.396.226 bertumbuh 6% menjadi tepat Rp1.000.000.000 untuk melunasi 10 klaim. Latihan: hitung <em>P</em><sub>0</sub> jika <em>i</em> = 8% (jawaban: Rp925.926).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini memakai asumsi pembayaran klaim di akhir tahun kejadian sesuai standar valuasi dasar SOA (2012) dan CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan menuju premi bersih tunggal multiperiode pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mendiskontokan klaim akhir tahun sehingga premi terkumpul pada awal tahun menjadi berlebih sebesar bunga satu tahun.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan audit kewajaran numerik terhadap premi satu tahun agar bebas kesalahan skala maupun satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji batas atas: premi bersih tidak boleh melampaui <em>v</em> &times; <em>U</em>.</li>
    <li>Uji batas bawah: premi bersih bernilai positif selama <em>q</em><sub>0</sub> &gt; 0.</li>
    <li>Uji sensitivitas arah: kenaikan bunga <em>i</em> menurunkan premi bersih.</li>
    <li>Pemeriksaan keseimbangan dana kohort pada <em>t</em> = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan keseimbangan satu periode berbunyi <em>l</em><sub>0</sub> &times; <em>P</em><sub>0</sub> &times; (1 + <em>i</em>) = <em>d</em><sub>0</sub> &times; <em>U</em>. Selisih kedua ruas selain akibat pembulatan rupiah menandakan kekeliruan input.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah periksa: (1) pastikan 0 &le; <em>q</em><sub>0</sub> &le; 1; (2) cek nilai <em>v</em> berada di antara 0 dan 1 untuk <em>i</em> &gt; 0; (3) bandingkan <em>P</em><sub>0</sub> terhadap iuran tanpa bunga <em>q</em><sub>0</sub> &times; <em>U</em>; (4) verifikasi saldo kas akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Bab 1C, iuran tanpa bunga adalah Rp1.000.000 dan <em>P</em><sub>0</sub> = Rp943.396. Karena 0 &lt; Rp943.396 &lt; Rp1.000.000 &lt; Rp94.339.623 (= <em>vU</em>), hasil lolos uji kewajaran. Latihan: jika seseorang memperoleh <em>P</em><sub>0</sub> = Rp1.060.000 pada <em>i</em> = 6% dan <em>q</em><sub>0</sub> = 0,01, identifikasi kesalahannya (jawaban: mengalikan dengan 1 + <em>i</em> alih-alih membagi).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur audit hanya memakai aljabar deterministik atas data kohort ilustrasi sesuai Millersville University (2020).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kebiasaan pemeriksaan yang akan diperluas pada tabel cadangan multiperiode di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil kalkulator yang lebih besar daripada nilai klaim tanpa bunga padahal tingkat bunga bernilai positif.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan paket soal singkat satu periode untuk memantapkan konversi rasio klaim dan diskonto.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi besar uang pertanggungan <em>U</em> pada tingkat bunga tetap.</li>
    <li>Variasi tingkat bunga evaluasi <em>i</em> pada kohort tetap.</li>
    <li>Pencarian nilai uang pertanggungan maksimum dari anggaran premi tertentu.</li>
    <li>Konversi premi bersih ke premi kotor dengan beban proporsional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari <em>P</em><sub>0</sub> = <em>v q</em><sub>0</sub> <em>U</em>, besar uang pertanggungan yang dapat dibeli oleh premi bersih <em>P</em><sub>0</sub> adalah <em>U</em> = <em>P</em><sub>0</sub> (1 + <em>i</em>) / <em>q</em><sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan tiap soal dengan menuliskan empat baris wajib: diketahui, rumus, substitusi numerik, dan pemeriksaan arah serta satuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: anggaran premi bersih Rp1.500.000, <em>q</em><sub>0</sub> = 0,012, dan <em>i</em> = 5%. Uang pertanggungan maksimum adalah <em>U</em> = 1.500.000 &times; 1,05 / 0,012 = Rp131.250.000. Latihan: hitung premi bersih jika <em>U</em> = Rp200.000.000, <em>q</em><sub>0</sub> = 0,008, dan <em>i</em> = 6% (jawaban: Rp1.509.434).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan hanya mencakup satu periode pembayaran dan satu waktu klaim sesuai lingkup Bab 1 dan rujukan SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kelancaran aljabar sebelum menghitung jumlah berbobot banyak tahun di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan rasio <em>q</em><sub>0</sub> terlalu dini menjadi dua desimal sehingga hasil pada uang pertanggungan ratusan juta meleset jauh.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan konsistensi jumlah orang hidup dan meninggal pada tabel ilustrasi multiperiode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan dasar <em>l</em><sub><em>t</em>+1</sub> = <em>l</em><sub><em>t</em></sub> &minus; <em>d</em><sub><em>t</em></sub>.</li>
    <li>Definisi peluang bertahan bersyarat <em>p</em><sub><em>t</em></sub> = <em>l</em><sub><em>t</em>+1</sub> / <em>l</em><sub><em>t</em></sub>.</li>
    <li>Definisi peluang bertahan kumulatif <sub><em>t</em></sub><em>p</em><sub>0</sub> = <em>l</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>.</li>
    <li>Pengecekan bahwa jumlah kematian kumulatif sama dengan selisih <em>l</em><sub>0</sub> &minus; <em>l</em><sub><em>n</em></sub>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel ilustrasi 5 tahun yang digunakan di seluruh buku ini, <em>l</em> = [1.000, 990, 978, 964, 948, 930] dan <em>d</em> = [10, 12, 14, 16, 18]. Peluang meninggal pada tahun ke-(<em>t</em>+1) dari awal polis ditulis <sub><em>t</em>|</sub><em>q</em><sub>0</sub> = <em>d</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi tabel: (1) pastikan deret <em>l</em><sub><em>t</em></sub> tidak naik; (2) periksa <em>l</em><sub>0</sub> &minus; <em>l</em><sub><em>n</em></sub> = &sum; <em>d</em><sub><em>t</em></sub>; (3) periksa jumlah peluang seluruh kejadian eksklusif (&sum; <em>d</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>) + (<em>l</em><sub><em>n</em></sub> / <em>l</em><sub>0</sub>) = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel buku ini: &sum; <em>d</em><sub><em>t</em></sub> = 10 + 12 + 14 + 16 + 18 = 70, dan <em>l</em><sub>0</sub> &minus; <em>l</em><sub>5</sub> = 1.000 &minus; 930 = 70. Peluang bertahan 5 tahun adalah <sub>5</sub><em>p</em><sub>0</sub> = 0,930. Latihan: hitung peluang hidup hingga <em>t</em> = 3 lalu meninggal pada tahun ke-4 (jawaban: <em>d</em><sub>3</sub> / <em>l</em><sub>0</sub> = 0,016).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel ini bersifat ilustrasi pedagogis murni dan bukan tabel mortalitas industri resmi; konstruksi tabel mortalitas riil dibahas pada ilmu aktuaria lanjut sebagaimana dijelaskan CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Tabel <em>l</em> dan <em>d</em> ini dipakai ulang secara konsisten pada Bab 2 sampai Bab 19 agar seluruh contoh terhubung.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan peluang meninggal bersyarat <em>q</em><sub><em>t</em></sub> = <em>d</em><sub><em>t</em></sub> / <em>l</em><sub><em>t</em></sub> dengan peluang meninggal tertunda dari awal <em>d</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Premi bersih tunggal</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas perhitungan satu periode ke horison multiperiode dengan menjumlahkan nilai sekarang setiap kemungkinan klaim di masa depan.</p>

  <details>
  <summary><h3>A. Nilai sekarang manfaat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus premi bersih tunggal (<em>Net Single Premium</em> / NSP) untuk manfaat kematian berjangka dan manfaat bertahan murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan terbobot faktor diskonto <em>v</em><sup><em>t</em>+1</sup> dan peluang klaim <em>d</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>.</li>
    <li>Notasi standar aktuaria <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> untuk berjangka dan <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub> untuk endowmen murni.</li>
    <li>Peran sifat aditif nilai sekarang pada kontrak gabungan.</li>
    <li>Alasan pembayaran sekaligus di <em>t</em> = 0 membuat premi tunggal lebih kecil dari total manfaat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premi bersih tunggal berjangka <em>n</em> tahun per satu satuan manfaat ditulis <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> = &sum;<sub><em>t</em>=0</sub><sup><em>n</em>&minus;1</sup> (<em>d</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>) <em>v</em><sup><em>t</em>+1</sup>. Manfaat bertahan murni (<em>pure endowment</em>) ditulis <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub> = (<em>l</em><sub><em>n</em></sub> / <em>l</em><sub>0</sub>) <em>v</em><sup><em>n</em></sup> sesuai notasi CEPAR (2013) dan SOA (2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel lima kolom untuk <em>t</em> = 0 sampai <em>n</em> &minus; 1: tahun bayar (<em>t</em>+1), jumlah klaim <em>d</em><sub><em>t</em></sub>, rasio <em>d</em><sub><em>t</em></sub>/<em>l</em><sub>0</sub>, faktor diskonto <em>v</em><sup><em>t</em>+1</sup>, dan hasil kali keduanya. Jumlahkan kolom terakhir untuk memperoleh NSP per rupiah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <em>l</em> = [1.000, 990, 978, 964, 948, 930], <em>d</em> = [10, 12, 14, 16, 18], dan <em>i</em> = 6%, diperoleh <em>A</em><sup>1</sup><sub>40:5</sub> = 0,057993 dan <sub>5</sub><em>E</em><sub>40</sub> = 0,694950. Untuk <em>U</em> = Rp100.000.000, NSP berjangka sebesar Rp5.799.274 dan NSP endowmen murni Rp69.495.010. Latihan: hitung kontribusi tahun pertama saja pada NSP berjangka (jawaban: Rp943.396).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembayaran manfaat dianggap di akhir tahun kematian; model waktu kontinu atau pembayaran segera setelah kematian berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus inti untuk Bab 6 (berjangka), Bab 8 (endowmen), dan pembilang premi tahunan pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh pangkat faktor diskonto <em>v</em><sup><em>t</em></sup> alih-alih <em>v</em><sup><em>t</em>+1</sup> untuk klaim yang baru dibayar di akhir tahun ke-(<em>t</em>+1).</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan satu contoh menyeluruh perhitungan premi bersih tunggal endowmen 5 tahun sebagai penjumlahan dua komponen terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan arus kas klaim kematian (akhir tahun 1 hingga 5) dan manfaat hidup (akhir tahun 5).</li>
    <li>Perhitungan suku demi suku menggunakan tabel ilustrasi baku.</li>
    <li>Penjumlahan menjadi NSP endowmen penuh <em>A</em><sub>40:5</sub>.</li>
    <li>Perbandingan NSP endowmen dengan nilai sekarang pembayaran pasti <em>U</em> &times; <em>v</em><sup>5</sup>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asuransi endowmen <em>n</em> tahun membayar <em>U</em> saat kematian dalam <em>n</em> tahun atau saat peserta masih hidup pada akhir tahun ke-<em>n</em>, sehingga <em>A</em><sub><em>x</em>:<em>n</em></sub> = <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> + <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung komponen berjangka <em>U</em> &times; <em>A</em><sup>1</sup><sub>40:5</sub>; (2) hitung komponen bertahan murni <em>U</em> &times; <sub>5</sub><em>E</em><sub>40</sub>; (3) jumlahkan; (4) bandingkan terhadap <em>U</em> &times; <em>v</em><sup>5</sup> sebagai cek batas bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>U</em> = Rp100.000.000 dan <em>i</em> = 6%: komponen berjangka = Rp5.799.274, komponen endowmen murni = Rp69.495.010, sehingga NSP endowmen = Rp75.294.284. Bandingkan dengan nilai sekarang pasti 100.000.000 &times; (1,06)<sup>&minus;5</sup> = Rp74.725.817; selisih Rp568.467 mencerminkan kemungkinan klaim dibayar lebih awal dari tahun ke-5. Latihan: sebutkan mengapa <em>A</em><sub>40:5</sub> &gt; <em>v</em><sup>5</sup> (jawaban: klaim kematian dibayar lebih awal sehingga terdiskonto lebih sedikit).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengacu pada prinsip nilai sekarang diskret CEPAR (2013) dan Millersville University (2020).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung premi tunggal dengan struktur produk endowmen yang diulas lebih dalam pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira endowmen penuh membayar dua kali lipat jika peserta hidup; sebenarnya manfaat dibayar tepat satu kali, baik karena meninggal maupun karena mencapai jatuh tempo.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tiga uji identitas cepat untuk memastikan nilai NSP tidak melanggar batas matematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji ketaksamaan <em>v</em><sup><em>n</em></sup> &lt; <em>A</em><sub><em>x</em>:<em>n</em></sub> &lt; 1 untuk <em>i</em> &gt; 0.</li>
    <li>Uji proporsi <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> &lt; (1 &minus; <sub><em>n</em></sub><em>p</em><sub>0</sub>) &times; <em>v</em>.</li>
    <li>Uji sensitivitas arah saat tingkat bunga naik atau turun.</li>
    <li>Uji penjumlahan rasio peluang seluruh tahun tepat sama dengan 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polis berjangka dengan total peluang klaim <em>Q</em> = 1 &minus; <sub><em>n</em></sub><em>p</em><sub>0</sub>, nilai NSP per rupiah selalu berada di antara <em>Q v</em><sup><em>n</em></sup> dan <em>Q v</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas bawah dan atas dengan kalkulator biasa, lalu pastikan angka NSP jatuh tegas di dalam selang tersebut. Ulangi untuk komponen bertahan murni menggunakan <sub><em>n</em></sub><em>p</em><sub>0</sub> <em>v</em><sup><em>n</em></sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <em>Q</em> = 0,07 dan <em>i</em> = 6%, batas bawah 0,07 &times; 0,747258 = 0,052308 dan batas atas 0,07 &times; 0,943396 = 0,066038. Nilai <em>A</em><sup>1</sup><sub>40:5</sub> = 0,057993 lolos karena berada di tengah selang. Latihan: cek apakah nilai NSP endowmen Rp72.000.000 masuk akal untuk <em>U</em> = Rp100.000.000 dan <em>i</em> = 6% (jawaban: tidak, karena di bawah batas bawah Rp74.725.817).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas matematis berlaku untuk seluruh distribusi kematian diskret positif selama <em>i</em> &gt; 0 (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi daftar periksa wajib sebelum melangkah ke latihan soal di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa perhitungan satu baris tanpa menguji apakah hasil total berada di antara batas atas dan batas bawah teoretis.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum interpretasi finansial premi bersih tunggal serta alasan jarangnya produk premi tunggal dipilih untuk proteksi jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi NSP sebagai harga pokok ekonomi tanpa biaya administrasi.</li>
    <li>Perbandingan beban kas awal premi tunggal terhadap premi berkala.</li>
    <li>Kaitan langsung NSP dengan nilai sekarang anuitas pada Bab 3.</li>
    <li>Kesiapan memilih rumus yang tepat antara berjangka, murni, dan endowmen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NSP menyatukan dua kekuatan sekaligus: efek diskonto bunga majemuk yang mengecilkan beban saat ini, dan probabilitas kejadian yang menentukan seberapa sering manfaat dibayarkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkum dalam tiga pertanyaan sebelum menghitung: kapan uang dibayar, syarat apa yang memicu pembayaran, dan berapa tingkat bunga yang dipakai untuk mendiskontokannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>U</em> = Rp100.000.000 dan <em>i</em> = 6%, proteksi kematian murni 5 tahun hanya butuh NSP Rp5.799.274, sedangkan manfaat endowmen penuh butuh Rp75.294.284 karena 93% peserta masih hidup dan pasti menerima Rp100.000.000 di akhir tahun ke-5. Latihan: jelaskan mengapa selisih kedua NSP mencapai Rp69.495.010 (jawaban: itu tepat nilai NSP endowmen murni).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berfokus pada sifat premi bersih sesuai rujukan CEPAR (2013), bukan rekomendasi pemilihan produk komersial pribadi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan mengantar pembaca menuju rangkaian pembayaran berkala pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan harga proteksi murni dengan harga produk tabungan karena tidak memisahkan peluang hidup dan peluang meninggal.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kembali bobot <em>d</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub> terhadap <em>l</em><sub>5</sub> / <em>l</em><sub>0</sub> agar total bobot dalam rumus NSP akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan tiap baris kematian tertunda <sub><em>t</em>|</sub><em>q</em><sub>0</sub>.</li>
    <li>Identitas <sub><em>t</em>|</sub><em>q</em><sub>0</sub> = <sub><em>t</em></sub><em>p</em><sub>0</sub> &times; <em>q</em><sub><em>t</em></sub>.</li>
    <li>Rekonsiliasi selisih pembulatan pada penjumlahan peluang.</li>
    <li>Dampak kesalahan satu baris peluang terhadap NSP rupiah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang tertunda dapat ditulis sebagai hasil kali peluang bertahan sampai awal tahun ke-(<em>t</em>+1) dengan peluang meninggal di tahun tersebut: <sub><em>t</em>|</sub><em>q</em><sub>0</sub> = <sub><em>t</em></sub><em>p</em><sub>0</sub> &times; <em>q</em><sub><em>t</em></sub> = (<em>l</em><sub><em>t</em></sub>/<em>l</em><sub>0</sub>)(<em>d</em><sub><em>t</em></sub>/<em>l</em><sub><em>t</em></sub>) = <em>d</em><sub><em>t</em></sub>/<em>l</em><sub>0</sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil perkalian <sub><em>t</em></sub><em>p</em><sub>0</sub> &times; <em>q</em><sub><em>t</em></sub> dengan nilai langsung <em>d</em><sub><em>t</em></sub>/<em>l</em><sub>0</sub> pada setiap baris tabel untuk mendeteksi salah baca kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tahun ke-3 (<em>t</em> = 2): <sub>2</sub><em>p</em><sub>0</sub> = 978/1.000 = 0,978 dan <em>q</em><sub>2</sub> = 14/978 &approx; 0,014315. Hasil kalinya tepat 0,014 = <em>d</em><sub>2</sub>/<em>l</em><sub>0</sub>. Latihan: verifikasi tahun ke-5 (<em>t</em> = 4) dengan cara yang sama (jawaban: 0,948 &times; 18/948 = 0,018).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tabel ilustrasi diskret tetap mengikuti definisi CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kekeliruan serupa saat menyusun tabel anuitas hidup di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan <em>q</em><sub><em>t</em></sub> langsung dengan <em>v</em><sup><em>t</em>+1</sup> tanpa menyertakan peluang bertahan <sub><em>t</em></sub><em>p</em><sub>0</sub> sampai awal tahun tersebut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Anuitas hidup pengantar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan rangkaian pembayaran berkala yang bergantung pada kelangsungan hidup penerima atau pembayar premi, dengan tetap bertumpu pada rumus anuitas pasti dari Buku 06–08.</p>

  <details>
  <summary><h3>A. Pembayaran bergantung hidup seseorang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan anuitas pasti (<em>annuity-certain</em>) dari anuitas hidup (<em>life annuity</em>) baik versi awal periode (<em>due</em>) maupun akhir periode (<em>immediate</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri utama anuitas hidup: pembayaran berhenti segera bila individu meninggal.</li>
    <li>Perbedaan waktu pembayaran <em>annuity-due</em> (<em>t</em> = 0..<em>n</em>&minus;1) dan <em>annuity-immediate</em> (<em>t</em> = 1..<em>n</em>).</li>
    <li>Alasan premi berkala memakai <em>annuity-due</em> (dibayar di awal tahun).</li>
    <li>Hubungan nilai anuitas hidup terhadap anuitas pasti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang anuitas hidup sementara awal periode sebesar Rp1 per tahun selama maksimal <em>n</em> tahun ditulis <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> = &sum;<sub><em>t</em>=0</sub><sup><em>n</em>&minus;1</sup> (<em>l</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>) <em>v</em><sup><em>t</em></sup>. Versi akhir periode ditulis <em>a</em><sub><em>x</em>:<em>n</em></sub> = &sum;<sub><em>t</em>=1</sub><sup><em>n</em></sup> (<em>l</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>) <em>v</em><sup><em>t</em></sup> (CEPAR, 2013; SOA, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan dengan anuitas pasti pada Buku 06–08, kalikan setiap suku <em>v</em><sup><em>t</em></sup> dengan faktor peluang bertahan <sub><em>t</em></sub><em>p</em><sub>0</sub> = <em>l</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>. Karena <sub><em>t</em></sub><em>p</em><sub>0</sub> &le; 1, nilai anuitas hidup selalu &le; anuitas pasti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>i</em> = 6% dan <em>n</em> = 5 tahun, anuitas pasti awal periode bernilai 4,465106 sedangkan anuitas hidup sementara awal periode (dengan tabel ilustrasi) bernilai <em>&auml;</em><sub>40:5</sub> = 4,364677. Selisih 0,100429 berasal dari peserta yang meninggal sebelum seluruh lima kali bayar selesai. Latihan: cek apakah <em>a</em><sub>40:5</sub> pasti lebih kecil dari <em>&auml;</em><sub>40:5</sub> (jawaban: ya, karena suku <em>t</em> = 0 bernilai 1 hilang dan diganti suku <em>t</em> = 5 sebesar <sub>5</sub><em>E</em><sub>40</sub> = 0,694950).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep dasar anuitas pasti mengikuti Buku 06–08 dan Millersville University (2020); buku ini hanya menambahkan pembobot peluang bertahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penyebut utama pada persamaan nilai premi tahunan di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pembilang manfaat dengan tabel peluang hidup tetapi memakai penyebut anuitas pasti sehingga premi tahunan menjadi terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>B. Contoh tabel sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel baris demi baris untuk menghitung <em>&auml;</em><sub>40:5</sub> dan <em>a</em><sub>40:5</sub> dari tabel kohort buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom indeks waktu <em>t</em>, peserta hidup <em>l</em><sub><em>t</em></sub>, rasio <sub><em>t</em></sub><em>p</em><sub>0</sub>, dan faktor diskonto <em>v</em><sup><em>t</em></sup>.</li>
    <li>Pembentukan kolom nilai sekarang berbobot <sub><em>t</em></sub><em>p</em><sub>0</sub> &times; <em>v</em><sup><em>t</em></sup>.</li>
    <li>Penjumlahan untuk indeks 0..4 (awal periode) dan indeks 1..5 (akhir periode).</li>
    <li>Penggunaan hubungan cepat <em>a</em><sub>40:5</sub> = <em>&auml;</em><sub>40:5</sub> &minus; 1 + <sub>5</sub><em>E</em><sub>40</sub>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan antara anuitas hidup akhir dan awal periode sementara adalah <em>a</em><sub><em>x</em>:<em>n</em></sub> = <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> &minus; 1 + <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub>, karena keduanya berbagi suku <em>t</em> = 1 sampai <em>n</em> &minus; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun enam baris (<em>t</em> = 0 sampai 5), hitung nilai <sub><em>t</em></sub><em>E</em><sub>40</sub> = (<em>l</em><sub><em>t</em></sub>/<em>l</em><sub>0</sub>) <em>v</em><sup><em>t</em></sup> pada tiap baris, lalu jumlahkan lima baris pertama untuk <em>&auml;</em><sub>40:5</sub> dan lima baris terakhir untuk <em>a</em><sub>40:5</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil lima baris pertama (<em>t</em> = 0..4): 1,000000 + 0,933962 + 0,870417 + 0,809393 + 0,750905 = 4,364677. Baris <em>t</em> = 5 bernilai 0,694950. Maka <em>a</em><sub>40:5</sub> = 4,364677 &minus; 1 + 0,694950 = 4,059627. Latihan: kalikan <em>a</em><sub>40:5</sub> dengan pembayaran manfaat Rp20.000.000/tahun (jawaban: Rp81.192.540).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh perhitungan memakai pembulatan tampilan enam desimal dengan ketelitian penuh internal sesuai praktik SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Tabel ini langsung dipakai kembali saat membandingkan anuitas pasti vs hidup di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku <em>t</em> = 5 ke dalam perhitungan <em>&auml;</em><sub>40:5</sub> sehingga jumlah pembayaran menjadi enam kali bukan lima kali.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kelebihan atau kekurangan satu suku waktu dalam perhitungan anuitas hidup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung tepat banyaknya suku (harus sama dengan <em>n</em>).</li>
    <li>Pastikan suku pertama untuk <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> selalu bernilai 1.</li>
    <li>Verifikasi bahwa <em>a</em><sub><em>x</em>:<em>n</em></sub> &lt; <em>a</em><sub><em>n</em>|<em>i</em></sub> dan <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> &lt; <em>&auml;</em><sub><em>n</em>|<em>i</em></sub>.</li>
    <li>Cek identitas selisih <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> &minus; <em>a</em><sub><em>x</em>:<em>n</em></sub> = 1 &minus; <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas verifikasi berbunyi <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> &minus; <em>a</em><sub><em>x</em>:<em>n</em></sub> = 1 &minus; <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub>. Nilai ruas kiri dan kanan harus cocok hingga enam angka desimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tiga cek cepat: cek cacah suku, cek batas atas anuitas pasti, dan cek identitas selisih terhadap <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 3B: 4,364677 &minus; 4,059627 = 0,305050. Ruas kanan: 1 &minus; 0,694950 = 0,305050. Cocok sempurna. Anuitas pasti <em>a</em><sub>5|6%</sub> = 4,212364 &gt; 4,059627. Latihan: bila seorang siswa memperoleh <em>&auml;</em><sub>40:5</sub> = 4,62, sebutkan kesalahan paling mungkin (jawaban: salah menaruh pangkat bunga atau melebihi anuitas pasti 4,465106).</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas selisih berlaku pada seluruh tabel hidup deterministik (CEPAR, 2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan wajib sebelum membentuk premi tahunan di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> = (1 + <em>i</em>) <em>a</em><sub><em>x</em>:<em>n</em></sub> seperti pada anuitas pasti; identitas ini tidak berlaku untuk anuitas hidup sementara karena faktor peluang bertahan di tiap ujung berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak praktis adanya peluang hidup pada nilai tunai pendapatan pensiun maupun premi berkala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan nilai sekarang anuitas hidup menyebabkan premi berkala lebih tinggi per satuan manfaat.</li>
    <li>Perbedaan sudut pandang: penerima manfaat pensiun (<em>annuitant</em>) vs pembayar premi polis.</li>
    <li>Risiko umur panjang (<em>longevity risk</em>) ditanggung oleh penyedia anuitas.</li>
    <li>Kesiapan menyusun persamaan nilai antara NSP dan anuitas premi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam konteks polis asuransi jiwa, anuitas hidup awal periode mewakili arus kas premi yang masuk hanya selama pemegang polis masih hidup; makin kecil peluang bertahan, makin kecil pula nilai <em>&auml;</em><sub><em>x</em>:<em>n</em></sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tanyakan dua hal: siapa yang menerima/membayar arus kas, dan apakah pembayaran berhenti bila yang bersangkutan meninggal sebelum akhir masa kontrak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk target manfaat yang sama, jika pembayaran premi tahunan dianggap pasti selama 5 tahun (4,465106), premi tampak 2,25% lebih murah dibanding perhitungan anuitas hidup sebenarnya (4,364677). Pada polis 20 atau 30 tahun, kesenjangan ini menjadi jauh lebih besar. Latihan: jelaskan mengapa perbedaan pada masa 5 tahun usia muda relatif kecil (jawaban: karena peluang bertahan 5 tahun sangat tinggi, di atas 93%).</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan perbedaan risiko mortalitas dan risiko umur panjang sesuai panduan CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung pengantar anuitas hidup ke Bab 4 (Premi tahunan).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan faktor pengali (1 + <em>i</em>) pada anuitas hidup sementara tanpa menyesuaikan ujung <em>t</em> = 5.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan nilai acuan baku <em>&auml;</em><sub>40:5</sub>, <em>a</em><sub>40:5</sub>, <em>A</em><sup>1</sup><sub>40:5</sub>, <sub>5</sub><em>E</em><sub>40</sub>, dan <em>A</em><sub>40:5</sub> dalam satu lembar ringkasan kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan lambang dan satuan dengan rapi agar konsisten antar-bab.</li>
    <li>Pemisahan nilai per Rp1 manfaat dan nilai dalam rupiah penuh.</li>
    <li>Penyertaan asumsi tingkat bunga <em>i</em> = 6% pada header tabel.</li>
    <li>Pelacakan ulang sumber rumus pada catatan kaki.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lembar ringkasan kerja menyimpan angka dasar per satu satuan: <em>v</em> = 0,943396; <sub>5</sub><em>E</em><sub>40</sub> = 0,694950; <em>A</em><sup>1</sup><sub>40:5</sub> = 0,057993; <em>A</em><sub>40:5</sub> = 0,752943; <em>&auml;</em><sub>40:5</sub> = 4,364677; <em>a</em><sub>40:5</sub> = 4,059627.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel ringkasan satu halaman yang selalu mencantumkan tiga parameter wajib: kohort <em>l</em><sub><em>t</em></sub>, tingkat bunga <em>i</em>, dan waktu pembayaran (awal/akhir tahun).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mencatat nilai per Rp1, jika uang pertanggungan diubah dari Rp100.000.000 menjadi Rp250.000.000, seluruh nilai NSP cukup dikalikan 2,5 tanpa membangun ulang tabel. Latihan: hitung NSP endowmen 5 tahun untuk <em>U</em> = Rp250.000.000 (jawaban: Rp188.235.710).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelolaan parameter mengacu pada ketertiban valuasi aktuaria SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung sebagai rujukan cepat untuk Bab 4 hingga Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur hasil dari tingkat bunga <em>i</em> = 6% dan <em>i</em> = 5% dalam satu lembar tanpa memberi label pembeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Premi tahunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah premi bersih tunggal menjadi rangkaian premi tahunan tetap (net level premium) yang dibayar di awal setiap tahun selama tertanggung masih hidup dalam masa pembayaran.</p>

  <details>
  <summary><h3>A. Pembayaran berkala selama hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan prinsip kesetaraan (<em>equivalence principle</em>) antara nilai sekarang arus kas premi masuk dan nilai sekarang manfaat keluar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan nilai dasar: <em>P</em> &times; <em>&auml;</em> = <em>U</em> &times; <em>A</em>.</li>
    <li>Pembayaran premi tahunan dilakukan di awal tahun sehingga memakai <em>annuity-due</em>.</li>
    <li>Pemisahan antara masa pertanggungan dan masa bayar premi (bisa sama atau terbatas).</li>
    <li>Perbedaan beban premi tahunan tetap terhadap premi risiko alami tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premi bersih tahunan tetap <em>P</em> memenuhi persamaan <em>P</em> &times; <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> = <em>U</em> &times; <em>A</em><sub><em>x</em>:<em>n</em></sub>, sehingga <em>P</em> = (<em>U</em> &times; <em>A</em><sub><em>x</em>:<em>n</em></sub>) / <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> sesuai notasi SOA (2012) dan CEPAR (2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan basis manfaat (berjangka, endowmen, atau seumur hidup); (2) hitung nilai sekarang manfaat <em>U</em> &times; <em>A</em>; (3) hitung anuitas hidup awal periode <em>&auml;</em> sesuai masa bayar premi; (4) bagi keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <em>U</em> = Rp100.000.000, <em>A</em><sup>1</sup><sub>40:5</sub> = 0,057993, dan <em>&auml;</em><sub>40:5</sub> = 4,364677, premi bersih tahunan berjangka 5 tahun adalah <em>P</em><sub>berjangka</sub> = Rp5.799.274 / 4,364677 = Rp1.328.683/tahun. Untuk endowmen 5 tahun: <em>P</em><sub>endowmen</sub> = Rp75.294.284 / 4,364677 = Rp17.250.828/tahun. Latihan: cek rasio <em>P</em><sub>endowmen</sub> terhadap <em>P</em><sub>berjangka</sub> (jawaban: sekitar 12,98 kali).</p>

  <h4>Batas Cakupan</h4>
  <p>Materi terbatas pada premi bersih tahunan tetap; premi bulanan/kuartalan dengan penyesuaian fraksional dibahas sebagai catatan praktis pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan cadangan premi tahunan pada Bab 5 dan latihan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi premi bersih tunggal dengan banyaknya tahun (<em>n</em>) secara langsung tanpa memperhitungkan bunga dan peluang hidup.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan simulasi arus kas kelompok kohort <em>l</em><sub>0</sub> = 1.000 untuk premi tahunan endowmen 5 tahun hingga saldo akhir tepat nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasukan premi awal tahun hanya dari peserta yang masih hidup (<em>l</em><sub><em>t</em></sub> &times; <em>P</em>).</li>
    <li>Pertumbuhan bunga majemuk 6% atas dana tersedia sepanjang tahun.</li>
    <li>Pembayaran klaim kematian <em>d</em><sub><em>t</em></sub> &times; <em>U</em> pada akhir tiap tahun.</li>
    <li>Pembayaran manfaat hidup <em>l</em><sub>5</sub> &times; <em>U</em> pada akhir tahun ke-5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dana kelompok pada akhir tahun ke-<em>t</em> (sebelum pembayaran klaim) memenuhi <em>F</em><sub><em>t</em></sub> = (<em>F</em><sub><em>t</em>&minus;1</sub> + <em>l</em><sub><em>t</em>&minus;1</sub> <em>P</em>)(1 + <em>i</em>) &minus; <em>d</em><sub><em>t</em>&minus;1</sub> <em>U</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk tabel 5 tahun dari <em>t</em> = 1 sampai 5 dengan kolom saldo awal, premi masuk, total investasi, bunga, klaim kematian, dan saldo akhir kelompok. Pada akhir tahun ke-5, saldo akhir kelompok harus tepat sama dengan <em>l</em><sub>5</sub> &times; <em>U</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>P</em> = Rp17.250.828/tahun dan <em>U</em> = Rp100.000.000: tahun ke-1 mengumpulkan Rp17.250.828.000, bertumbuh 6% menjadi Rp18.285.877.680, dikurangi 10 klaim (Rp1.000.000.000) menyisakan dana kelompok Rp17.285.877.680 (dibagi 990 peserta hidup = Rp17.460.482 per polis). Latihan: hitung premi masuk awal tahun ke-2 (jawaban: 990 &times; Rp17.250.828 = Rp17.078.319.720).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi mengabaikan biaya operasional dan pajak sesuai ruang lingkup premi bersih SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Angka dana per polis hidup pada tiap akhir tahun langsung menjadi tabel cadangan premi pada Bab 5B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan premi tahunan dengan <em>l</em><sub>0</sub> = 1.000 pada tahun ke-2 hingga ke-5 padahal peserta yang sudah meninggal berhenti membayar premi.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi keakuratan premi tahunan dengan membandingkan total nilai sekarang premi masuk terhadap NSP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek ulang <em>P</em> &times; <em>&auml;</em><sub>40:5</sub> = <em>U</em> &times; <em>A</em><sub>40:5</sub>.</li>
    <li>Bandingkan premi tahunan tetap terhadap premi alami tahun pertama <em>P</em><sub>0</sub> = <em>v q</em><sub>0</sub> <em>U</em>.</li>
    <li>Bandingkan <em>P</em><sub>berjangka</sub> terhadap rasio sederhana NSP/<em>n</em> untuk menilai arah pengaruh bunga dan peluang hidup.</li>
    <li>Pastikan saldo dana akhir kelompok pada <em>t</em> = 5 sama dengan nol setelah manfaat jatuh tempo dibayar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polis berjangka dengan risiko kematian meningkat tiap tahun, premi tahunan tetap <em>P</em> selalu lebih tinggi daripada biaya klaim tahun pertama (<em>v q</em><sub>0</sub> <em>U</em>) namun lebih rendah daripada biaya klaim tahun terakhir (<em>v q</em><sub>4</sub> <em>U</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tiga pengujian: (1) uji perkalian balik <em>P</em> &times; <em>&auml;</em>; (2) uji posisi terhadap <em>v q</em><sub>0</sub> <em>U</em> dan <em>v q</em><sub>4</sub> <em>U</em>; (3) uji arah perubahan bila <em>i</em> naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada polis berjangka 5 tahun (<em>U</em> = Rp100.000.000, <em>i</em> = 6%): <em>v q</em><sub>0</sub> <em>U</em> = Rp943.396 dan <em>v q</em><sub>4</sub> <em>U</em> = (18/948) &times; 0,943396 &times; 100 jt = Rp1.791.258. Nilai <em>P</em> = Rp1.328.683 tepat berada di tengah keduanya. Perkalian balik: 1.328.683 &times; 4,364677 = Rp5.799.272 (selisih Rp2 karena pembulatan rupiah). Latihan: sebutkan mengapa <em>P</em> tidak mungkin Rp900.000 (jawaban: di bawah biaya klaim tahun termuda sekalipun).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode verifikasi selaras dengan panduan audit matematis SOA (2012) dan Millersville University (2020).</p>

  <h4>Keterkaitan</h4>
  <p>Membentuk disiplin pemeriksaan sebelum masuk ke cadangan premi (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap premi tahunan tetap harus sama dengan rata-rata sederhana dari biaya klaim tahun ke-1 sampai ke-5 tanpa pembobotan bunga dan bertahan hidup.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan premi tahunan tetap bagi arus kas pemegang polis maupun alasan munculnya cadangan premi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilitas anggaran tahunan bagi peserta dibanding premi alami yang melonjak di usia tua.</li>
    <li>Kelebihan bayar pada tahun-tahun awal membentuk cadangan wajib perusahaan.</li>
    <li>Kaitan kelebihan bayar awal terhadap hak nilai tunai/nilai serah pada Bab 19.</li>
    <li>Dampak masa bayar premi terbatas terhadap kenaikan besar premi tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih positif antara premi tahunan tetap yang dibayar di tahun awal dan biaya risiko aktual tahun tersebut diinvestasikan sebagai cadangan untuk menutup kekurangan premi pada tahun-tahun akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkum dengan dua poin praktis: premi tetap menghasilkan keadilan antarwaktu, dan surplus awal bukan laba perusahaan melainkan liabilitas cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada polis berjangka 5 tahun (Bab 4C), peserta tahun pertama membayar Rp1.328.683 padahal biaya risiko tahun pertama hanya Rp943.396. Kelebihan Rp385.287 (yang bertumbuh 6% dan terbagi di antara peserta hidup) menjadi cadangan Rp412.530 per polis hidup pada akhir tahun pertama. Latihan: sebutkan manfaat utama polis berjangka premi tetap dibanding premi naik tiap tahun (jawaban: kepastian anggaran dan perlindungan dari lonjakan biaya di akhir masa kontrak).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi matematis premi bersih sesuai standar CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung membuka konsep utama Bab 5 (Cadangan premi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut selisih premi awal terhadap klaim awal sebagai keuntungan bebas yang boleh langsung dibelanjakan perusahaan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan paket soal premi tahunan untuk polis berjangka, endowmen murni, dan endowmen penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung <em>P</em> untuk berbagai nilai <em>U</em> menggunakan tabel baku.</li>
    <li>Menghitung premi masa bayar terbatas (misal 3 tahun untuk manfaat 5 tahun).</li>
    <li>Menghitung premi kotor dari premi bersih dan biaya tetap/persentase.</li>
    <li>Membandingkan total nominal premi terbayar (<em>n</em> &times; <em>P</em>) dengan NSP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polis masa bayar terbatas <em>m</em> tahun (<em>m</em> &lt; <em>n</em>), premi tahunan dihitung dengan membagi NSP manfaat <em>n</em> tahun terhadap <em>&auml;</em><sub><em>x</em>:<em>m</em></sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus <em>P</em> terlebih dulu, periksa kecocokan indeks masa manfaat (<em>n</em>) dan masa bayar (<em>m</em>), baru lakukan substitusi angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: hitung premi bersih tahunan endowmen murni 5 tahun dengan <em>U</em> = Rp100.000.000 dan masa bayar 5 tahun. Jawab: <em>P</em> = Rp69.495.010 / 4,364677 = Rp15.922.143/tahun. Latihan: cek bahwa <em>P</em><sub>berjangka</sub> + <em>P</em><sub>murni</sub> tepat sama dengan <em>P</em><sub>endowmen</sub> (jawaban: 1.328.683 + 15.922.143 = 17.250.826, selisih Rp2 karena pembulatan).</p>

  <h4>Batas Cakupan</h4>
  <p>Soal menggunakan parameter tetap <em>i</em> = 6% dan tabel kohort Buku 13 (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan pra-ujian sebelum masuk ke Bab 13 (Latihan premi tahunan).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti penyebut <em>&auml;</em><sub>40:5</sub> dengan <em>&auml;</em><sub>40:3</sub> namun lupa mengubahnya kembali pada kasus bayar penuh.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi rasio <sub><em>t</em></sub><em>p</em><sub>0</sub> yang membentuk penyebut <em>&auml;</em><sub>40:5</sub> serta peluang bertahan <em>p</em><sub><em>t</em></sub> per tahun pada simulasi kelompok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara <em>l</em><sub><em>t</em></sub> dan pembayaran premi tahun ke-(<em>t</em>+1).</li>
    <li>Konfirmasi bahwa <em>l</em><sub>5</sub> tidak pernah membayar premi pada polis 5 tahun.</li>
    <li>Pengecekan rasio <em>d</em><sub><em>t</em></sub> / <em>l</em><sub><em>t</em></sub> pada setiap langkah simulasi tahunan.</li>
    <li>Audit pembulatan kumulatif pada tabel kohort.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tahunan <em>p</em><sub><em>t</em></sub> = <em>l</em><sub><em>t</em>+1</sub> / <em>l</em><sub><em>t</em></sub> menentukan proporsi polis yang bertahan hidup dan wajib menerima alokasi cadangan per polis pada akhir tahun ke-(<em>t</em>+1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua kolom sejajar: kolom peserta hidup awal tahun <em>l</em><sub><em>t</em></sub> (pembayar premi) dan kolom peserta hidup akhir tahun <em>l</em><sub><em>t</em>+1</sub> (penerima cadangan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tahun ke-1: <em>l</em><sub>0</sub> = 1.000 membayar premi, <em>d</em><sub>0</sub> = 10 menerima klaim, dan <em>l</em><sub>1</sub> = 990 membagi sisa dana kelompok sehingga <em>p</em><sub>0</sub> = 0,990 dan <em>q</em><sub>0</sub> = 0,010. Latihan: hitung <em>p</em><sub>4</sub> dan <em>q</em><sub>4</sub> pada tahun ke-5 (jawaban: 930/948 = 0,981013 dan 18/948 = 0,018987).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh angka peluang mengacu pada tabel pedagogis konsisten CEPAR (2013) dan Bab 1F.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam rumus rekursi cadangan premi di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi sisa dana kelompok akhir tahun dengan <em>l</em><sub><em>t</em></sub> (peserta awal) alih-alih <em>l</em><sub><em>t</em>+1</sub> (peserta yang masih hidup).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Cadangan premi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun konsep cadangan premi (policy reserve) secara retrospektif dan prospektif sekaligus, lengkap dengan rumus rekursi Fackler yang sangat mudah diaudit.</p>

  <details>
  <summary><h3>A. Dana yang terkumpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan cadangan premi akhir tahun ke-<em>t</em> (<sub><em>t</em></sub><em>V</em>) sebagai nilai bersih kewajiban perusahaan terhadap setiap polis yang masih aktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi prospektif: PV manfaat masa depan dikurangi PV premi masa depan.</li>
    <li>Definisi retrospektif: akumulasi premi masa lalu dikurangi akumulasi klaim masa lalu dibagi peserta bertahan.</li>
    <li>Syarat kesamaan kedua definisi: penggunaan basis bunga dan tabel hidup yang sama (premi bersih).</li>
    <li>Peran cadangan premi sebagai pembentuk nilai tunai polis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara prospektif, <sub><em>t</em></sub><em>V</em> = PV(Manfaat sisa) &minus; PV(Premi sisa). Secara rekursif (Fackler): (<sub><em>t</em>&minus;1</sub><em>V</em> + <em>P</em>)(1 + <em>i</em>) = <em>q</em><sub><em>t</em>&minus;1</sub> <em>U</em> + <em>p</em><sub><em>t</em>&minus;1</sub> <sub><em>t</em></sub><em>V</em> sesuai SOA (2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rekursi dari <sub>0</sub><em>V</em> = 0: untuk setiap tahun <em>t</em> = 1 sampai <em>n</em>, hitung <sub><em>t</em></sub><em>V</em> = [(<sub><em>t</em>&minus;1</sub><em>V</em> + <em>P</em>)(1 + <em>i</em>) &minus; <em>q</em><sub><em>t</em>&minus;1</sub> <em>U</em>] / <em>p</em><sub><em>t</em>&minus;1</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada akhir tahun ke-5 polis endowmen 5 tahun, <sub>5</sub><em>V</em> harus tepat sama dengan <em>U</em> = Rp100.000.000. Pada akhir tahun ke-5 polis berjangka 5 tahun, <sub>5</sub><em>V</em> harus tepat sama dengan Rp0. Latihan: sebutkan nilai <sub>0</sub><em>V</em> untuk setiap polis premi bersih sesaat sebelum premi pertama dibayar (jawaban: Rp0).</p>

  <h4>Batas Cakupan</h4>
  <p>Materi terbatas pada cadangan premi bersih (<em>net premium reserve</em>); penyesuaian biaya akuisisi seperti FPT atau cadangan kotor dibahas sebagai referensi pada SOA (2012) dan di luar inti buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi utama nilai serah pada Bab 19 dan kajian kasus Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cadangan polis berjangka harus terus naik sampai akhir polis; kenyataannya cadangan berjangka memuncak di tengah lalu turun kembali ke nol.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung deret lengkap cadangan akhir tahun ke-1 sampai ke-5 untuk polis endowmen dan polis berjangka dengan <em>U</em> = Rp100.000.000 dan <em>i</em> = 6%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan rumus rekursi tahun demi tahun pada polis endowmen 5 tahun.</li>
    <li>Penerapan rumus rekursi tahun demi tahun pada polis berjangka 5 tahun.</li>
    <li>Perbandingan bentuk kurva cadangan kedua jenis polis.</li>
    <li>Verifikasi titik akhir: Rp100.000.000 (endowmen) vs Rp0 (berjangka).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <em>P</em><sub>endowmen</sub> = Rp17.250.828 dan <em>P</em><sub>berjangka</sub> = Rp1.328.683 pada tabel kohort baku dan <em>i</em> = 6%, nilai cadangan rekursif per polis hidup dapat dipantau langsung tiap akhir tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan iterasi rekursi lima kali dengan menjaga ketelitian desimal penuh di memori kalkulator sebelum membulatkan ke rupiah terdekat saat menulis tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil cadangan polis endowmen (<em>t</em> = 1..5): Rp17.460.482; Rp36.018.455; Rp55.833.195; Rp77.088.795; dan tepat Rp100.000.000. Hasil cadangan polis berjangka (<em>t</em> = 1..5): Rp412.530; Rp641.339; Rp666.268; Rp462.575; dan tepat Rp0. Latihan: hitung besar kenaikan cadangan endowmen dari tahun ke-4 ke tahun ke-5 (jawaban: Rp22.911.205).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka diverifikasi dengan metode rekursi standar SOA (2012) tanpa biaya pengelolaan.</p>

  <h4>Keterkaitan</h4>
  <p>Angka cadangan endowmen tahun ke-5 dan tahun-tahun sebelumnya menjadi masukan langsung Bab 19 (Nilai serah).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan <sub><em>t</em></sub><em>V</em> ke ribuan rupiah di tiap langkah iterasi sehingga nilai <sub>5</sub><em>V</em> meleset dari Rp100.000.000 atau Rp0.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan uji silang metode prospektif vs retrospektif pada satu tahun tengah (<em>t</em> = 3) untuk memastikan tidak ada kesalahan rekursi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung cadangan akhir tahun ke-5 untuk memastikan batas terminal tepat.</li>
    <li>Bandingkan dengan nilai prospektif PV(sisa manfaat) &minus; PV(sisa premi).</li>
    <li>Periksa bahwa cadangan berjangka selalu positif selama 0 &lt; <em>t</em> &lt; <em>n</em> dan meningkat lalu menurun.</li>
    <li>Cek tidak ada nilai cadangan negatif pada kontrak premi tetap standar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan pemeriksaan tahun ke-<em>t</em>: <em>l</em><sub><em>t</em></sub> &times; <sub><em>t</em></sub><em>V</em> + <em>d</em><sub><em>t</em>&minus;1</sub> &times; <em>U</em> = <em>l</em><sub><em>t</em>&minus;1</sub> &times; (<sub><em>t</em>&minus;1</sub><em>V</em> + <em>P</em>)(1 + <em>i</em>). Bila selisih kedua ruas nol, baris tahun tersebut sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu baris tengah (misalnya <em>t</em> = 3), kalikan <sub>2</sub><em>V</em> + <em>P</em> dengan <em>l</em><sub>2</sub>(1+<em>i</em>), lalu kurangi klaim <em>d</em><sub>2</sub><em>U</em> dan bagi hasilnya dengan <em>l</em><sub>3</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji baris <em>t</em> = 3 polis berjangka: <em>l</em><sub>2</sub> = 978, <sub>2</sub><em>V</em> = Rp641.339, <em>P</em> = Rp1.328.683. Total dana awal = 978 &times; 1.970.022 = Rp1.926.681.516. Bertumbuh 6% menjadi Rp2.042.282.407. Dikurangi <em>d</em><sub>2</sub> = 14 klaim (Rp1.400.000.000) tersisa Rp642.282.407. Dibagi <em>l</em><sub>3</sub> = 964 menghasilkan Rp666.268. Cocok tepat. Latihan: lakukan uji serupa pada baris <em>t</em> = 4 polis berjangka (jawaban: Rp462.575).</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai kaidah audit aktuaria SOA (2012) dan CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan berantai pada soal gabungan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa ujung terminal <sub>5</sub><em>V</em> sehingga kesalahan pada tahun ke-1 tersembunyi hingga akhir tabel.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan implikasi keuangan dari profil pertumbuhan cadangan pada polis proteksi murni dibanding polis bernilai tunai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Endowmen menumpuk dana mendekati 100% uang pertanggungan di jatuh tempo.</li>
    <li>Berjangka hanya menyimpan cadangan kecil sementara untuk meratakan tarif risiko.</li>
    <li>Pemisahan tegas antara uang risiko (<em>cost of insurance</em>) dan uang tabungan.</li>
    <li>Kesiapan membaca ilustrasi polis komersial secara kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Net Amount at Risk</em> (NAR) pada tahun ke-<em>t</em> adalah selisih <em>U</em> &minus; <sub><em>t</em></sub><em>V</em>. Pada polis endowmen, NAR menyusut setiap tahun hingga nol saat jatuh tempo; pada polis berjangka, NAR tetap mendekati 100% uang pertanggungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai <sub><em>t</em></sub><em>V</em> terhadap total premi yang sudah disetor (<em>t</em> &times; <em>P</em>) pada setiap akhir tahun untuk memahami berapa besar bagian premi yang sudah terserap oleh biaya risiko dan bunga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada akhir tahun ke-3 polis endowmen, total premi yang disetor 3 &times; Rp17.250.828 = Rp51.752.484, sedangkan cadangan bersih mencapai Rp55.833.195 karena bunga 6% telah melampaui biaya risiko kematian. Pada akhir tahun ke-3 polis berjangka, total premi 3 &times; Rp1.328.683 = Rp3.986.049 namun cadangannya hanya Rp666.268. Latihan: hitung NAR polis endowmen pada akhir tahun ke-4 (jawaban: Rp22.911.205).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep NAR merujuk pada terminologi standar SOA (2012) dan relevan bagi literasi polis OJK (2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke perbandingan jenis produk pada Bab 6 sampai Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut polis berjangka mengembalikan seluruh premi di akhir kontrak seperti tabungan padahal seluruh premi sudah dipakai menutup risiko.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan bobot mortalitas <em>q</em><sub><em>t</em>&minus;1</sub> dan bertahan hidup <em>p</em><sub><em>t</em>&minus;1</sub> di rumus rekursi cocok dengan tahun berjalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan indeks: tahun ke-1 memakai <em>q</em><sub>0</sub> dan <em>p</em><sub>0</sub>, bukan <em>q</em><sub>1</sub> dan <em>p</em><sub>1</sub>.</li>
    <li>Verifikasi <em>p</em><sub><em>t</em>&minus;1</sub> + <em>q</em><sub><em>t</em>&minus;1</sub> = 1 pada setiap langkah.</li>
    <li>Pengaruh kesalahan indeks satu tahun terhadap lonjakan cadangan akhir.</li>
    <li>Penggunaan rasio bulat <em>d</em><sub><em>t</em>&minus;1</sub>/<em>l</em><sub><em>t</em>&minus;1</sub> tanpa pembulatan dini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam persamaan rekursi tahun ke-<em>t</em>, peluang bertahan <em>p</em><sub><em>t</em>&minus;1</sub> selalu menjadi pembagi agar total kewajiban klaim yang tidak dibayar tersebar tepat pada peserta yang masih hidup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan kolom <em>p</em><sub><em>t</em>&minus;1</sub> dan <em>q</em><sub><em>t</em>&minus;1</sub> secara berdampingan di samping kolom <em>t</em> dan pastikan jumlahnya tepat 1,000000 pada tiap baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tahun ke-5 (<em>t</em> = 5), indeks yang benar adalah <em>t</em> &minus; 1 = 4: <em>q</em><sub>4</sub> = 18/948 = 0,018987 dan <em>p</em><sub>4</sub> = 930/948 = 0,981013. Jumlahnya tepat 1. Latihan: bila seorang peserta memakai <em>q</em><sub>3</sub> untuk tahun ke-5, apakah <sub>5</sub><em>V</em> endowmen akan berhenti tepat di Rp100.000.000? (jawaban: tidak).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh tabel kohort diskret buku ini (CEPAR, 2013; SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah indeks yang umum terjadi pada Bab 11 (Kesalahan umum) dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>d</em><sub><em>t</em>&minus;1</sub> / <em>l</em><sub>0</sub> (peluang tertunda) di dalam rumus rekursi alih-alih <em>d</em><sub><em>t</em>&minus;1</sub> / <em>l</em><sub><em>t</em>&minus;1</sub> (peluang bersyarat).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Asuransi berjangka</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah karakteristik proteksi murni berjangka (term life insurance), efisiensi biaya premi terhadap uang pertanggungan, serta penggunaannya sebagai pelindung utang atau penghasilan.</p>

  <details>
  <summary><h3>A. Manfaat bila peristiwa terjadi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat pemicu pembayaran klaim pada asuransi berjangka <em>n</em> tahun serta ketiadaan manfaat jatuh tempo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembayaran manfaat <em>U</em> hanya terjadi jika peristiwa terjadi dalam rentang 0 sampai <em>n</em> tahun.</li>
    <li>Jika peserta masih hidup di akhir tahun ke-<em>n</em>, kontrak selesai dengan manfaat nol.</li>
    <li>Mengapa tarif premi berjangka paling efisien untuk kebutuhan proteksi besar.</li>
    <li>Perbedaan berjangka level (<em>level term</em>) vs berjangka menurun (<em>decreasing term</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polis berjangka level membayar manfaat tetap <em>U</em> untuk kematian dalam <em>n</em> tahun. Polis berjangka menurun membayar manfaat <em>U</em><sub><em>t</em></sub> yang mengecil mengikuti sisa utang atau kebutuhan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk berjangka menurun, ganti nilai konstan <em>U</em> di dalam rumus NSP dengan <em>U</em><sub><em>t</em></sub> pada tiap baris tahun ke-(<em>t</em>+1): NSP = &sum; (<em>d</em><sub><em>t</em></sub>/<em>l</em><sub>0</sub>) <em>U</em><sub><em>t</em></sub> <em>v</em><sup><em>t</em>+1</sup>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sisa utang KPR menurun linier Rp100 jt, Rp80 jt, Rp60 jt, Rp40 jt, Rp20 jt selama 5 tahun (<em>i</em> = 6%, tabel baku), nilai NSP menurun jauh di bawah Rp5.799.274 karena tahun klaim paling rawan (tahun ke-5) justru menanggung manfaat terkecil (Rp20 jt). Latihan: hitung kontribusi tahun ke-5 pada NSP berjangka menurun tersebut (jawaban: 0,018 &times; 20 jt &times; 0,747258 = Rp269.013).</p>

  <h4>Batas Cakupan</h4>
  <p>Cakupan berfokus pada premi bersih; aturan produk asuransi jiwa kredit komersial merujuk regulasi industri (OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama sebelum masuk ke asuransi seumur hidup (Bab 7) dan endowmen (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap polis berjangka yang berakhir tanpa klaim sebagai uang hilang; secara ekonomi pembeli telah menerima jasa pengalihan risiko selama <em>n</em> tahun.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara langsung biaya premi tahunan polis berjangka level 5 tahun pada dua tingkat uang pertanggungan dan dua durasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala linier premi terhadap uang pertanggungan <em>U</em> pada premi bersih.</li>
    <li>Pengaruh perpanjangan durasi polis terhadap premi tahunan.</li>
    <li>Perbandingan rasio proteksi (<em>U</em> / <em>P</em>) antar-produk.</li>
    <li>Kesesuaian polis berjangka dengan masa produktif keluarga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena premi bersih bersifat linier terhadap uang pertanggungan, menggandakan <em>U</em> tepat menggandakan <em>P</em> (asalkan beban biaya tetap tidak berubah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai acuan <em>P</em><sub>per Rp1</sub> = <em>A</em><sup>1</sup><sub>40:5</sub> / <em>&auml;</em><sub>40:5</sub> = 0,01328683 lalu kalikan dengan uang pertanggungan target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>U</em> = Rp100.000.000: <em>P</em> = Rp1.328.683/tahun (rasio proteksi 75,3 kali premi tahunan). Untuk <em>U</em> = Rp500.000.000: <em>P</em> = Rp6.643.415/tahun. Latihan: berapa uang pertanggungan berjangka 5 tahun yang dapat dibeli dengan anggaran premi bersih Rp4.000.000/tahun? (jawaban: Rp301.050.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan premi bersih tanpa diskon volume atau biaya polis tetap (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Hasil rasio proteksi ini akan disandingkan langsung dengan endowmen di Bab 8 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi premi kotor dengan faktor skala secara linier padahal biaya polis tetap tidak ikut berlipat.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi rasio klaim bersih, puncak cadangan, dan keseimbangan akhir polis berjangka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek bahwa total premi masuk seumur hidup polis lebih kecil dari uang pertanggungan <em>U</em>.</li>
    <li>Cek bahwa cadangan akhir <sub>5</sub><em>V</em> kembali ke tepat nol.</li>
    <li>Cek sensitivitas terhadap kenaikan bunga <em>i</em> (premi turun tipis karena durasi pendek).</li>
    <li>Cek kesesuaian <em>A</em><sup>1</sup><sub>40:5</sub> terhadap perkiraan kasar <em>Q</em> &times; <em>v</em><sup>3</sup>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi cepat NSP berjangka level dengan klaim tersebar merata sekitar titik tengah <em>n</em>/2 adalah <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> &approx; (1 &minus; <sub><em>n</em></sub><em>p</em><sub>0</sub>) &times; <em>v</em><sup>(<em>n</em>+1)/2</sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai eksak tabel terhadap aproksimasi titik tengah; bila menyimpang sangat jauh (lebih dari 10% pada durasi pendek), periksa kembali indeks pangkat diskonto.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>Q</em> = 0,07, <em>n</em> = 5, <em>i</em> = 6%: aproksimasi = 0,07 &times; (1,06)<sup>&minus;3</sup> = 0,07 &times; 0,839619 = 0,058773. Nilai eksak tabel = 0,057993 (selisih hanya 1,3% karena klaim sedikit condong ke tahun akhir). Latihan: sebutkan mengapa nilai eksak sedikit lebih kecil dari aproksimasi tengah (jawaban: klaim <em>d</em><sub><em>t</em></sub> membesar dari 10 ke 18 sehingga terdiskonto lebih lama).</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi titik tengah sangat efektif sebagai uji kewajaran aritmetika cepat (CEPAR, 2013).</p>

  <h4>Keterkaitan</h4>
  <p>Akan dipakai kembali pada Bab 15 (Menaksir beban premi).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi titik tengah sebagai harga kontrak resmi padahal hanya sah untuk uji kewajaran.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan asuransi berjangka menjadi pilihan paling tepat dibandingkan produk dengan unsur tabungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocok saat kebutuhan proteksi besar sementara anggaran premi terbatas.</li>
    <li>Cocok untuk perlindungan kewajiban berjangka tetap (cicilan, biaya sekolah anak).</li>
    <li>Strategi kombinasi: beli berjangka dan investasikan selisihnya secara terpisah (<em>buy term and invest the difference</em>).</li>
    <li>Batasan risiko: premi perpanjangan setelah usia bertambah akan jauh lebih tinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih premi antara endowmen dan berjangka untuk uang pertanggungan yang sama dapat dipandang sebagai komponen tabungan tahunan terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan perbandingan dua kolom: uang yang dibutuhkan untuk risiko murni vs sisa anggaran yang bebas ditempatkan pada instrumen investasi sesuai profil risiko.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>U</em> = Rp100.000.000 selama 5 tahun: premi bersih endowmen Rp17.250.828 dan berjangka Rp1.328.683, menghasilkan selisih Rp15.922.145/tahun. Jika selisih ini ditabung rutin tiap awal tahun selama 5 tahun dengan bunga pasti 6%, nilai akhirnya = 15.922.145 &times; 5,975319 = Rp95.139.898 (mendekati Rp100 jt; sisa Rp4,86 jt adalah subsidi silang dari 70 peserta yang wafat). Latihan: jelaskan mengapa hasilnya tidak tepat Rp100 jt (jawaban: peserta yang wafat tetap menerima Rp100 jt dalam polis endowmen).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis perbandingan matematis murni sesuai SOA (2012) dan Millersville University (2020), bukan saran investasi pribadi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk memahami manfaat seumur hidup (Bab 7) dan endowmen (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan tabungan murni yang pasti diterima ahli waris saat wafat dengan komponen endowmen murni yang hangus jika peserta wafat lebih awal.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan parameter dan indikator efisiensi polis berjangka dalam satu tabel acuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat NSP berjangka per Rp1 dan premi tahunan per Rp1.</li>
    <li>Catat rasio proteksi <em>U</em>/<em>P</em> serta puncak cadangan <sub>3</sub><em>V</em>.</li>
    <li>Catat tingkat bunga dan kohort sumber perhitungan.</li>
    <li>Beri keterangan eksplisit tidak ada nilai tunai di akhir masa polis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator ringkas berjangka 5 tahun (<em>U</em> = Rp100 jt, <em>i</em> = 6%): NSP = Rp5.799.274; <em>P</em> = Rp1.328.683; rasio proteksi = 75,3&times;; puncak cadangan = Rp666.268 (<em>t</em> = 3); nilai akhir = Rp0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan baris ringkasan ini bersama tabel endowmen murni dan endowmen penuh untuk membentuk tabel perbandingan Bab 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tabel baku ini, perbandingan antar-produk untuk brosur Rp250 jt atau Rp1 miliar cukup memakai satu kali perkalian skalar. Latihan: hitung puncak cadangan pada <em>t</em> = 3 untuk polis berjangka <em>U</em> = Rp500.000.000 (jawaban: Rp3.331.340).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pencatatan mengikuti format lembar valuasi dasar SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi data pembanding langsung bagi Bab 7, Bab 8, dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan catatan periode evaluasi (<em>n</em> = 5 tahun) sehingga angka premi berjangka dibandingkan secara salah dengan polis 20 tahun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Asuransi seumur hidup</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas asuransi seumur hidup (whole life insurance) yang menjanjikan manfaat pasti kapan pun tertanggung meninggal, menggunakan identitas dasar hubungan antara A_x dan anuitas seumur hidup awal periode.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung premi bersih tunggal dan premi bersih tahunan polis seumur hidup menggunakan identitas <em>A</em><sub><em>x</em></sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em></sub>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi polis seumur hidup: manfaat pasti dibayar satu kali saat tertanggung meninggal.</li>
    <li>Notasi tingkat diskonto efektif <em>d</em> = <em>i</em> / (1 + <em>i</em>) = 1 &minus; <em>v</em>.</li>
    <li>Identitas fundamental <em>A</em><sub><em>x</em></sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em></sub>.</li>
    <li>Rumus premi tahunan seumur hidup <em>P</em><sub><em>x</em></sub> = (1 / <em>&auml;</em><sub><em>x</em></sub>) &minus; <em>d</em>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk horison seumur hidup, <em>A</em><sub><em>x</em></sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em></sub> dan premi bersih tahunan tetapnya <em>P</em><sub><em>x</em></sub> = <em>A</em><sub><em>x</em></sub> / <em>&auml;</em><sub><em>x</em></sub> = (1 / <em>&auml;</em><sub><em>x</em></sub>) &minus; <em>d</em> (CEPAR, 2013; SOA, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung <em>d</em> = <em>i</em> / (1 + <em>i</em>); (2) gunakan nilai <em>&auml;</em><sub><em>x</em></sub> dari tabel hidup atau parameter soal; (3) hitung <em>A</em><sub><em>x</em></sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em></sub>; (4) bagi dengan <em>&auml;</em><sub><em>x</em></sub> untuk memperoleh <em>P</em><sub><em>x</em></sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ilustrasi <em>i</em> = 6% (<em>d</em> = 0,056604) dan anuitas seumur hidup <em>&auml;</em><sub><em>x</em></sub> = 12,50: diperoleh <em>A</em><sub><em>x</em></sub> = 1 &minus; 0,056604 &times; 12,50 = 0,292453 dan <em>P</em><sub><em>x</em></sub> = 0,023396 per Rp1. Untuk <em>U</em> = Rp100.000.000, NSP = Rp29.245.283 dan premi tahunan = Rp2.339.623/tahun. Latihan: hitung <em>A</em><sub><em>x</em></sub> bila <em>&auml;</em><sub><em>x</em></sub> = 14,00 dan <em>i</em> = 6% (jawaban: 0,207547).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai <em>&auml;</em><sub><em>x</em></sub> = 12,50 merupakan input pedagogis tanpa mengonstruksi tabel mortalitas usia penuh sesuai Batas Cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan ketiga jenis produk pokok bersama berjangka (Bab 6) dan endowmen (Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus <em>A</em><sub><em>x</em></sub> = 1 &minus; <em>i</em> <em>&auml;</em><sub><em>x</em></sub> (memakai <em>i</em> alih-alih <em>d</em>) sehingga hasil meleset sebesar faktor (1 + <em>i</em>).</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi batas matematis <em>A</em><sub><em>x</em></sub> dan <em>P</em><sub><em>x</em></sub> terhadap anuitas kekal (perpetuitas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas <em>&auml;</em><sub><em>x</em></sub> &lt; 1 / <em>d</em> karena masa hidup selalu berhingga.</li>
    <li>Uji 0 &lt; <em>A</em><sub><em>x</em></sub> &lt; 1 selama <em>i</em> &gt; 0.</li>
    <li>Bandingkan <em>P</em><sub><em>x</em></sub> terhadap premi berjangka 5 tahun (<em>P</em><sub><em>x</em></sub> harus lebih besar).</li>
    <li>Uji kesamaan <em>P</em><sub><em>x</em></sub> = (1 / <em>&auml;</em><sub><em>x</em></sub>) &minus; <em>d</em> dengan <em>A</em><sub><em>x</em></sub> / <em>&auml;</em><sub><em>x</em></sub>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <em>i</em> = 6%, batas atas perpetuitas awal periode adalah 1 / <em>d</em> = (1 + <em>i</em>) / <em>i</em> = 17,666667. Setiap nilai <em>&auml;</em><sub><em>x</em></sub> yang melampaui angka tersebut pasti salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tiga cek: (1) cek <em>&auml;</em><sub><em>x</em></sub> &lt; 1/<em>d</em>; (2) cek <em>P</em><sub><em>x</em></sub> &gt; 0; (3) cek kedua bentuk rumus <em>P</em><sub><em>x</em></sub> memberikan angka identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>&auml;</em><sub><em>x</em></sub> = 12,50: karena 12,50 &lt; 17,666667, nilai <em>A</em><sub><em>x</em></sub> = 0,292453 positif dan sah. Cek bentuk kedua: (1/12,50) &minus; 0,056604 = 0,08 &minus; 0,056604 = 0,023396. Cocok tepat. Latihan: bila diketahui <em>&auml;</em><sub><em>x</em></sub> = 18,2 pada <em>i</em> = 6%, apa kesimpulannya? (jawaban: tidak valid karena melebihi nilai perpetuitas 17,67).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh distribusi umur diskret berhingga (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kekeliruan saat menurunkan cadangan seumur hidup pada soal lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas atas anuitas awal periode (1/<em>d</em>) dengan batas atas anuitas akhir periode (1/<em>i</em>).</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum posisi strategis asuransi seumur hidup antara biaya premi, kepastian klaim, dan pembentukan nilai tunai jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manfaat pasti dibayar kapan pun kematian terjadi, sehingga cocok untuk perencanaan warisan.</li>
    <li>Premi tahunan lebih mahal dibanding berjangka, namun lebih murah dibanding endowmen pendek.</li>
    <li>Memiliki nilai tunai yang terus bertumbuh mendekati uang pertanggungan di usia sangat lanjut.</li>
    <li>Perbedaan mendasar dari berjangka yang berakhir tanpa nilai tunai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asuransi seumur hidup secara matematis dapat dipandang sebagai batas polis endowmen saat horison <em>n</em> diperpanjang hingga batas maksimum usia tabel hidup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga produk pada satu sumbu horison: <em>P</em><sub>berjangka</sub> &lt; <em>P</em><sub>seumur hidup</sub> &lt; <em>P</em><sub>endowmen</sub> untuk uang pertanggungan dan usia masuk yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>U</em> = Rp100.000.000 dan <em>i</em> = 6%: berjangka 5 tahun = Rp1.328.683/th, seumur hidup (ilustrasi <em>&auml;</em><sub><em>x</em></sub> = 12,50) = Rp2.339.623/th, dan endowmen 5 tahun = Rp17.250.828/th. Urutan harga konsisten dengan kepastian serta kecepatan pembayaran manfaat. Latihan: jelaskan mengapa endowmen 5 tahun jauh lebih mahal daripada seumur hidup (jawaban: manfaat pasti cair paling lambat 5 tahun lagi, bukan puluhan tahun lagi).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi matematis premi bersih (CEPAR, 2013); aspek pajak waris di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan visual tiga kolom pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seumur hidup berarti premi berhenti sendiri setelah 5 atau 10 tahun; premi tetap wajib dibayar seumur hidup kecuali kontrak menetapkan masa bayar terbatas.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan nilai acuan <em>d</em>, <em>A</em><sub><em>x</em></sub>, dan <em>P</em><sub><em>x</em></sub> untuk digunakan ulang pada tabel perbandingan dan latihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat nilai <em>d</em> = <em>i</em> / (1 + <em>i</em>) berdampingan dengan <em>i</em> dan <em>v</em>.</li>
    <li>Pisahkan dengan jelas mana nilai dari tabel kohort 5 tahun dan mana nilai parameter seumur hidup <em>&auml;</em><sub><em>x</em></sub>.</li>
    <li>Catat asumsi pembayaran manfaat di akhir tahun kematian.</li>
    <li>Simpan catatan hubungan <em>A</em><sub><em>x</em></sub> + <em>d</em> <em>&auml;</em><sub><em>x</em></sub> = 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan parameter seumur hidup ilustrasi: <em>i</em> = 6%, <em>d</em> = 0,056604, <em>&auml;</em><sub><em>x</em></sub> = 12,50, <em>A</em><sub><em>x</em></sub> = 0,292453, <em>P</em><sub><em>x</em></sub> = 0,023396 per Rp1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan label sumber parameter secara eksplisit agar pembaca tidak mencampur contoh <em>&auml;</em><sub><em>x</em></sub> = 12,50 dengan <em>&auml;</em><sub>40:5</sub> = 4,364677.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kelak diberikan soal baru dengan <em>&auml;</em><sub><em>y</em></sub> = 10,00 pada <em>i</em> = 6%, pembaca langsung dapat menghitung <em>A</em><sub><em>y</em></sub> = 1 &minus; 0,566038 = 0,433962. Latihan: hitung <em>P</em><sub><em>y</em></sub> untuk <em>&auml;</em><sub><em>y</em></sub> = 10,00 dan <em>U</em> = Rp100.000.000 (jawaban: Rp4.339.623/tahun).</p>

  <h4>Batas Cakupan</h4>
  <p>Pencatatan mengikuti pedoman transparansi asumsi SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 10 (Tabel premi sederhana) dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kembali angka <em>&auml;</em><sub><em>x</em></sub> lama saat tingkat bunga pada soal sudah berganti dari 6% menjadi 5%.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan latihan pendek perubahan parameter <em>&auml;</em><sub><em>x</em></sub> dan masa bayar terbatas <em>m</em> pada polis seumur hidup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung NSP seumur hidup dari <em>&auml;</em><sub><em>x</em></sub> dan <em>i</em>.</li>
    <li>Hitung premi tahunan bayar seumur hidup <em>P</em><sub><em>x</em></sub>.</li>
    <li>Hitung premi tahunan bayar terbatas 10 tahun (<sub>10</sub><em>P</em><sub><em>x</em></sub>) bila diketahui <em>&auml;</em><sub><em>x</em>:10</sub>.</li>
    <li>Tafsirkan kenaikan premi akibat pemendekan masa bayar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polis seumur hidup dengan masa bayar terbatas <em>m</em> tahun, <sub><em>m</em></sub><em>P</em><sub><em>x</em></sub> = <em>U</em> &times; <em>A</em><sub><em>x</em></sub> / <em>&auml;</em><sub><em>x</em>:<em>m</em></sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan dua langkah: hitung dulu NSP seumur hidup <em>U</em> &times; <em>A</em><sub><em>x</em></sub>, baru bagi dengan anuitas masa bayar <em>&auml;</em><sub><em>x</em>:<em>m</em></sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: dari ilustrasi <em>A</em><sub><em>x</em></sub> = 0,292453 dan <em>U</em> = Rp100.000.000, jika nasabah memilih bayar terbatas 5 tahun dengan <em>&auml;</em><sub><em>x</em>:5</sub> = 4,364677, premi tahunannya menjadi Rp29.245.283 / 4,364677 = Rp6.700.446/tahun (naik dari Rp2.339.623/tahun karena pembayaran dipadatkan menjadi 5 kali). Latihan: hitung rasio kenaikan premi (jawaban: sekitar 2,86 kali).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada skema premi bersih tanpa beban biaya (CEPAR, 2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung konsep masa bayar terbatas Bab 4E ke produk seumur hidup.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi <em>A</em><sub><em>x</em></sub> dengan 5 secara langsung alih-alih membaginya dengan <em>&auml;</em><sub><em>x</em>:5</sub> = 4,364677.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa penurunan nilai <em>&auml;</em><sub><em>x</em></sub> seiring bertambahnya usia mencerminkan penurunan peluang bertahan hidup di masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makin tua usia masuk <em>x</em>, makin kecil <em>&auml;</em><sub><em>x</em></sub>.</li>
    <li>Dampak langsung: <em>A</em><sub><em>x</em></sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em></sub> makin mendekati 1.</li>
    <li>Dampak premi: <em>P</em><sub><em>x</em></sub> meningkat makin tajam pada usia lanjut.</li>
    <li>Batas konvergensi ketika usia mencapai ujung tabel hidup (<em>&auml;</em> = 1, <em>A</em> = <em>v</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tersisa satu tahun maksimum dalam tabel hidup sehingga <sub>1</sub><em>p</em> = 0, maka <em>&auml;</em> = 1 dan <em>A</em> = 1 &minus; <em>d</em>(1) = <em>v</em>, tepat sama dengan nilai sekarang satu klaim pasti di akhir tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tren monoton: susun tiga nilai <em>&auml;</em><sub><em>x</em></sub> yang menurun (misal 14, 12,5, dan 10) dan pastikan <em>A</em><sub><em>x</em></sub> serta <em>P</em><sub><em>x</em></sub> selalu naik beraturan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>i</em> = 6%: saat <em>&auml;</em><sub><em>x</em></sub> turun dari 14,0 menjadi 12,5 lalu 10,0, nilai <em>A</em><sub><em>x</em></sub> naik dari 0,207547 menjadi 0,292453 lalu 0,433962, dan premi tahunan naik dari Rp1.482.479 menjadi Rp2.339.623 lalu Rp4.339.623. Latihan: hitung <em>A</em> saat <em>&auml;</em> = 1 (jawaban: 0,943396 = <em>v</em>).</p>

  <h4>Batas Cakupan</h4>
  <p>Pola monoton sesuai sifat universal anuitas hidup (CEPAR, 2013; SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih intuisi sebelum membaca brosur polis berbeda usia pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hubungan antara usia masuk dan premi bersifat linier; kenyataannya kenaikan premi jauh lebih curam di usia lanjut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Endowmen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah struktur produk endowmen (dwiguna) sebagai gabungan proteksi berjangka dan manfaat bertahan murni, termasuk identitas anuitas endowmen A = 1 − d ä.</p>

  <details>
  <summary><h3>A. Gabungan proteksi dan tabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurai polis endowmen menjadi penjumlahan berjangka (<em>term</em>) dan endowmen murni (<em>pure endowment</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi ganda: klaim bila meninggal dalam <em>n</em> tahun, manfaat jatuh tempo bila hidup di akhir tahun ke-<em>n</em>.</li>
    <li>Sifat aditif premi tunggal: <em>A</em><sub><em>x</em>:<em>n</em></sub> = <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> + <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub>.</li>
    <li>Identitas cepat: <em>A</em><sub><em>x</em>:<em>n</em></sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em>:<em>n</em></sub>.</li>
    <li>Perbedaan mendasar dari tabungan bank murni.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang endowmen <em>n</em> tahun memenuhi identitas kembar: <em>A</em><sub><em>x</em>:<em>n</em></sub> = <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> + <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> sesuai teori SOA (2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan salah satu rumus sesuai data yang tersedia; bila sudah memiliki <em>&auml;</em><sub><em>x</em>:<em>n</em></sub>, rumus 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> menghemat banyak langkah hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari tabel buku ini (<em>i</em> = 6%): 1 &minus; 0,05660377 &times; 4,364677 = 1 &minus; 0,247057 = 0,752943. Hasil ini tepat sama dengan penjumlahan <em>A</em><sup>1</sup><sub>40:5</sub> + <sub>5</sub><em>E</em><sub>40</sub> = 0,057993 + 0,694950 = 0,752943. Latihan: hitung <em>P</em><sub>endowmen</sub> langsung dari (1/<em>&auml;</em><sub>40:5</sub>) &minus; <em>d</em> (jawaban: 0,172508 per Rp1).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk endowmen penuh standar dengan manfaat kematian dan manfaat jatuh tempo sama besar (<em>U</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi studi dana pendidikan (Bab 16) dan nilai serah (Bab 19).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai sekarang manfaat kematian dan manfaat jatuh tempo untuk peserta yang sama secara salah dengan mengira keduanya bisa dibayarkan bersama.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah premi tahunan endowmen Rp17.250.828 menjadi komponen proteksi berjangka dan komponen tabungan endowmen murni.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Porsi proteksi kematian vs porsi akumulasi jatuh tempo.</li>
    <li>Perbandingan porsi kedua komponen pada durasi pendek (5 tahun).</li>
    <li>Pertumbuhan cadangan dari Rp17.460.482 (<em>t</em> = 1) menuju Rp100.000.000 (<em>t</em> = 5).</li>
    <li>Kaitan langsung dengan kebutuhan dana terencana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premi tahunan endowmen dapat dipisah persis menjadi <em>P</em><sub>endowmen</sub> = <em>P</em><sub>berjangka</sub> + <em>P</em><sub>murni</sub> = <em>U</em>(<em>A</em><sup>1</sup><sub>40:5</sub> / <em>&auml;</em><sub>40:5</sub>) + <em>U</em>(<sub>5</sub><em>E</em><sub>40</sub> / <em>&auml;</em><sub>40:5</sub>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung persentase tiap porsi terhadap premi total agar pembeli polis memahami ke mana sebagian besar uang preminya mengalir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus <em>U</em> = Rp100.000.000 (<em>i</em> = 6%, <em>n</em> = 5): porsi berjangka = Rp1.328.683 (7,70%) dan porsi endowmen murni = Rp15.922.145 (92,30%). Lebih dari sembilan puluh persen premi dipakai membangun dana jatuh tempo. Latihan: bila seorang peserta menuntut proteksi Rp500 jt dengan anggaran Rp17 jt/tahun, jelaskan apakah endowmen 5 tahun cocok (jawaban: tidak, lebih tepat berjangka).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada pemisahan komponen aktuaria standar CEPAR (2013) dan OJK (2022) untuk transparansi unsur tabungan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis pemilihan produk di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasarkan polis endowmen sebagai cara murah memperoleh proteksi besar tanpa menunjukkan bahwa porsi biaya proteksinya kecil dibanding porsi tabungan.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji konsistensi dua jalur perhitungan endowmen (penjumlahan komponen vs rumus 1 &minus; <em>d</em> <em>&auml;</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji identitas <em>A</em><sub><em>x</em>:<em>n</em></sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em>:<em>n</em></sub>.</li>
    <li>Uji batas <em>v</em><sup><em>n</em></sup> &lt; <em>A</em><sub><em>x</em>:<em>n</em></sub> &lt; 1.</li>
    <li>Uji bahwa <em>P</em><sub>endowmen</sub> &times; <em>n</em> tidak harus lebih kecil dari <em>U</em> (karena ada bunga dan klaim awal).</li>
    <li>Uji kesamaan total cadangan tahun ke-5 dengan tepat <em>U</em>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <em>n</em> tahun, setoran tahunan pasti tanpa risiko kematian yang menumpuk menjadi <em>U</em> dengan bunga <em>i</em> adalah <em>R</em> = <em>U</em> / <em>&auml;</em><sub><em>n</em>|<em>i</em></sub> &minus; <em>dU</em> (<em>sinking fund</em> awal periode). Nilai <em>P</em><sub>endowmen</sub> selalu sedikit di atas nilai <em>R</em> tersebut karena menanggung klaim kematian lebih awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>R</em> pasti sebagai pembanding bawah bagi <em>P</em><sub>endowmen</sub>. Jika <em>P</em><sub>endowmen</sub> &lt; <em>R</em>, berarti ada kesalahan hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>U</em> = Rp100 jt, <em>n</em> = 5, <em>i</em> = 6%: setoran pasti awal tahun (<em>sinking fund</em>) = 100 jt / 5,975319 = Rp16.735.509/th. Nilai <em>P</em><sub>endowmen</sub> = Rp17.250.828/th lebih tinggi Rp515.319/th sebagai harga perlindungan bila peserta meninggal sebelum tahun ke-5. Latihan: sebutkan batas bawah NSP endowmen 5 tahun (jawaban: Rp74.725.817).</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan perbandingan langsung dengan dana pelunasan pada Buku 12 dan Millersville University (2020).</p>

  <h4>Keterkaitan</h4>
  <p>Akan menjadi materi utama saat membedakan anuitas pasti vs anuitas hidup pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan <em>P</em><sub>endowmen</sub> lebih rendah daripada setoran tabungan pasti <em>R</em> padahal endowmen memberikan manfaat ekstra berupa jaminan pencairan dini.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelebihan dan keterbatasan polis endowmen sebagai instrumen disiplin menabung sekaligus proteksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan: memastikan target dana <em>U</em> tetap tercapai meski pencari nafkah wafat di tengah jalan.</li>
    <li>Keterbatasan: hasil investasi bersih umumnya tergerus bila biaya akuisisi dan komisi tinggi.</li>
    <li>Alternatif: perbandingan dengan kombinasi tabungan terpisah + asuransi berjangka.</li>
    <li>Pengaruh jangka waktu (5 vs 15 tahun) terhadap porsi proteksi dan tabungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polis endowmen paling bermakna apabila pembeli benar-benar menginginkan kepastian pencairan tepat di tanggal jatuh tempo sekaligus pelindungan terhadap risiko meninggal selama masa menabung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan premi kotor endowmen terhadap gabungan biaya berjangka + tabungan pasti berbunga setara sebelum memutuskan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus <em>U</em> = Rp100 jt (<em>n</em> = 5, <em>i</em> = 6%), selisih premi bersih terhadap tabungan pasti hanya Rp515.319/tahun (jauh lebih murah daripada premi berjangka murni Rp1.328.683/th karena cadangan yang sudah terkumpul ikut mengurangi risiko perusahaan). Latihan: mengapa biaya proteksi bersih di dalam endowmen lebih kecil? (jawaban: NAR menyusut cepat setiap tahun).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis berbasis prinsip kesetaraan bersih CEPAR (2013) dan regulasi keterbukaan informasi produk OJK (2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 ke Bab 16 (Asuransi untuk dana pendidikan).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan total premi kotor yang dibayar dengan uang jatuh tempo tanpa menghitung tingkat imbal hasil efektif (IRR) sebenarnya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa peran kebalikan antara peluang hidup dan peluang meninggal dalam polis endowmen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika mortalitas naik, komponen <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> naik sementara <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub> turun.</li>
    <li>Dampak bersihnya: <em>A</em><sub><em>x</em>:<em>n</em></sub> tetap naik tipis karena pembayaran cenderung maju lebih awal.</li>
    <li>Konfirmasi bahwa <em>l</em><sub><em>n</em></sub> / <em>l</em><sub>0</sub> + &sum;(<em>d</em><sub><em>t</em></sub> / <em>l</em><sub>0</sub>) = 1.</li>
    <li>Periksa posisi bobot <sub>5</sub><em>p</em><sub>0</sub> = 0,930 pada rumus <sub>5</sub><em>E</em><sub>40</sub>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada polis endowmen, total peluang pembayaran klaim selalu tepat 100%, sebab peserta pasti berakhir pada salah satu dari dua keadaan: meninggal selama kontrak atau hidup saat jatuh tempo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jumlah seluruh bobot probabilitas pada NSP endowmen; pastikan selalu tepat 1,000000 sebelum dikalikan faktor diskonto.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel buku ini: peluang kematian 5 tahun = 0,070 dan peluang bertahan = 0,930, tepat 1,000. Jika seseorang mengubah <em>l</em><sub>5</sub> menjadi 900 (sehingga <em>Q</em> = 0,100), komponen berjangka naik tetapi komponen murni turun, dengan efek neto menaikkan <em>A</em><sub>40:5</sub> sedikit di atas 0,752943. Latihan: cek efek pada <em>A</em><sub>40:5</sub> jika tidak ada kematian sama sekali (jawaban: tepat <em>v</em><sup>5</sup> = 0,747258).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengikuti definisi partisi kejadian lengkap SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar perbandingan risiko pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan peluang bertahan 5 tahun ke dalam polis berjangka atau menghilangkannya dari polis endowmen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Anuitas pasti dan anuitas hidup</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan secara berdampingan anuitas pasti (Buku 06–08) dan anuitas hidup (Buku 13) untuk mencegah kekeliruan paling umum dalam penilaian polis dan dana pensiun.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyandingkan nilai sekarang dan angsuran tahunan antara anuitas pasti 5 tahun dan anuitas hidup sementara 5 tahun pada <em>i</em> = 6%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel berdampingan nilai <em>&auml;</em><sub>5|6%</sub> vs <em>&auml;</em><sub>40:5</sub> dan <em>a</em><sub>5|6%</sub> vs <em>a</em><sub>40:5</sub>.</li>
    <li>Perhitungan angsuran manfaat pensiun tahunan yang dapat dibeli oleh dana Rp100.000.000.</li>
    <li>Besar selisih akibat peluang kematian (<em>mortality credit</em>).</li>
    <li>Aplikasi langsung pada dana pensiun vs deposito anuitas bank.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dana awal <em>K</em>, pembayaran manfaat akhir tahun pasti sebesar <em>R</em><sub>pasti</sub> = <em>K</em> / <em>a</em><sub><em>n</em>|<em>i</em></sub>, sedangkan pembayaran anuitas hidup sementara sebesar <em>R</em><sub>hidup</sub> = <em>K</em> / <em>a</em><sub><em>x</em>:<em>n</em></sub> (CEPAR, 2013; Millersville University, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sandingkan keempat angka pada tabel 2&times;2 (awal/akhir periode vs pasti/hidup), lalu hitung rasio selisih persentase akibat faktor mortalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>i</em> = 6%, <em>n</em> = 5: <em>a</em><sub>5|6%</sub> = 4,212364 vs <em>a</em><sub>40:5</sub> = 4,059627 (lebih rendah 3,63%). Bila pensiunan memiliki dana <em>K</em> = Rp100.000.000, anuitas pasti membayar Rp23.739.640/th selama 5 tahun penuh, sedangkan anuitas hidup sementara membayar Rp24.632.805/th selama masih hidup (lebih tinggi Rp893.165/th berkat subsidi silang peserta yang wafat). Latihan: hitung perbandingan serupa untuk versi awal periode (jawaban: Rp22.395.887 vs Rp22.911.205).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan menggunakan tabel kohort buku ini tanpa biaya administrasi penerbit (CEPAR, 2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06–08 langsung dengan kerangka aktuaria Buku 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjanjikan pembayaran Rp24.632.805/th kepada seluruh peserta tanpa syarat hidup; dana pasti habis sebelum akhir tahun ke-5.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi ketaksamaan wajib antara anuitas hidup dan anuitas pasti pada tingkat bunga yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek selalu <em>a</em><sub><em>x</em>:<em>n</em></sub> &lt; <em>a</em><sub><em>n</em>|<em>i</em></sub> dan <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> &lt; <em>&auml;</em><sub><em>n</em>|<em>i</em></sub> selama ada peluang kematian.</li>
    <li>Cek hubungan (1 + <em>i</em>) berlaku untuk anuitas pasti, tetapi tidak untuk anuitas hidup sementara.</li>
    <li>Cek besar selisih makin lebar pada durasi <em>n</em> yang lebih panjang.</li>
    <li>Cek manfaat periodik <em>R</em><sub>hidup</sub> &gt; <em>R</em><sub>pasti</sub> untuk modal awal yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih <em>&auml;</em><sub><em>n</em>|<em>i</em></sub> &minus; <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> = &sum;<sub><em>t</em>=1</sub><sup><em>n</em>&minus;1</sup> (1 &minus; <sub><em>t</em></sub><em>p</em><sub>0</sub>) <em>v</em><sup><em>t</em></sup> selalu bernilai positif selama terdapat minimal satu kematian sebelum pembayaran terakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua tanda ketaksamaan (nilai sekarang lebih kecil, angsuran yang dibeli lebih besar) dan pastikan besar selisih masuk akal terhadap tingkat kematian kohort.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>n</em> = 5, <em>&auml;</em><sub>5|6%</sub> &minus; <em>&auml;</em><sub>40:5</sub> = 4,465106 &minus; 4,364677 = 0,100429. Hitung manual suku demi suku: 0,010<em>v</em> + 0,022<em>v</em><sup>2</sup> + 0,036<em>v</em><sup>3</sup> + 0,052<em>v</em><sup>4</sup> = 0,009434 + 0,019580 + 0,030226 + 0,041189 = 0,100429. Cocok eksak! Latihan: sebutkan mengapa suku <em>t</em> = 0 tidak muncul dalam selisih tersebut (jawaban: pada <em>t</em> = 0 semua peserta masih hidup sehingga <sub>0</sub><em>p</em><sub>0</sub> = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh tingkat bunga positif dan kohort monoton menurun (Millersville University, 2020).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi uji wajib saat mengerjakan soal perbandingan pada Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selisih anuitas pasti dan hidup sama dengan <em>Q</em> &times; <em>a</em><sub><em>n</em>|<em>i</em></sub>; yang benar bobot kematian bertumbuh kumulatif dari 0 hingga <em>Q</em>.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan konteks bisnis dan keuangan pribadi kapan anuitas pasti maupun anuitas hidup harus digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cicilan KPR, leasing, dan obligasi selalu memakai anuitas pasti.</li>
    <li>Premi asuransi jiwa dan pendapatan pensiun seumur hidup wajib memakai anuitas hidup.</li>
    <li>Risiko meninggalkan nol warisan pada anuitas hidup murni vs opsi jaminan masa minimum (<em>certain period</em>).</li>
    <li>Dampak kesalahan memilih jenis anuitas terhadap tarif premi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anuitas hidup dengan jaminan pasti <em>k</em> tahun (<em>n</em>-year certain and life) menjamin pembayaran tetap berjalan minimal <em>k</em> tahun terlepas dari status hidup penerima, lalu berlanjut selama penerima masih hidup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi klausul kontrak sebelum menghitung: apakah pembayaran berhenti saat meninggal, atau tetap dibayar penuh kepada ahli waris?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dana Rp100 jt (Bab 9A), jika nasabah meminta anuitas hidup 5 tahun dengan jaminan pasti penuh 5 tahun, kontrak otomatis berubah kembali menjadi anuitas pasti (Rp23.739.640/th). Selisih Rp893.165/th adalah harga jaminan ahli waris tersebut. Latihan: sebutkan mana yang memiliki nilai sekarang lebih mahal bagi penyedia dana, anuitas hidup murni atau dengan jaminan 5 tahun (jawaban: dengan jaminan 5 tahun).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencerminkan taksonomi jaminan produk anuitas pada CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bekal penting saat membaca brosur polis pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kalkulator finansial standar (tombol PMT) untuk menghitung premi asuransi jiwa tanpa memasukkan peluang hidup.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan tabel perbandingan 2&times;2 anuitas pasti vs anuitas hidup untuk referensi cepat seluruh sisa buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat angka <em>a</em><sub>5|6%</sub>, <em>&auml;</em><sub>5|6%</sub>, <em>a</em><sub>40:5</sub>, dan <em>&auml;</em><sub>40:5</sub>.</li>
    <li>Catat rasio <em>mortality credit</em> sebesar 3,63% (akhir) dan 2,25% (awal).</li>
    <li>Beri catatan jelas bahwa rasio ini spesifik untuk kohort <em>l</em><sub>0</sub>=1.000 dan <em>n</em>=5.</li>
    <li>Cantumkan rujukan Buku 06–08 untuk rumus tertutup anuitas pasti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan 2&times;2 (<em>i</em> = 6%, <em>n</em> = 5): Akhir periode = 4,212364 (pasti) vs 4,059627 (hidup); Awal periode = 4,465106 (pasti) vs 4,364677 (hidup).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom rasio (hidup / pasti) agar pembaca langsung melihat faktor penyesuaian akibat kematian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio awal periode = 4,364677 / 4,465106 = 0,977508 (penyesuaian &minus;2,25%); rasio akhir periode = 4,059627 / 4,212364 = 0,963741 (penyesuaian &minus;3,63%). Latihan: mengapa persentase penyesuaian versi akhir periode lebih besar? (jawaban: ada pembayaran di <em>t</em> = 5 dengan peluang hidup terendah 0,930, sementara <em>t</em> = 0 hilang).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesesuaian format merujuk pada standar tabel CEPAR (2013) dan Millersville University (2020).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai ulang pada Bab 10 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap persentase penyesuaian &minus;2,25% tetap berlaku untuk semua umur dan semua tenor kontrak.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan besar premi tahunan apabila dihitung salah (memakai anuitas pasti) dibanding benar (memakai anuitas hidup).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung premi endowmen 5 tahun menggunakan <em>&auml;</em><sub>40:5</sub> (benar) vs <em>&auml;</em><sub>5|6%</sub> (salah).</li>
    <li>Hitung kekurangan dana kelompok kohort akibat kesalahan penyebut tersebut.</li>
    <li>Hitung koreksi persentase premi yang dibutuhkan untuk menutup defisit.</li>
    <li>Ulangi untuk polis berjangka 5 tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan mengganti penyebut <em>&auml;</em><sub><em>x</em>:<em>n</em></sub> dengan <em>&auml;</em><sub><em>n</em>|<em>i</em></sub> membuat premi tahunan terlalu rendah sebesar faktor 1 &minus; (<em>&auml;</em><sub><em>x</em>:<em>n</em></sub> / <em>&auml;</em><sub><em>n</em>|<em>i</em></sub>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua nilai <em>P</em>, lalu kalikan selisihnya dengan <em>&auml;</em><sub>40:5</sub> dan jumlah peserta <em>l</em><sub>0</sub> untuk melihat total defisit nilai sekarang perusahaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk endowmen 5 tahun (<em>U</em> = Rp100 jt): premi benar = Rp17.250.828, premi salah (pakai 4,465106) = Rp16.862.821 (kurang Rp388.007/polis/tahun). Total defisit nilai sekarang untuk 1.000 polis = 1.000 &times; 388.007 &times; 4,364677 &approx; Rp1,69 miliar! Latihan: hitung besar kekurangan premi tahunan pada polis berjangka 5 tahun akibat kesalahan yang sama (jawaban: Rp1.328.683 &minus; Rp1.298.799 = Rp29.884/tahun).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi defisit menegaskan pentingnya ketepatan model aktuaria (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menguatkan materi kesalahan umum di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih penyebut 2,25% tidak berarti bagi keuangan perusahaan; pada ribuan polis defisitnya mencapai miliaran rupiah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel premi sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan seluruh jenis polis pokok ke dalam satu tabel premi sederhana yang sistematis untuk memudahkan perbandingan tarif, rumus, dan asumsi dasar.</p>

  <details>
  <summary><h3>A. Kolom jenis polis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan baris tabel premi berdasarkan pemicu manfaat dan durasi kontrak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat baris utama: berjangka 5 tahun, endowmen murni 5 tahun, endowmen penuh 5 tahun, dan seumur hidup.</li>
    <li>Pembedaan kolom masa pertanggungan (<em>n</em>) vs masa bayar premi (<em>m</em>).</li>
    <li>Keterangan singkat pemicu pembayaran klaim pada setiap baris.</li>
    <li>Pemisahan tegas antara produk proteksi murni dan produk bernilai tunai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris tabel premi wajib mengidentifikasi tiga atribut tak terpisahkan: jenis manfaat, durasi perlindungan <em>n</em>, dan pola pembayaran premi (tunggal atau tahunan <em>m</em> tahun).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom pertama dengan nama polis lengkap, misalnya 'Berjangka level 5 tahun (bayar 5 tahun)' bukan sekadar 'Berjangka'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat baris acuan Buku 13: (1) Berjangka level 5 th; (2) Endowmen murni 5 th; (3) Endowmen penuh 5 th; (4) Seumur hidup (ilustrasi <em>&auml;</em><sub><em>x</em></sub> = 12,50). Latihan: sebutkan perbedaan pemicu manfaat antara baris (2) dan (3) (jawaban: baris (2) tidak membayar bila wafat sebelum tahun ke-5, sedangkan baris (3) membayar saat wafat maupun saat jatuh tempo).</p>

  <h4>Batas Cakupan</h4>
  <p>Taksonomi produk mengikuti konvensi pengajaran CEPAR (2013) dan SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menghimpun hasil Bab 6, Bab 7, dan Bab 8 ke dalam satu lembar kerja terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan premi dua baris yang memiliki masa bayar premi berbeda tanpa menuliskan keterangan kolom <em>m</em>.</p>

  </details>

  <details>
  <summary><h3>B. Kolom rumus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan rumus NSP dan premi tahunan tepat di sebelah nama setiap polis agar asal-usul angka selalu dapat diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom NSP per Rp1: <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub>, <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub>, <em>A</em><sub><em>x</em>:<em>n</em></sub>, dan <em>A</em><sub><em>x</em></sub>.</li>
    <li>Kolom anuitas penyebut: <em>&auml;</em><sub><em>x</em>:<em>m</em></sub> atau <em>&auml;</em><sub><em>x</em></sub>.</li>
    <li>Kolom premi tahunan per Rp1: hasil bagi kolom NSP dengan kolom anuitas.</li>
    <li>Konsistensi notasi sesuai konvensi SOA (2012).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kolom premi tahunan harus dapat direkonstruksi langsung dari formula <em>P</em> = NSP / penyebut anuitas pada baris yang sama tanpa merujuk ke catatan luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus dalam bentuk simbolik per Rp1 terlebih dulu sebelum menyusun kolom rupiah untuk uang pertanggungan spesifik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada baris Endowmen penuh 5 tahun: NSP = <em>A</em><sup>1</sup><sub>40:5</sub> + <sub>5</sub><em>E</em><sub>40</sub> = 1 &minus; <em>d</em> <em>&auml;</em><sub>40:5</sub>; penyebut = <em>&auml;</em><sub>40:5</sub>; premi tahunan = (1 / <em>&auml;</em><sub>40:5</sub>) &minus; <em>d</em>. Latihan: tuliskan rumus premi tahunan seumur hidup bayar 5 tahun (jawaban: <em>A</em><sub><em>x</em></sub> / <em>&auml;</em><sub><em>x</em>:5</sub>).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh simbol merujuk pada notasi standar internasional CEPAR (2013) dan SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan audit otomatis ketika pengguna mengubah tingkat bunga <em>i</em> di lembar kerja.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menempelkan angka rupiah final di tabel tanpa menyertakan kolom rumus sehingga pembaca tidak dapat memeriksa perhitungannya.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi lengkap tabel premi sederhana untuk <em>U</em> = Rp100.000.000 dan tingkat bunga evaluasi <em>i</em> = 6%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian baris berjangka 5 tahun (NSP Rp5.799.274; <em>P</em> Rp1.328.683).</li>
    <li>Pengisian baris endowmen murni 5 tahun (NSP Rp69.495.010; <em>P</em> Rp15.922.143).</li>
    <li>Pengisian baris endowmen penuh 5 tahun (NSP Rp75.294.284; <em>P</em> Rp17.250.828).</li>
    <li>Pengisian baris seumur hidup ilustrasi (NSP Rp29.245.283; <em>P</em> Rp2.339.623).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel terisi menyajikan dua satuan sejajar (per Rp1 dan untuk <em>U</em> = Rp100.000.000) agar mudah diskalakan ke nominal brosur berapa pun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi baris berjangka dan endowmen murni terlebih dahulu, lalu isi baris endowmen penuh melalui penjumlahan, kemudian cek ulang memakai rumus 1 &minus; <em>d</em> <em>&auml;</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan <em>U</em> = Rp100 jt (<em>i</em> = 6%): Berjangka 5 th = Rp1.328.683/th; Seumur hidup (<em>&auml;</em><sub><em>x</em></sub> = 12,50) = Rp2.339.623/th; Endowmen murni 5 th = Rp15.922.143/th; Endowmen penuh 5 th = Rp17.250.828/th. Rasio proteksi (<em>U</em>/<em>P</em>): 75,3&times;; 42,7&times;; 6,3&times;; dan 5,8&times;. Latihan: hitung premi kotor endowmen penuh bila biaya operasional 15% dari premi kotor (jawaban: Rp17.250.828 / 0,85 = Rp20.295.092/th).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka diverifikasi konsisten dengan Bab 2 sampai Bab 8 (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan siap pakai pada studi brosur Bab 14 dan perencanaan proteksi Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai premi tahunan seumur hidup tanpa memberi catatan bahwa <em>&auml;</em><sub><em>x</em></sub> = 12,50 berasal dari asumsi ilustrasi terpisah dari tabel kohort 5 tahun.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan audit vertikal (antar-baris) dan horizontal (antar-kolom) pada tabel premi sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit vertikal aditivitas: Baris Berjangka + Baris Endowmen Murni = Baris Endowmen Penuh.</li>
    <li>Audit horizontal perkalian: Kolom Premi Tahunan &times; Kolom Anuitas = Kolom NSP.</li>
    <li>Audit urutan harga: Berjangka &lt; Seumur hidup &lt; Endowmen penuh.</li>
    <li>Audit batas: seluruh nilai NSP per Rp1 berada ketat di dalam (0, 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel yang sehat selalu lolos dua cek silang: jumlah baris (aditivitas komponen) dan perkalian baris (prinsip kesetaraan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kolom selisih audit pada sisi paling kanan tabel; setiap baris wajib menunjukkan selisih nol (maksimal beberapa rupiah akibat pembulatan tampilan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek vertikal NSP: 5.799.274 + 69.495.010 = 75.294.284 (selisih Rp0). Cek horizontal endowmen penuh: 17.250.828 &times; 4,364677 = Rp75.294.282 (selisih Rp2 karena pembulatan rupiah). Cek urutan: 1.328.683 &lt; 2.339.623 &lt; 17.250.828. Latihan: sebutkan dampak bila salah satu sel NSP terketik 0,579927 bukan 0,057993 (jawaban: audit vertikal dan urutan harga langsung gagal).</p>

  <h4>Batas Cakupan</h4>
  <p>Praktik audit silang dua arah selaras dengan SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi risiko kesalahan tabel sebelum mengerjakan soal campuran di Bab 12–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya angka akhir rupiah tanpa memeriksa aditivitas antar-baris komponennya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tabel premi sederhana untuk menghitung cepat penawaran polis dengan uang pertanggungan baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala ke <em>U</em> = Rp250.000.000 dan <em>U</em> = Rp750.000.000.</li>
    <li>Kombinasi dua polis: misalnya berjangka Rp500 jt ditambah endowmen Rp100 jt.</li>
    <li>Menghitung sisa anggaran untuk membeli polis kedua dari plafon tetap.</li>
    <li>Konversi premi bersih ke premi kotor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kombinasi beberapa polis pada peserta yang sama, premi bersih total adalah jumlah langsung premi bersih masing-masing polis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil faktor per Rp1 dari tabel Bab 10C, kalikan dengan masing-masing <em>U</em>, lalu jumlahkan totalnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang kepala keluarga menginginkan proteksi berjangka Rp500 jt dan endowmen 5 tahun Rp100 jt (<em>i</em> = 6%). Premi bersih total = 5 &times; 1.328.683 + 1 &times; 17.250.828 = 6.643.415 + 17.250.828 = Rp23.894.243/tahun. Latihan: jika ia memiliki anggaran premi bersih Rp30.000.000/th dan wajib membeli endowmen Rp100 jt, berapa <em>U</em> berjangka maksimal yang bisa ditambahkan? (jawaban: Rp959.535.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan diskon gabungan polis komersial (OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan dalam studi kasus perencanaan keluarga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai rasio proteksi (<em>U</em>/<em>P</em>) secara langsung alih-alih menghitung total manfaat dibagi total premi.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kolom asumsi peluang bertahan dan jumlah klaim agar tabel premi dapat diverifikasi ulang oleh pihak ketiga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom <sub><em>n</em></sub><em>p</em><sub>0</sub> untuk durasi kontrak.</li>
    <li>Kolom total peluang klaim 1 &minus; <sub><em>n</em></sub><em>p</em><sub>0</sub>.</li>
    <li>Catatan eksplisit mengenai ketidakterbandingan jika tabel kohort berbeda.</li>
    <li>Pencantuman tingkat bunga evaluasi di judul tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua tarif premi asuransi hanya dapat dibandingkan secara adil apabila judul tabel mencantumkan tiga pengikat: kohort/usia masuk, tingkat bunga evaluasi <em>i</em>, dan definisi beban biaya (bersih/kotor).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis baris keterangan header tepat di bawah judul tabel yang memuat ketiga parameter tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Header baku tabel Bab 10: 'Premi Bersih Tahunan (<em>i</em> = 6%, Kohort Ilustrasi <em>l</em><sub>0</sub>=1.000, Klaim Akhir Tahun, Tanpa Biaya)'. Dengan header ini, siapa pun langsung tahu mengapa angka Rp1.328.683 tidak dapat disamakan begitu saja dengan brosur usia 55 tahun. Latihan: sebutkan satu dampak jika tingkat bunga evaluasi dinaikkan ke 8% pada tabel ini (jawaban: seluruh NSP dan premi tahunan turun).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga akuntabilitas dokumentasi sesuai standar OJK (2022) dan SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 10 sebelum memasuki analisis kesalahan umum pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan tabel premi bersih dari satu buku dengan tabel premi kotor dari brosur komersial tanpa menyamakan basis biaya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum asuransi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan empat jenis kesalahan paling sering terjadi saat menghitung premi serta cadangan asuransi, lengkap dengan cara mendeteksi dan memperbaikinya secara tuntas.</p>

  <details>
  <summary><h3>A. Melupakan peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi distorsi tarif yang timbul ketika perhitungan memakai anuitas pasti dan nilai sekarang pasti tanpa pembobot <sub><em>t</em></sub><em>p</em><sub>0</sub>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: memakai <em>&auml;</em><sub><em>n</em>|<em>i</em></sub> sebagai penyebut premi tahunan.</li>
    <li>Kasus 2: menghitung endowmen murni sebagai <em>U v</em><sup><em>n</em></sup> tanpa faktor <sub><em>n</em></sub><em>p</em><sub>0</sub>.</li>
    <li>Arah bias: penyebut terlalu besar membuat premi terlalu kecil; endowmen murni tanpa <sub><em>n</em></sub><em>p</em><sub>0</sub> terlalu mahal.</li>
    <li>Cara deteksi cepat dari rasio hidup/pasti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengabaikan peluang hidup pada manfaat bertahan murni menyebabkan kelebihan taksir sebesar (1 &minus; <sub><em>n</em></sub><em>p</em><sub>0</sub>) <em>U v</em><sup><em>n</em></sup>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menekan kalkulator, lingkari setiap arus kas dan tanyakan: 'Apakah pembayaran ini tetap terjadi jika tertanggung sudah meninggal?' Jika tidak, wajib dikalikan <sub><em>t</em></sub><em>p</em><sub>0</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>U</em> = Rp100 jt, <em>n</em> = 5, <em>i</em> = 6%: nilai salah <em>U v</em><sup>5</sup> = Rp74.725.817, sedangkan nilai benar endowmen murni <sub>5</sub><em>E</em><sub>40</sub> &times; <em>U</em> = Rp69.495.010 (selisih lebih bayar Rp5.230.807 per polis!). Latihan: hitung besar persentase kelebihan taksir tersebut (jawaban: tepat 7%, sama dengan 1 &minus; 0,930).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan paling klasik dalam peralihan dari Matematika Keuangan pasti ke aktuaria dasar (CEPAR, 2013).</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali pelajaran penting dari Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur satu bagian memakai peluang hidup (pembilang) tetapi melupakan peluang hidup di bagian lain (penyebut).</p>

  </details>

  <details>
  <summary><h3>B. Salah tingkat bunga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur dampak kesalahan pemakaian tingkat bunga nominal vs efektif serta kesalahan arah tanda eksponen diskonto.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan tingkat bunga efektif tahunan <em>i</em> dengan nominal <em>j</em><sub><em>m</em></sub> yang dimajemukkan <em>m</em> kali.</li>
    <li>Salah konversi <em>d</em> = <em>i</em> / (1 + <em>i</em>) tertukar dengan <em>i</em>.</li>
    <li>Kesalahan tanda: mengalikan dengan (1 + <em>i</em>)<sup><em>t</em></sup> alih-alih (1 + <em>i</em>)<sup>&minus;<em>t</em></sup>.</li>
    <li>Uji kewajaran nilai <em>v</em> selalu berada pada selang (0, 1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tingkat bunga nominal <em>j</em><sub>12</sub> = 6% majemuk bulanan, tingkat efektif tahunannya adalah <em>i</em> = (1 + 0,06/12)<sup>12</sup> &minus; 1 = 0,061678, bukan 0,060000.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu selaraskan satuan periode tingkat bunga dengan satuan periode tabel kohort (tahunan ke tahunan) sebelum menghitung faktor <em>v</em> = 1 / (1 + <em>i</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada polis seumur hidup ilustrasi (<em>&auml;</em><sub><em>x</em></sub> = 12,50, <em>i</em> = 6%) seseorang salah memakai <em>i</em> = 0,06 alih-alih <em>d</em> = 0,056604 pada rumus 1 &minus; <em>d</em> <em>&auml;</em><sub><em>x</em></sub>, ia memperoleh <em>A</em><sub><em>x</em></sub> = 0,250000 alih-alih 0,292453 (kurang taksir 14,5%!). Latihan: cek apakah nilai <em>v</em> untuk <em>i</em> = 6% mungkin bernilai 1,06 (jawaban: tidak, nilai itu faktor akumulasi bukan diskonto).</p>

  <h4>Batas Cakupan</h4>
  <p>Kepatuhan satuan bunga mengacu pada Millersville University (2020).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah hitung serupa saat menguji variasi <em>i</em> = 5% pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka persen bulat (6) alih-alih desimal (0,06) ke dalam rumus <em>v</em> = 1 / (1 + <em>i</em>).</p>

  </details>

  <details>
  <summary><h3>C. Salah waktu manfaat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki kesalahan pergeseran satu tahun pada pangkat faktor diskonto antara pembayaran awal tahun dan akhir tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klaim kematian di akhir tahun ke-(<em>t</em>+1) didiskontokan dengan <em>v</em><sup><em>t</em>+1</sup>, bukan <em>v</em><sup><em>t</em></sup>.</li>
    <li>Premi tahunan di awal tahun ke-(<em>t</em>+1) didiskontokan dengan <em>v</em><sup><em>t</em></sup>, bukan <em>v</em><sup><em>t</em>+1</sup>.</li>
    <li>Menggambar garis waktu (<em>timeline</em>) 0..<em>n</em> sebelum menulis satu pun rumus.</li>
    <li>Besar selisih kesalahan satu tahun tepat sebesar faktor (1 + <em>i</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran seluruh klaim satu tahun lebih awal menghasilkan nilai NSP yang terlalu besar sebesar faktor (1 + <em>i</em>); pergeseran seluruh premi satu tahun lebih lambat mengubah <em>&auml;</em> menjadi <em>a</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib gambar garis waktu sederhana untuk <em>t</em> = 0, 1, 2, ..., <em>n</em>; tandai panah ke atas untuk premi dan panah ke bawah untuk klaim sebelum membentuk penjumlahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada polis berjangka 5 tahun (<em>U</em> = Rp100 jt, <em>i</em> = 6%), bila seluruh klaim salah didiskontokan dengan <em>v</em><sup><em>t</em></sup> (terlalu maju 1 tahun), NSP melonjak dari Rp5.799.274 menjadi Rp6.147.230 (kelebihan tepat 6% = Rp347.956). Latihan: jika seseorang menghitung premi tahunan endowmen memakai <em>a</em><sub>40:5</sub> = 4,059627 alih-alih <em>&auml;</em><sub>40:5</sub> = 4,364677, berapa hasilnya? (jawaban: Rp18.547.094, terlalu mahal 7,5%).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar konsistensi garis waktu merupakan prosedur baku SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Sangat krusial untuk mencegah kekeliruan di latihan Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus tanpa mengaitkan setiap indeks pangkat ke posisi tahun pada garis waktu.</p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur audit empat langkah untuk mendeteksi dan memperbaiki hasil perhitungan asuransi yang mencurigakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek garis waktu (awal vs akhir tahun).</li>
    <li>Langkah 2: cek keselarasan satuan bunga (<em>i</em> efektif vs <em>d</em>).</li>
    <li>Langkah 3: cek kehadiran faktor peluang (<sub><em>t</em></sub><em>p</em><sub>0</sub> dan <em>q</em><sub><em>t</em></sub>).</li>
    <li>Langkah 4: cek batas matematis dan keseimbangan kohort akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar kesalahan hitung asuransi dapat ditemukan dalam kurang dari dua menit bila diperiksa secara berurutan: waktu, bunga, peluang, dan batas terminal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan daftar periksa 4 langkah ini sebagai lembar audit wajib di samping kalkulator saat mengerjakan soal cerita Bab 14 maupun kasus Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus temuan: seorang analis melaporkan premi tahunan berjangka 5 tahun (<em>U</em> = Rp100 jt, <em>i</em> = 6%) sebesar Rp2.800.000. Uji batas atas: biaya klaim tahun terburuk (tahun ke-5) hanya <em>v q</em><sub>4</sub> <em>U</em> = Rp1.791.258. Karena Rp2.800.000 melampaui biaya tahun terburuk sekalipun, analis langsung tahu ada kesalahan tanpa perlu mengulang seluruh tabel. Latihan: sebutkan dua uji batas pertama bila seseorang memperoleh <em>A</em><sub>40:5</sub> = 1,04 (jawaban: gagal uji batas atas <em>A</em> &lt; 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Berbasis daftar periksa audit kuantitatif SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung sebagai alat koreksi mandiri pada Bab 12–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus seluruh hitungan dari awal tanpa menandai letak kesalahan spesifiknya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan tertukar antara peluang bersyarat <em>q</em><sub><em>t</em></sub>, peluang bertahan <sub><em>t</em></sub><em>p</em><sub>0</sub>, dan peluang tertunda <sub><em>t</em>|</sub><em>q</em><sub>0</sub>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi penyebut: <em>l</em><sub>0</sub> (dari awal) vs <em>l</em><sub><em>t</em></sub> (dari awal tahun ke-(<em>t</em>+1).</li>
    <li>Pastikan jumlah peluang tertunda + <sub><em>n</em></sub><em>p</em><sub>0</sub> = 1.</li>
    <li>Ingat <em>q</em><sub><em>t</em></sub> tidak boleh dijumlahkan langsung untuk memperoleh peluang meninggal <em>n</em> tahun.</li>
    <li>Verifikasi bahwa <sub><em>t</em>|</sub><em>q</em><sub>0</sub> = <sub><em>t</em></sub><em>p</em><sub>0</sub> &times; <em>q</em><sub><em>t</em></sub>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan langsung &sum; <em>q</em><sub><em>t</em></sub> selalu melebihi peluang kematian sebenarnya 1 &minus; <sub><em>n</em></sub><em>p</em><sub>0</sub> karena mengabaikan bahwa peserta yang sudah meninggal tidak lagi terkena risiko pada tahun berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua besaran secara terpisah pada tabel kohort 5 tahun untuk membuktikan perbedaannya secara konkret.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel buku ini: jumlah langsung <em>q</em><sub>0</sub> + <em>q</em><sub>1</sub> + <em>q</em><sub>2</sub> + <em>q</em><sub>3</sub> + <em>q</em><sub>4</sub> = 0,010000 + 0,012121 + 0,014315 + 0,016598 + 0,018987 = 0,072021, sedangkan peluang kematian 5 tahun yang benar adalah 70 / 1.000 = 0,070000. Selisih 0,002021 terjadi akibat penghitungan ganda. Latihan: kapan selisih ini menjadi sangat besar? (jawaban: saat durasi panjang atau tingkat kematian tinggi).</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai kaidah probabilitas bersyarat dasar CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari penghitungan ganda pada soal campuran Bab 12 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan persentase kematian tahunan 1% + 1,2% + 1,4% + ... untuk menaksir peluang klaim multiperiode.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan premi tunggal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertingkat khusus premi bersih tunggal (NSP) lengkap dengan variasi tingkat bunga i = 5%, manfaat menurun, dan pembahasan langkah demi langkah.</p>

  <details>
  <summary><h3>A. Soal sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketepatan menghitung NSP berjangka, endowmen murni, dan endowmen penuh pada tingkat bunga baru <em>i</em> = 5%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung faktor diskonto <em>v</em> = 1 / 1,05 = 0,952381.</li>
    <li>Gunakan tabel kohort baku <em>l</em> = [1.000, 990, 978, 964, 948, 930].</li>
    <li>Hitung NSP untuk <em>U</em> = Rp200.000.000.</li>
    <li>Bandingkan arah perubahan terhadap hasil <em>i</em> = 6%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan tingkat bunga evaluasi dari 6% menjadi 5% menurunkan kekuatan diskonto sehingga seluruh nilai NSP wajib meningkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan berurutan: hitung <em>v</em><sup>1</sup>..<em>v</em><sup>5</sup>, hitung <em>A</em><sup>1</sup><sub>40:5</sub> dan <sub>5</sub><em>E</em><sub>40</sub> per Rp1, jumlahkan menjadi <em>A</em><sub>40:5</sub>, lalu kalikan dengan Rp200.000.000.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil pada <em>i</em> = 5% dan <em>U</em> = Rp200.000.000: <em>A</em><sup>1</sup><sub>40:5</sub> = 0,059769 (NSP berjangka Rp11.953.720); <sub>5</sub><em>E</em><sub>40</sub> = 0,728679 (NSP endowmen murni Rp145.735.867); <em>A</em><sub>40:5</sub> = 0,788448 (NSP endowmen penuh Rp157.689.587). Latihan: cek batas bawah <em>U v</em><sup>5</sup> untuk <em>i</em> = 5% (jawaban: Rp156.705.233).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh angka menggunakan tabel ilustrasi baku buku ini (CEPAR, 2013; SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji fleksibilitas pembaca saat parameter bunga bergeser dari acuan Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan NSP <em>i</em> = 6% dengan 2 tanpa menghitung ulang faktor diskonto untuk <em>i</em> = 5%.</p>

  </details>

  <details>
  <summary><h3>B. Soal pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan NSP berjangka level terhadap NSP berjangka menurun linier untuk sisa utang Rp100 jt selama 5 tahun (<em>i</em> = 6%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jadwal manfaat level: Rp100 jt tiap tahun selama 5 tahun.</li>
    <li>Jadwal manfaat menurun: Rp100 jt, Rp80 jt, Rp60 jt, Rp40 jt, Rp20 jt.</li>
    <li>Hitung selisih NSP rupiah dan persentase penghematan.</li>
    <li>Tafsirkan alasan penghematan lebih besar daripada sekadar rata-rata manfaat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena manfaat berjangka menurun mengecil tepat pada tahun-tahun ketika peluang kematian <em>d</em><sub><em>t</em></sub> membesar, penghematannya melampaui rasio rata-rata nominal manfaat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kolom <em>U</em><sub><em>t</em></sub> terpisah di sebelah kolom (<em>d</em><sub><em>t</em></sub>/<em>l</em><sub>0</sub>) <em>v</em><sup><em>t</em>+1</sup>, kalikan per baris, lalu jumlahkan seluruh lima baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil <em>i</em> = 6%: NSP berjangka level = Rp5.799.274; NSP berjangka menurun = Rp3.279.026 (hemat 43,46%!). Bandingkan dengan rata-rata manfaat (Rp60 jt = 60% dari Rp100 jt, hanya hemat 40%). Latihan: hitung penghematan tambahan akibat profil risiko yang naik (jawaban: 3,46 poin persentase).</p>

  <h4>Batas Cakupan</h4>
  <p>Relevan untuk literasi asuransi jiwa kredit sesuai konteks umum industri (OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep berjangka menurun yang diperkenalkan pada Bab 6A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira NSP berjangka menurun tepat sama dengan 60% dari NSP berjangka level tanpa memperhitungkan distribusi kematian tiap tahun.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung NSP gabungan yang memadukan proteksi berjangka 5 tahun dengan manfaat bertahan berbeda besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus: manfaat kematian Rp100.000.000 bila wafat dalam 5 tahun, dan manfaat hidup Rp150.000.000 bila bertahan hingga akhir tahun ke-5.</li>
    <li>Pemisahan menjadi dua komponen terpisah: 100 jt &times; <em>A</em><sup>1</sup><sub>40:5</sub> + 150 jt &times; <sub>5</sub><em>E</em><sub>40</sub>.</li>
    <li>Periksa bahwa rumus cepat 1 &minus; <em>d</em> <em>&auml;</em> tidak dapat dipakai langsung bila kedua manfaat berbeda.</li>
    <li>Penambahan beban biaya akuisisi 10% dari premi tunggal kotor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kontrak dengan manfaat kematian <em>U</em><sub>1</sub> dan manfaat jatuh tempo <em>U</em><sub>2</sub> (<em>U</em><sub>1</sub> &ne; <em>U</em><sub>2</sub>), berlaku NSP = <em>U</em><sub>1</sub> <em>A</em><sup>1</sup><sub><em>x</em>:<em>n</em></sub> + <em>U</em><sub>2</sub> <sub><em>n</em></sub><em>E</em><sub><em>x</em></sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pecah kembali menjadi suku berjangka dan suku endowmen murni; identifikasi nilai <em>U</em> masing-masing secara cermat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>i</em> = 6%: NSP = 100 jt &times; 0,057993 + 150 jt &times; 0,694950 = Rp5.799.274 + Rp104.242.515 = Rp110.041.789. Bila biaya 10% dari premi kotor, premi tunggal kotor = Rp110.041.789 / 0,90 = Rp122.268.654. Latihan: berapa NSP jika manfaat hidup hanya Rp50 jt dan manfaat kematian tetap Rp100 jt? (jawaban: Rp40.546.779).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada desain produk dwiguna bertingkat standar CEPAR (2013) dan SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke studi kasus dana pendidikan bertahap di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai identitas 1 &minus; <em>d</em> <em>&auml;</em><sub>40:5</sub> untuk kontrak yang manfaat hidupnya lebih besar daripada manfaat kematiannya.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan kunci langkah kerja dan titik rawan yang perlu diperiksa ulang pada seluruh soal Bab 12A sampai 12C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan hasil <em>i</em> = 5% terhadap batas bawah <em>U v</em><sup>5</sup>.</li>
    <li>Verifikasi bobot waktu pada soal berjangka menurun.</li>
    <li>Verifikasi pemisahan <em>U</em><sub>1</sub> dan <em>U</em><sub>2</sub> pada soal campuran.</li>
    <li>Audit ulang pembulatan akhir ke rupiah terdekat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan yang baik selalu memuat tiga baris pemeriksaan: uji satuan, uji batas, dan uji sensitivitas arah terhadap tingkat bunga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jawaban mandiri dengan tiga cek cepat di atas sebelum membaca angka final.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal 12A (<em>i</em> = 5%, <em>U</em> = Rp200 jt): NSP endowmen penuh Rp157.689.587 naik dibanding 2 &times; Rp75.294.284 = Rp150.588.568 (<em>i</em> = 6%), konsisten dengan arah penurunan bunga. Pada soal 12B: NSP menurun Rp3.279.026 berada di bawah 60% &times; Rp5.799.274 = Rp3.479.564. Latihan: tulis ulang cek batas atas soal 12C (jawaban: di bawah Rp150 jt karena faktor diskonto dan sebagian peserta hanya menerima Rp100 jt).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengikuti pola audit pedagogis SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi paket evaluasi premi tunggal sebelum beralih ke paket premi tahunan (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencocokkan angka akhir tanpa menuliskan persamaan suku demi suku sehingga kesalahan kecil tidak terdeteksi.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghimpun hasil latihan NSP <em>i</em> = 5%, berjangka menurun, dan campuran dalam satu catatan referensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat rasio sensitivitas perubahan bunga 6% ke 5% pada tiap jenis polis.</li>
    <li>Catat penghematan 43,46% pada skema berjangka menurun.</li>
    <li>Catat rumus umum <em>U</em><sub>1</sub> <em>A</em><sup>1</sup> + <em>U</em><sub>2</sub> <sub><em>n</em></sub><em>E</em>.</li>
    <li>Pisahkan lembar <em>i</em> = 5% dari lembar acuan <em>i</em> = 6%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan NSP akibat penurunan bunga dari 6% ke 5% adalah +3,06% untuk berjangka 5 tahun dan +4,72% untuk endowmen penuh 5 tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom delta persen (%) untuk menumbuhkan kepekaan risiko suku bunga (durasi) pada pembaca.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensitivitas endowmen penuh (+4,72%) lebih tinggi daripada berjangka (+3,06%) karena arus kas endowmen terkonsentrasi di tahun ke-5 sehingga memiliki durasi efektif lebih panjang. Latihan: jelaskan mana yang paling peka terhadap perubahan bunga, berjangka 5 tahun atau seumur hidup (jawaban: seumur hidup).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kepekaan suku bunga mengacu pada dasar valuasi SOA (2012) dan terhubung dengan konsep durasi Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi premi tunggal dan mengantar ke evaluasi premi tahunan di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan hasil latihan <em>i</em> = 5% ke dalam tabel <em>i</em> = 6% tanpa label pemisah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan premi tahunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan paket latihan bertingkat untuk premi bersih tahunan tetap: perubahan bunga i = 5%, masa bayar terbatas 3 tahun, manfaat campuran, serta pembahasan lengkapnya.</p>

  <details>
  <summary><h3>A. Soal sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung premi bersih tahunan polis berjangka dan endowmen 5 tahun pada <em>i</em> = 5% dan <em>U</em> = Rp200.000.000.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung nilai penyebut <em>&auml;</em><sub>40:5</sub> pada <em>i</em> = 5%.</li>
    <li>Gunakan NSP yang sudah diperoleh pada Bab 12A.</li>
    <li>Hitung <em>P</em><sub>berjangka</sub> dan <em>P</em><sub>endowmen</sub> per tahun.</li>
    <li>Bandingkan terhadap 2 &times; premi pada <em>i</em> = 6%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>i</em> = 5% dan kohort baku, <em>&auml;</em><sub>40:5</sub> = 4,442593 (naik dari 4,364677 pada <em>i</em> = 6% karena diskonto lebih kecil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi NSP 12A langsung dengan <em>&auml;</em><sub>40:5</sub> = 4,442593 tanpa mengulang penjumlahan manfaat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil <em>U</em> = Rp200 jt, <em>i</em> = 5%: <em>P</em><sub>berjangka</sub> = Rp11.953.720 / 4,442593 = Rp2.690.708/th; <em>P</em><sub>endowmen</sub> = Rp157.689.587 / 4,442593 = Rp35.494.940/th. Bandingkan dengan 2 &times; premi <em>i</em> = 6% (Rp2.657.366 dan Rp34.501.656). Latihan: hitung selisih kenaikan premi endowmen akibat bunga turun 1 poin persen (jawaban: Rp993.284/th).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh angka menggunakan parameter premi bersih tanpa biaya (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan langsung hasil NSP dari Bab 12A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi NSP <em>i</em> = 5% dengan penyebut <em>&auml;</em><sub>40:5</sub> milik <em>i</em> = 6%.</p>

  </details>

  <details>
  <summary><h3>B. Soal pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan polis endowmen 5 tahun (<em>U</em> = Rp100 jt, <em>i</em> = 6%) antara bayar penuh 5 tahun dan bayar terbatas 3 tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung anuitas bayar terbatas <em>&auml;</em><sub>40:3</sub> = 1 + <sub>1</sub><em>E</em><sub>40</sub> + <sub>2</sub><em>E</em><sub>40</sub>.</li>
    <li>Hitung premi tahunan 3-pay <sub>3</sub><em>P</em><sub>40:5</sub> = NSP / <em>&auml;</em><sub>40:3</sub>.</li>
    <li>Bandingkan total nominal premi yang disetor (3 &times; <sub>3</sub><em>P</em> vs 5 &times; <em>P</em>).</li>
    <li>Jelaskan mengapa total nominal 3-pay lebih kecil meski angsurannya lebih besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premi masa bayar terbatas 3 tahun untuk endowmen 5 tahun memenuhi <sub>3</sub><em>P</em><sub>40:5</sub> = <em>U</em> &times; <em>A</em><sub>40:5</sub> / <em>&auml;</em><sub>40:3</sub> (CEPAR, 2013; SOA, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan tiga baris pertama (<em>t</em> = 0, 1, 2) dari tabel <sub><em>t</em></sub><em>E</em><sub>40</sub> untuk mendapatkan penyebut <em>&auml;</em><sub>40:3</sub>, lalu bagi NSP Rp75.294.284 dengan penyebut tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan <em>&auml;</em><sub>40:3</sub> = 1,000000 + 0,933962 + 0,870417 = 2,804379, diperoleh <sub>3</sub><em>P</em> = Rp75.294.284 / 2,804379 = Rp26.848.828/th. Total nominal 3-pay = Rp80.546.484, sedangkan total nominal 5-pay = Rp86.254.139 (lebih kecil Rp5.707.655 karena dana terkumpul lebih awal sehingga bunga bekerja lebih lama). Latihan: hitung rasio angsuran tahunan 3-pay terhadap 5-pay (jawaban: 1,56 kali).</p>

  <h4>Batas Cakupan</h4>
  <p>Memperlihatkan efek nilai waktu uang murni pada pemadatan masa bayar premi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi data masukan utama bagi simulasi cadangan <em>paid-up</em> di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap total nominal 3 &times; <sub>3</sub><em>P</em> harus sama dengan 5 &times; <em>P</em>.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung premi bersih tahunan untuk polis campuran Bab 12C (manfaat kematian Rp100 jt, manfaat hidup Rp150 jt, masa bayar 5 tahun).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil NSP campuran Rp110.041.789 dari Bab 12C.</li>
    <li>Bagi dengan <em>&auml;</em><sub>40:5</sub> = 4,364677.</li>
    <li>Cek kewajaran terhadap premi endowmen standar Rp100 jt dan Rp150 jt.</li>
    <li>Tambahkan simulasi premi kotor dengan biaya 12%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai premi tahunan campuran selalu berada ketat di antara premi endowmen <em>U</em> = Rp100 jt dan premi endowmen <em>U</em> = Rp150 jt karena hanya manfaat hidupnya yang dinaikkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip aditivitas: <em>P</em><sub>campuran</sub> = <em>P</em><sub>endowmen 100jt</sub> + <em>P</em><sub>murni 50jt</sub>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada <em>i</em> = 6%: <em>P</em><sub>campuran</sub> = Rp110.041.789 / 4,364677 = Rp25.211.900/th. Cek posisi: lebih besar dari Rp17.250.828 (endowmen 100 jt) dan lebih kecil dari Rp25.876.242 (endowmen 150 jt). Latihan: hitung selisih Rp25.876.242 &minus; Rp25.211.900 (jawaban: Rp664.342/th, tepat sama dengan premi berjangka Rp50 jt!).</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai dengan prinsip aditivitas linear premi bersih SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan keterampilan dekomposisi manfaat bertingkat untuk produk pendidikan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan premi tahunan endowmen 100 jt dengan rata-rata (100+150)/2 = 125 jt secara salah.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum pemeriksaan tiga jalur atas soal Bab 13A, 13B, dan 13C.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji perkalian balik <em>P</em> &times; <em>&auml;</em> = NSP.</li>
    <li>Uji batas logis posisi harga antar-skema.</li>
    <li>Uji arah perubahan saat bunga atau masa bayar berubah.</li>
    <li>Identifikasi galat pembulatan wajar (&le; Rp5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban premi tahunan sah apabila selisih antara <em>P</em> &times; <em>&auml;</em> dan NSP berada di bawah satu rupiah dikalikan nilai anuitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perkalian balik langsung dari angka rupiah akhir yang dibulatkan dan catat besar selisih pembulatannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji 13A endowmen: 35.494.940 &times; 4,442593 = Rp157.689.588 (selisih Rp1). Uji 13B: 26.848.828 &times; 2,804379 = Rp75.294.285 (selisih Rp1). Uji 13C: 25.211.900 &times; 4,364677 = Rp110.041.789 (selisih Rp0). Latihan: lakukan uji serupa untuk berjangka 13A (jawaban: 2.690.708 &times; 4,442593 = Rp11.953.720).</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai standar verifikasi numerik buku ajar SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi soal kontekstual brosur di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima selisih ribuan rupiah sebagai pembulatan padahal pasti berasal dari salah ketik atau salah indeks.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan dua soal mandiri tambahan untuk memperkuat kelancaran menghitung masa bayar terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung premi endowmen 5 tahun (<em>U</em> = Rp100 jt) bila dibayar 2 tahun saja.</li>
    <li>Hitung premi berjangka 5 tahun (<em>U</em> = Rp100 jt) bila dibayar 3 tahun saja.</li>
    <li>Bandingkan dengan angsuran 5 tahun.</li>
    <li>Uji perkalian balik kedua jawaban.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin singkat masa bayar <em>m</em>, semakin tinggi angsuran tahunan namun semakin kecil total nominal pembayaran akibat efek bunga majemuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>&auml;</em><sub>40:2</sub> = 1,000000 + 0,933962 = 1,933962 dan <em>&auml;</em><sub>40:3</sub> = 2,804379.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berjangka 5 tahun bayar 3 tahun: Rp5.799.274 / 2,804379 = Rp2.067.935/th (total Rp6.203.805 vs Rp6.643.415 pada 5-pay). Endowmen 5 tahun bayar 2 tahun: Rp75.294.284 / 1,933962 = Rp38.932.659/th (total Rp77.865.318 vs Rp86.254.139 pada 5-pay). Latihan: cek berapa persen total nominal dihemat pada endowmen 2-pay dibanding 5-pay (jawaban: 9,73%).</p>

  <h4>Batas Cakupan</h4>
  <p>Berdasarkan kohort tetap <em>i</em> = 6% (CEPAR, 2013).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman masa bayar terbatas sebelum Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi premi 5-pay dengan faktor 2/5 secara linier tanpa mempertimbangkan bunga dan peluang bertahan.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa perubahan masa bayar dari 5 menjadi 3 tahun tetap menggunakan peluang bertahan dari tabel yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek suku <em>&auml;</em><sub>40:3</sub> hanya mengambil indeks <em>t</em> = 0, 1, 2.</li>
    <li>Cek bahwa peluang kematian tahun ke-4 dan ke-5 tidak memengaruhi penyebut 3-pay.</li>
    <li>Pahami bahwa risiko kematian tahun ke-4 dan ke-5 tetap berada penuh di pembilang NSP.</li>
    <li>Pastikan <em>&auml;</em><sub>40:3</sub> &lt; <em>&auml;</em><sub>40:5</sub>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat masa bayar dipersingkat menjadi <em>m</em> &lt; <em>n</em>, premi masuk berhenti di <em>t</em> = <em>m</em> &minus; 1, tetapi perlindungan klaim tetap aktif hingga <em>t</em> = <em>n</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis indeks akhir penyebut (<em>m</em> &minus; 1) dan indeks akhir pembilang (<em>n</em> &minus; 1) secara terpisah sebelum menghitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3-pay 5-year endowment: pembilang menjumlahkan klaim <em>d</em><sub>0</sub>..<em>d</em><sub>4</sub> ditambah <em>l</em><sub>5</sub>, sedangkan penyebut hanya menjumlahkan pembayaran peserta hidup <em>l</em><sub>0</sub>, <em>l</em><sub>1</sub>, <em>l</em><sub>2</sub>. Latihan: sebutkan siapa yang tidak membayar premi ke-4 dan ke-5 (jawaban: seluruh peserta, baik yang masih hidup maupun yang sudah wafat, karena polis sudah lunas).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi penulisan indeks selaras dengan SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kebingungan pada status polis bebas premi (<em>paid-up</em>) di Bab 17 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong tabel manfaat menjadi 3 tahun saat masa bayar dipendekkan menjadi 3 tahun.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita memilih polis</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih literasi pembaca dalam membedah klaim brosur polis asuransi, menerjemahkan bahasa pemasaran ke persamaan premi bersih, dan membandingkan alternatif secara objektif.</p>

  <details>
  <summary><h3>A. Membaca brosur polis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring lima informasi wajib dari setiap brosur atau ringkasan informasi produk (RIPLAY) sebelum melakukan perhitungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Besar uang pertanggungan kematian (<em>U</em><sub>1</sub>) dan manfaat jatuh tempo (<em>U</em><sub>2</sub>).</li>
    <li>Durasi perlindungan (<em>n</em>) dan durasi bayar premi (<em>m</em>).</li>
    <li>Besar premi kotor dan jadwal pembayaran (tahunan/bulanan).</li>
    <li>Status manfaat: dijamin penuh vs ilustrasi tidak dijamin (sesuai OJK, 2022).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan ketentuan keterbukaan informasi produk OJK (2022), perusahaan wajib memisahkan bagian manfaat yang dijamin dari proyeksi nilai tunai yang bergantung pada kinerja investasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar 5 baris dari teks brosur: Jenis Manfaat, Uang Pertanggungan, Tenor/Masa Bayar, Premi Kotor, dan Syarat Penghentian Polis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh klaim brosur: 'Bayar hanya Rp21.563.535/tahun selama 5 tahun, terima pasti Rp100.000.000 di akhir tahun ke-5 dan proteksi jiwa Rp100.000.000.' Dari ekstraksi, ini adalah polis endowmen 5 tahun bayar penuh dengan premi kotor Rp21,56 jt/th. Latihan: sebutkan satu informasi penting yang belum tertera pada klaim brosur tersebut (jawaban: tabel nilai serah bila berhenti di tahun ke-1 hingga ke-4).</p>

  <h4>Batas Cakupan</h4>
  <p>Merujuk pada prinsip keterbukaan informasi produk asuransi di Indonesia (OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal wajib sebelum masuk ke perhitungan Bab 14B.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung percaya pada kalimat promosi 'uang kembali 100%' tanpa membaca biaya akuisisi dan syarat waktu pengembalian.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio biaya implisit (<em>expense loading</em>) sebuah brosur polis terhadap premi bersih acuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung premi bersih acuan <em>P</em> untuk manfaat yang persis sama.</li>
    <li>Hitung selisih <em>P</em><sub>g</sub> &minus; <em>P</em> sebagai beban biaya tahunan.</li>
    <li>Nyatakan rasio beban terhadap premi kotor: (<em>P</em><sub>g</sub> &minus; <em>P</em>) / <em>P</em><sub>g</sub>.</li>
    <li>Bandingkan dengan alternatif beli berjangka + tabungan terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase beban biaya terhadap premi kotor dihitung dengan rumus <em>e</em> = (<em>P</em><sub>g</sub> &minus; <em>P</em>) / <em>P</em><sub>g</sub> &times; 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan bunga evaluasi <em>i</em> yang dipakai untuk menghitung <em>P</em> realistis dan setara dengan imbal hasil deposito/obligasi pemerintah berjangka sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada brosur Bab 14A (<em>P</em><sub>g</sub> = Rp21.563.535/th) dibanding premi bersih acuan <em>i</em> = 6% (<em>P</em> = Rp17.250.828/th): beban biaya = Rp4.312.707/th atau tepat 20,00% dari premi kotor. Pembeli juga bisa mengecek total bayar 5 tahun = Rp107.817.675 untuk menerima Rp100.000.000 (imbal hasil efektif negatif jika hanya dilihat dari sisi tabungan). Latihan: hitung rasio beban jika premi kotor diturunkan menjadi Rp19.500.000/th (jawaban: 11,53%).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi pembanding <em>i</em> = 6% bersifat ilustrasi pedagogis (SOA, 2012); bukan penilaian terhadap merek produk tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori premi bersih Bab 1B ke evaluasi penawaran nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio beban terhadap premi bersih bukan premi kotor lalu membandingkannya dengan aturan industri.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memutuskan jenis polis yang paling selaras dengan tujuan keuangan dan keterbatasan anggaran keluarga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prioritas proteksi pendapatan besar &rarr; pilih berjangka.</li>
    <li>Prioritas target dana pasti + proteksi &rarr; bandingkan endowmen bersih vs tabungan + berjangka.</li>
    <li>Prioritas warisan jangka panjang &rarr; pertimbangkan seumur hidup.</li>
    <li>Selalu periksa daya tahan bayar premi hingga akhir masa kontrak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan polis yang sehat ditentukan oleh kecocokan antara jenis risiko yang ingin ditutup, horison kebutuhan dana, dan proporsi biaya terhadap manfaat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis keputusan akhir dalam dua kalimat yang memuat alasan kuantitatif (rasio proteksi atau beban biaya) dan satu catatan risiko (penalti berhenti dini).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika keluarga membutuhkan proteksi kematian Rp500 jt dengan anggaran Rp10 jt/th, polis endowmen 5 tahun jelas tidak memadai karena hanya memberi proteksi sekitar Rp46 jt. Polis berjangka 5 tahun (premi bersih Rp6,64 jt/th, bahkan dengan biaya 20% menjadi Rp8,30 jt/th) menutup penuh kebutuhan tersebut. Latihan: sebutkan kapan polis endowmen tetap layak dipertimbangkan (jawaban: saat beban biaya rendah dan pembeli membutuhkan disiplin menabung dengan jaminan setoran selesai bila wafat).</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan berfokus pada kerangka penalaran matematis dan literasi keuangan umum (OJK, 2022), bukan rekomendasi komersial individual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola pikir utama bagi kajian kasus lengkap Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih polis hanya berdasarkan iming-iming bonus jatuh tempo sambil mengabaikan fakta bahwa uang pertanggungannya terlalu kecil untuk melindungi keluarga.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau ulang apakah asumsi dalam perbandingan dua brosur sudah setara (<em>apples-to-apples</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kesetaraan durasi perlindungan <em>n</em> dan masa bayar <em>m</em>.</li>
    <li>Cek kesetaraan uang pertanggungan kematian <em>U</em>.</li>
    <li>Cek kesetaraan frekuensi pembayaran (tahunan vs bulanan).</li>
    <li>Cek ada/tidaknya manfaat tambahan (<em>rider</em>) yang memengaruhi harga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua penawaran polis tidak boleh dibandingkan langsung bila salah satunya memuat manfaat tambahan (penyakit kritis, rawat inap) atau memakai proyeksi bunga yang berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua kolom sejajar dengan tanda centang pada setiap manfaat; kurangi atau beri catatan pada komponen yang tidak simetris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penawaran A berharga Rp20 jt/th untuk endowmen murni, sedangkan Penawaran B berharga Rp23 jt/th dengan tambahan asuransi kecelakaan. Sebelum menilai A lebih murah, pisahkan harga manfaat kecelakaan sekitar Rp1,5 jt/th terlebih dulu. Latihan: sebutkan satu faktor lain yang sering menyembunyikan selisih harga antar-brosur (jawaban: biaya akuisisi dan penalti nilai serah tahun awal).</p>

  <h4>Batas Cakupan</h4>
  <p>Selaras dengan prinsip perbandingan wajar OJK (2022).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesimpulan keliru pada evaluasi kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan proyeksi hasil tidak dijamin dari satu brosur dengan manfaat pasti dari brosur lain.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengecek apakah ilustrasi usia masuk pada brosur cocok dengan usia aktual calon tertanggung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan usia masuk 10 tahun mengubah premi berjangka dan seumur hidup secara drastis.</li>
    <li>Pastikan kelas risiko kesehatan dan status merokok sesuai kondisi sebenarnya.</li>
    <li>Sadari bahwa premi ilustrasi awal hanya berlaku bila lulus seleksi risiko (<em>underwriting</em>).</li>
    <li>Catat ketergantungan tarif terhadap tabel mortalitas yang digunakan perusahaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam praktik asuransi jiwa, <em>underwriting</em> mengelompokkan peserta ke kelas risiko homogen (standar, lebih rendah, atau berisiko tinggi) sehingga premi aktual bisa berbeda dari ilustrasi awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan usia ulang tahun terdekat, jenis kelamin, dan status merokok tercantum jelas di bagian atas halaman brosur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seseorang berusia 40 tahun tidak dapat memakai angka premi ilustrasi usia 30 tahun di brosur promosi. Pada simulasi tabel buku ini, bahkan kenaikan risiko kematian tipis dari tahun ke-1 (<em>q</em><sub>0</sub> = 1,00%) ke tahun ke-5 (<em>q</em><sub>4</sub> = 1,90%) sudah hampir menggandakan biaya risiko murni. Latihan: sebutkan mengapa menyembunyikan riwayat kesehatan saat mendaftar sangat berbahaya (jawaban: berisiko penolakan klaim di kemudian hari).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep seleksi risiko secara umum sesuai CEPAR (2013) tanpa masuk ke pemodelan mortalitas aktuaria.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi literasi pembacaan brosur sebelum beralih ke penaksiran cepat Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tarif brosur promosi bersifat mengikat untuk semua usia dan kondisi kesehatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir beban premi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas cara cepat menaksir kewajaran premi bulanan, biaya tambahan (loading), serta dampak perubahan tingkat bunga tanpa perlu membuka lembar kerja rumit.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir konversi premi tahunan ke premi bulanan menggunakan faktor penyesuaian bunga sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan premi bulanan (12 &times; <em>P</em><sup>(12)</sup>) selalu lebih besar daripada premi tahunan <em>P</em>.</li>
    <li>Rumus aproksimasi standar: <em>P</em><sup>(12)</sup> &approx; (<em>P</em> / 12) &times; [1 + (11/24) <em>i</em>].</li>
    <li>Perbandingan antara faktor aproksimasi bunga murni (~1,0275 pada <em>i</em> = 6%) dan faktor komersial brosur (sering 1,04 sampai 1,08).</li>
    <li>Perhitungan selisih nominal setahun penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pembayaran 12 kali setahun di awal bulan pada <em>i</em> = 6%, rata-rata keterlambatan penerimaan uang dibanding pembayaran penuh di awal tahun adalah 11/24 tahun, sehingga faktor penyesuaian bunga aproksimasi sekitar 1 + (11/24)(0,06) = 1,0275 (SOA, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan premi tahunan dengan faktor 1,0275 lalu bagi 12 untuk menaksir premi bulanan wajar secara cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk premi bersih tahunan endowmen 5 tahun Rp17.250.828 (<em>i</em> = 6%): taksiran bulanan = (17.250.828 / 12) &times; 1,0275 = Rp1.477.102/bulan. Total setahun = Rp17.725.226 (selisih Rp474.398 akibat bunga dan peluang berhenti bayar di tengah tahun). Latihan: jika brosur mengenakan premi bulanan Rp1.550.000 (total Rp18.600.000/th), hitung selisih tambahannya terhadap taksiran wajar (jawaban: Rp874.774/th).</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi fraksional mengacu pada SOA (2012) tanpa menyertakan penyesuaian klaim segera.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan cepat ketika pengguna membandingkan opsi bayar tahunan vs bulanan pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi premi tahunan langsung dengan 12 dan menganggap selisih premi bulanan sebagai kesalahan hitung brosur.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tiga batas taksiran cepat untuk mendeteksi apakah premi pada suatu penawaran terlalu murah (tidak realistis) atau terlalu mahal (biaya tinggi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: premi tahunan endowmen wajib di atas setoran tabungan pasti (<em>sinking fund</em>) <em>U</em> / <em>&auml;&sdot;</em><sub><em>n</em>|<em>i</em></sub>.</li>
    <li>Cek 2: premi tahunan berjangka wajib di atas <em>v q</em><sub>0</sub> <em>U</em> dan di bawah <em>v q</em><sub><em>n</em>&minus;1</sub> <em>U</em>.</li>
    <li>Cek 3: rasio total premi kotor <em>m</em> &times; <em>P</em><sub>g</sub> terhadap uang pertanggungan pada endowmen.</li>
    <li>Identifikasi tanda bahaya bila janji imbal hasil jauh melampaui bunga pasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premi kotor tahunan endowmen yang baik memenuhi <em>P</em><sub>endowmen bersih</sub> &lt; <em>P</em><sub>g</sub> &lt; 1,25 &times; <em>P</em><sub>endowmen bersih</sub> (selisih di atas 25% menandakan porsi biaya akuisisi dan operasional sangat berat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis angka taksiran bawah dan atas di kertas, lalu letakkan angka brosur di antaranya untuk melihat posisi relatifnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>U</em> = Rp100 jt, <em>n</em> = 5, <em>i</em> = 6%: setoran pasti = Rp16.735.509/th, premi bersih endowmen = Rp17.250.828/th, dan batas biaya 25% (<em>P</em>/0,75) = Rp23.001.104/th. Penawaran Rp21.563.535/th masih berada di dalam rentang biaya 20%, sedangkan penawaran Rp26.000.000/th jauh melampaui batas kewajaran biaya. Latihan: sebutkan arti bila sebuah produk menjanjikan manfaat pasti Rp100 jt di tahun ke-5 dengan premi hanya Rp12 jt/th (jawaban: tidak masuk akal pada bunga 6% karena bahkan di bawah setoran pasti Rp16,74 jt/th).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas biaya 25% merupakan patokan edukatif umum untuk uji kewajaran, bukan batas regulasi resmi (OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas bawah <em>sinking fund</em> Bab 8C dengan analisis biaya Bab 14B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kewajaran premi hanya dengan membandingkan dua brosur tanpa menyandingkannya terhadap tolok ukur matematis bebas biaya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan implikasi biaya pembayaran fraksional dan beban operasional terhadap penghematan jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membayar premi tahunan menghemat biaya bunga cicilan sekitar 3%–8% dibanding bulanan.</li>
    <li>Biaya tetap polis berdampak lebih berat pada premi berukuran kecil.</li>
    <li>Mengevaluasi persentase biaya lebih penting pada produk endowmen daripada berjangka pendek.</li>
    <li>Mengutamakan transparansi tertulis sebelum menandatangani polis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin kecil ukuran uang pertanggungan, semakin besar proporsi biaya tetap polis terhadap total premi kotor yang dibayarkan nasabah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila mampu secara arus kas, pilih pembayaran tahunan dengan menyisihkan dana bulanan ke rekening terpisah agar bebas biaya faktor bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah polis memungut biaya administrasi tetap Rp300.000/th: pada polis berjangka kecil berpremi bersih Rp1.328.683, biaya tetap itu mencapai 18,4% dari premi kotor; pada polis besar berpremi bersih Rp13.286.830, biaya tetap itu hanya 2,2%. Latihan: hitung penghematan nominal per tahun bila memilih bayar tahunan dibanding bulanan dengan faktor 1,06 pada premi Rp20 jt/th (jawaban: Rp1.200.000/th).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada prinsip efisiensi biaya dalam literasi asuransi (CEPAR, 2013; OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tips praktis langsung bagi kasus keluarga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan tiga polis sangat kecil terpisah sehingga menanggung biaya tetap polis tiga kali lipat.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan rumus taksiran cepat premi bulanan dan rentang kewajaran biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan rumus <em>P</em><sup>(12)</sup> &approx; (<em>P</em> / 12) &times; 1,0275 untuk <em>i</em> = 6%.</li>
    <li>Simpan ambang bawah <em>sinking fund</em> dan rasio biaya terhadap premi kotor.</li>
    <li>Tandai bahwa seluruh angka taksiran bukan tarif resmi perusahaan.</li>
    <li>Cantumkan rumus konversi <em>P</em><sub>g</sub> = <em>P</em> / (1 &minus; <em>e</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus cepat beban persentase: jika biaya adalah <em>e</em> bagian dari premi kotor, maka premi kotor = <em>P</em> / (1 &minus; <em>e</em>), bukan <em>P</em> &times; (1 + <em>e</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat satu kartu ringkas 3 rumus taksiran cepat untuk dibawa saat mengevaluasi penawaran produk asuransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh untuk <em>P</em> = Rp10.000.000 dan biaya 20% dari premi kotor: rumus benar memberi 10.000.000 / 0,80 = Rp12.500.000 (cek: 20% &times; 12,5 jt = 2,5 jt, sisa bersih tepat 10 jt). Rumus salah 10 jt &times; 1,20 = Rp12.000.000 meleset Rp500.000. Latihan: hitung premi kotor jika <em>P</em> = Rp8.000.000 dan biaya 20% dari premi kotor (jawaban: Rp10.000.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsisten dengan definisi <em>loading</em> SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai kembali saat menghitung anggaran kotor Bab 16 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis <em>P</em> &times; (1 + <em>e</em>) padahal basis persentase biaya pada kontrak dihitung dari premi kotor.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih konversi dua arah antara premi tahunan, bulanan, dan kotor secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi premi bersih tahunan berjangka Rp1.328.683 ke taksiran bulanan (<em>i</em> = 6%).</li>
    <li>Konversi premi bersih Rp17.250.828 ke premi kotor dengan biaya 15%.</li>
    <li>Hitung besar penghematan tahunan dibanding bayar bulanan faktor 1,05.</li>
    <li>Bandingkan terhadap premi kotor tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap perhitungan konversi ganda (biaya lalu bulanan), lakukan penambahan biaya <em>loading</em> terlebih dulu atau pastikan kedua faktor dikalikan secara konsisten sesuai klausul polis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis urutan operasi (bersih &rarr; kotor &rarr; bulanan) dengan panah agar tidak ada faktor yang terlewat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: polis berjangka <em>P</em> = Rp1.328.683/th, biaya 15% dari premi kotor, faktor bulanan 1,0275. Premi kotor tahunan = 1.328.683 / 0,85 = Rp1.563.156/th. Taksiran bulanan = 1.563.156 &times; 1,0275 / 12 = Rp133.845/bulan. Latihan: hitung premi bulanan endowmen 5 tahun (<em>P</em> = Rp17.250.828, biaya 15%, faktor 1,0275) (jawaban: Rp1.737.767/bulan).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ilustratif berbasis formula aproksimasi SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan materi penaksiran beban sebelum studi dana pendidikan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan biaya 15% dua kali atau membalik urutan tanpa mencantumkan basis setiap faktor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Asuransi untuk dana pendidikan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep endowmen 5 tahun dan masa bayar terbatas ke perencanaan dana pendidikan anak, lengkap dengan perbandingan melawan tabungan pasti ditambah asuransi berjangka.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan premi bersih untuk target dana pendidikan <em>U</em> = Rp150.000.000 dalam 5 tahun (<em>i</em> = 6%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target pencairan pasti Rp150.000.000 saat anak masuk jenjang sekolah 5 tahun lagi.</li>
    <li>Perhitungan NSP dan premi tahunan endowmen penuh 5 tahun.</li>
    <li>Pembandingan dengan tabungan pasti (<em>sinking fund</em>) 5 tahun.</li>
    <li>Peran klausul bebas premi (<em>waiver of premium</em>) bila orang tua wafat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dana pendidikan berbasis endowmen <em>U</em> = Rp150.000.000 menggunakan faktor yang sama dengan Bab 8 sehingga NSP = 1,5 &times; Rp75.294.284 = Rp112.941.425 dan premi tahunan = 1,5 &times; Rp17.250.828 = Rp25.876.242/th.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung alternatif pembanding: setoran tabungan pasti awal tahun <em>R</em> = Rp150.000.000 / 5,975319 = Rp25.103.263/th ditambah premi berjangka Rp150 jt sebesar 1,5 &times; Rp1.328.683 = Rp1.993.025/th.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Total premi bersih endowmen pendidikan = Rp25.876.242/th (selisih hanya Rp772.979/th dibanding tabungan pasti Rp25.103.263/th). Bila orang tua memilih strategi terpisah (tabungan + berjangka), total setoran = Rp27.096.288/th tetapi ahli waris menerima keduanya (Rp150 jt + saldo tabungan) jika orang tua wafat. Latihan: hitung premi bersih bila target dana Rp200.000.000 (jawaban: Rp34.501.656/th).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus menggunakan tabel ilustrasi 5 tahun (CEPAR, 2013) tanpa memperhitungkan inflasi biaya sekolah; penyesuaian inflasi mengikuti prinsip daya beli Buku 04.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi endowmen (Bab 8) dengan analisis perbandingan tabungan (Bab 6D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan hasil proteksi gabungan (tabungan + berjangka) dengan endowmen tanpa mencatat bahwa jumlah klaim saat wafat berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi angka premi pendidikan Rp25.876.242/th terhadap batas bawah tabungan pasti dan batas atas nominal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek <em>P</em><sub>pendidikan</sub> &gt; setoran tabungan pasti Rp25.103.263/th.</li>
    <li>Cek total nominal premi 5 &times; Rp25.876.242 = Rp129.381.210 &lt; Rp150.000.000.</li>
    <li>Cek selisih nominal (Rp20.618.790) berasal dari bunga majemuk 6%.</li>
    <li>Cek perkalian balik 25.876.242 &times; 4,364677 = Rp112.941.425.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap target pendidikan <em>U</em> selama 5 tahun pada <em>i</em> = 6%, total premi bersih selalu sekitar 86,25% dari <em>U</em> (karena 5 &times; 0,172508 = 0,862541).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji rasio 0,8625 terhadap nominal target untuk memeriksa kewajaran hasil secara instan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji cepat: 0,862541 &times; Rp150.000.000 = Rp129.381.150 (cocok dengan 5 &times; Rp25.876.242 = Rp129.381.210). Jika kelak sebuah brosur menuntut total premi kotor Rp170.000.000 untuk target pasti Rp150.000.000 dalam 5 tahun, berarti beban biayanya melampaui seluruh hasil bunga. Latihan: cek rasio total premi kotor terhadap target jika biaya 20% dari premi kotor (jawaban: 0,862541 / 0,80 = 107,82% dari target!).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tabel kohort dan bunga acuan buku ini (CEPAR, 2013; SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan uji cepat sebelum menandatangani kontrak pendidikan komersial (OJK, 2022).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menghitung total premi kotor yang disetor selama 5 tahun sebelum membandingkannya dengan uang pencairan akhir.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan syarat agar asuransi dana pendidikan benar-benar menguntungkan bagi orang tua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hanya efisien bila total beban biaya kotor rendah (di bawah 10%–12% pada horison pendek).</li>
    <li>Pada horison 5 tahun dengan biaya tinggi, kombinasi instrumen berisiko rendah + asuransi berjangka jauh lebih transparan.</li>
    <li>Pastikan pencairan tahapan selaras tepat dengan jadwal daftar ulang sekolah.</li>
    <li>Waspadai penalti berhenti dini bila penghasilan orang tua terganggu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada horison pendek (5 tahun), kekuatan bunga majemuk masih terbatas sehingga biaya akuisisi tinggi mudah menekan nilai akhir di bawah total setoran pokok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai pencairan bersih terhadap total premi kotor sebelum memilih antara endowmen pendidikan dan rekening tabungan terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada simulasi Bab 16B, biaya 20% pada endowmen 5 tahun membuat total bayar kotor Rp161.726.513 untuk menerima Rp150.000.000 (rugi nominal Rp11.726.513). Sebaliknya, pada premi bersih tanpa beban berat, target Rp150 jt tercapai hanya dengan total setor Rp129.381.210. Latihan: sebutkan mengapa horison 15 tahun biasanya lebih tahan terhadap biaya akuisisi awal daripada 5 tahun (jawaban: bunga majemuk bekerja jauh lebih lama).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis berbasis matematika keuangan murni tanpa mempromosikan merek produk tertentu (OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bekal studi kasus keluarga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli asuransi pendidikan untuk tujuan jangka pendek 3–5 tahun tanpa memeriksa tabel nilai serah tahun ke-1 hingga ke-4.</p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan tabel perbandingan opsi dana pendidikan Rp150 jt (endowmen bersih vs kotor 20% vs tabungan pasti + berjangka).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat angsuran tahunan dan total nominal setor 5 tahun.</li>
    <li>Catat manfaat saat orang tua hidup hingga tahun ke-5.</li>
    <li>Catat manfaat saat orang tua wafat di tahun ke-2.</li>
    <li>Beri catatan asumsi bunga <em>i</em> = 6% pada seluruh baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan tiga skema untuk target Rp150 jt: (1) Endowmen bersih: Rp25,88 jt/th; (2) Endowmen kotor 20%: Rp32,35 jt/th; (3) Tabungan pasti + berjangka bersih: Rp27,10 jt/th.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sandingkan keempat metrik (premi/th, total setor, cair hidup, cair wafat) agar pengambil keputusan melihat perbedaan hak secara utuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Total setor 5 tahun ketiga skema: Rp129,38 jt vs Rp161,73 jt vs Rp135,48 jt. Bila orang tua wafat di akhir tahun ke-2, ahli waris menerima Rp150 jt pada skema endowmen, sedangkan pada skema terpisah ahli waris menerima Rp150 jt ditambah saldo tabungan 2 tahun (~Rp54,83 jt). Latihan: hitung besar premi kotor bulanan taksiran untuk opsi (2) dengan faktor 1,0275 (jawaban: Rp2.769.461/bulan).</p>

  <h4>Batas Cakupan</h4>
  <p>Berbasis standar penyajian adil OJK (2022) dan rumus SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Akan dirujuk ulang pada Bab 18 (Kajian kasus perencanaan proteksi keluarga).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan perbedaan nilai manfaat saat wafat ketika membandingkan biaya endowmen dengan skema terpisah.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menghitung premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung premi bersih tahunan dana pendidikan dengan masa bayar terbatas 3 tahun untuk target Rp150 jt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil faktor <sub>3</sub><em>P</em><sub>40:5</sub> = 0,26848828 dari Bab 13B.</li>
    <li>Kalikan dengan <em>U</em> = Rp150.000.000.</li>
    <li>Hitung total nominal 3 kali bayar dan bandingkan dengan 5 kali bayar.</li>
    <li>Cek kesesuaian cadangan akhir tahun ke-5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polis pendidikan 5 tahun yang dibayar lunas dalam 3 tahun (<em>U</em> = Rp150 jt), premi tahunannya tepat 1,5 kali premi 3-pay pada Bab 13B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skala linier terhadap faktor per Rp1 agar terhindar dari perhitungan ulang tabel kohort.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Premi tahunan 3-pay = 1,5 &times; Rp26.848.828 = Rp40.273.242/th. Total nominal 3 tahun = Rp120.819.726 (hemat Rp8.561.484 dibanding total 5-pay Rp129.381.210). Latihan: berapa dana cadangan polis tepat saat memasuki awal tahun ke-4 (setelah lunas 3 tahun)? (jawaban: 1,5 &times; Rp89.088.274 = Rp133.632.411).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengikuti struktur <em>limited-pay endowment</em> CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terhubung ke pelacakan cadangan <em>paid-up</em> pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan premi tahunan 5-pay dengan 5/3 tanpa memperhitungkan bunga tambahan selama tahun ke-4 dan ke-5.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa dalam asuransi pendidikan, pihak yang diukur peluang hidupnya adalah orang tua sebagai pembayar premi, bukan anak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko utama yang diasuransikan adalah hilangnya kemampuan bayar orang tua.</li>
    <li>Manfaat pencairan tetap ditujukan untuk kebutuhan anak.</li>
    <li>Pentingnya memisahkan peran tertanggung, pemegang polis, dan penerima manfaat.</li>
    <li>Kesesuaian usia orang tua pada tabel kohort.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kontrak dana pendidikan yang tepat guna, tertanggung adalah pencari nafkah (orang tua), sedangkan anak dicatat sebagai penerima manfaat (<em>beneficiary</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga nama pada polis: Pemegang Polis, Tertanggung, dan Penerima Manfaat sebelum menyetujui ilustrasi tarif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila polis justru mengasuransikan jiwa anak, lalu orang tua wafat pada tahun ke-2, polis tidak cair dan premi justru berhenti terbayar sehingga rencana pendidikan gagal. Sebaliknya, bila orang tua menjadi tertanggung, dana Rp150 jt cair tepat saat dibutuhkan. Latihan: sebutkan siapa yang wajib menjalani seleksi risiko (<em>underwriting</em>) pada polis pendidikan yang benar (jawaban: orang tua / pencari nafkah).</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip dasar manajemen risiko keluarga (CEPAR, 2013; OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah sasaran subjek risiko sebelum masuk ke kasus gabungan Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan anak sebagai tertanggung utama karena preminya tampak lebih murah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan premi dan cadangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan perhitungan premi masa bayar terbatas dengan tabel rekursi cadangan penuh (termasuk periode bebas premi / paid-up di tahun ke-4 dan ke-5).</p>

  <details>
  <summary><h3>A. Membaca soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan soal terpadu polis endowmen 5 tahun bayar terbatas 3 tahun (<em>U</em> = Rp100 jt, <em>i</em> = 6%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi masa manfaat <em>n</em> = 5 tahun dan masa bayar <em>m</em> = 3 tahun.</li>
    <li>Premi masuk <sub>3</sub><em>P</em> hanya terjadi pada awal tahun ke-1, ke-2, dan ke-3 (<em>t</em> = 0, 1, 2).</li>
    <li>Pada tahun ke-4 dan ke-5 (<em>t</em> = 3, 4), premi <em>P</em><sub><em>t</em></sub> = 0 (status polis <em>paid-up</em>).</li>
    <li>Target verifikasi akhir: cadangan tahun ke-5 harus tepat Rp100.000.000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan rekursi umum untuk masa bayar terbatas memakai <em>P</em><sub><em>t</em></sub> = <sub><em>m</em></sub><em>P</em> saat <em>t</em> &lt; <em>m</em> dan <em>P</em><sub><em>t</em></sub> = 0 saat <em>t</em> &ge; <em>m</em> (SOA, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat kolom premi <em>P</em><sub><em>t</em></sub> secara eksplisit di dalam tabel rekursi sehingga nol pada baris ke-4 dan ke-5 terlihat jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Parameter soal: <sub>3</sub><em>P</em> = Rp26.848.828 (Bab 13B), <em>U</em> = Rp100 jt, <em>i</em> = 6%. Jadwal premi pada <em>t</em> = 0..4 adalah [26.848.828; 26.848.828; 26.848.828; 0; 0]. Latihan: sebutkan mengapa <sub>3</sub><em>V</em> untuk 3-pay harus jauh lebih besar daripada <sub>3</sub><em>V</em> untuk 5-pay (jawaban: sudah tidak ada lagi premi masuk di tahun ke-4 dan ke-5).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar permodelan cadangan <em>limited-pay</em> SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan materi Bab 5 (cadangan) dan Bab 13B (premi 3-pay).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memasukkan nilai <sub>3</sub><em>P</em> pada iterasi rekursi tahun ke-4 dan ke-5.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan seluruh lima langkah rekursi cadangan endowmen 3-pay hingga akhir tahun ke-5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung <sub>1</sub><em>V</em>, <sub>2</sub><em>V</em>, dan <sub>3</sub><em>V</em> selama masa bayar aktif.</li>
    <li>Hitung <sub>4</sub><em>V</em> dengan <em>P</em><sub>3</sub> = 0.</li>
    <li>Hitung <sub>5</sub><em>V</em> dengan <em>P</em><sub>4</sub> = 0.</li>
    <li>Amati lonjakan cadangan pada <em>t</em> = 3 dibanding polis 5-pay.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tahun tanpa premi (<em>P</em><sub><em>t</em></sub> = 0), rumus rekursi menyusut menjadi <sub><em>t</em>+1</sub><em>V</em> = [<sub><em>t</em></sub><em>V</em>(1 + <em>i</em>) &minus; <em>q</em><sub><em>t</em></sub> <em>U</em>] / <em>p</em><sub><em>t</em></sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga ketelitian desimal penuh sepanjang lima iterasi lalu bulatkan hanya pada tampilan akhir tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil cadangan 3-pay (<em>t</em> = 1..5): <sub>1</sub><em>V</em> = Rp27.737.129; <sub>2</sub><em>V</em> = Rp57.344.073; <sub>3</sub><em>V</em> = Rp89.088.274; <sub>4</sub><em>V</em> = Rp94.339.623 (= tepat <em>U v</em>!); dan <sub>5</sub><em>V</em> = Rp100.000.000 (= tepat <em>U</em>!). Latihan: cek bahwa <sub>4</sub><em>V</em> &times; 1,06 tepat sama dengan Rp100.000.000 (jawaban: ya, karena baik klaim kematian maupun manfaat hidup di akhir tahun ke-5 sama-sama Rp100.000.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka diverifikasi eksak dengan metode rekursi Fackler (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti indah bagaimana rumus prospektif dan rekursif selalu bertemu pada titik yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Terkejut melihat <sub>4</sub><em>V</em> = <em>U v</em> dan menganggapnya kebetulan; pada polis endowmen bebas premi, satu tahun sebelum jatuh tempo nilai sekarangnya pasti tepat <em>U v</em>.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan uji prospektif independen pada <em>t</em> = 4 dan <em>t</em> = 3 untuk memastikan ketepatan seluruh tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji <em>t</em> = 4: karena <em>P</em><sub>4</sub> = 0 dan klaim akhir tahun pasti Rp100 jt, maka <sub>4</sub><em>V</em> = <em>U v</em> = Rp94.339.623.</li>
    <li>Uji <em>t</em> = 3: karena <em>P</em><sub>3</sub> = 0 dan tidak ada lagi premi, maka <sub>3</sub><em>V</em> sedikit di atas <em>U v</em><sup>2</sup> = Rp88.999.644.</li>
    <li>Verifikasi bahwa <sub>3</sub><em>V</em> = 100 jt &times; <em>A</em><sub>43:2</sub> (mengandung kemungkinan klaim lebih awal di akhir tahun ke-4).</li>
    <li>Uji batas akhir <sub>5</sub><em>V</em> = Rp100.000.000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk <em>t</em> = 3 pada polis endowmen 3-pay (<em>P</em> = 0), <sub>3</sub><em>V</em> = (<em>q</em><sub>3</sub> <em>U</em> + <em>p</em><sub>3</sub> <em>U v</em>) <em>v</em>, yang bernilai sedikit di atas <em>U v</em><sup>2</sup> = Rp88.999.644 karena kemungkinan klaim dibayar di akhir tahun ke-4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai (<em>q</em><sub>3</sub> <em>U</em> + <em>p</em><sub>3</sub> <em>U v</em>) <em>v</em> secara langsung dan bandingkan dengan angka rekursi Rp89.088.274.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek <em>t</em> = 3: <em>q</em><sub>3</sub> = 16/964, <em>p</em><sub>3</sub> = 948/964. Nilai <em>q</em><sub>3</sub> &times; 100 jt + <em>p</em><sub>3</sub> &times; 94.339.623 = 1.659.751 + 92.773.820 = Rp94.433.571. Didiskonto 1,06 menghasilkan tepat Rp89.088.274! Selisih Rp88.630 di atas <em>U v</em><sup>2</sup> berasal dari 16 klaim yang cair lebih cepat. Latihan: cek mengapa pada <em>t</em> = 4 tidak ada selisih terhadap <em>U v</em> (jawaban: semua manfaat, mati atau hidup, sama-sama cair di akhir tahun ke-5).</p>

  <h4>Batas Cakupan</h4>
  <p>Demonstrasi konsistensi prospektif-rekursif sesuai SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan penyetaraan <sub>3</sub><em>V</em> = <em>U v</em><sup>2</sup> secara terburu-buru.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap polis endowmen bebas premi memiliki cadangan yang identik dengan obligasi tanpa kupon pada semua tahun sebelum jatuh tempo.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum perilaku cadangan polis <em>limited-pay</em> dibanding polis bayar penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cadangan 3-pay bertumbuh jauh lebih cepat pada tahun 1–3.</li>
    <li>Pada <em>t</em> = 3, cadangan 3-pay (Rp89,09 jt) melampaui 5-pay (Rp55,83 jt) sebesar Rp33,26 jt.</li>
    <li>Setelah <em>t</em> = 3, pertumbuhan cadangan melambat menjadi mendekati bunga 6%/th.</li>
    <li>Hak nilai serah polis 3-pay otomatis jauh lebih besar bila dihentikan di tengah jalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premi masa bayar terbatas menumpuk cadangan lebih besar di awal sehingga porsi bunga yang menopang sisa kontrak lebih tinggi dan risiko bersih perusahaan (NAR) menyusut lebih cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva cadangan 3-pay dan 5-pay pada satu grafik atau tabel berdampingan untuk melihat konvergensi keduanya menuju Rp100 jt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel <em>t</em> = 1..5: 5-pay [17,46; 36,02; 55,83; 77,09; 100,00] jt vs 3-pay [27,74; 57,34; 89,09; 94,34; 100,00] jt. Selisih terbesar terjadi tepat saat masa bayar berakhir di <em>t</em> = 3 (+Rp33,26 jt). Latihan: sebutkan mengapa nasabah 3-pay berhak atas nilai serah lebih tinggi jika berhenti di akhir tahun ke-3 (jawaban: seluruh biaya premi sisa sudah dibayar di muka).</p>

  <h4>Batas Cakupan</h4>
  <p>Relevan untuk pemahaman opsi polis bebas premi (<em>reduced paid-up</em>) CEPAR (2013) dan OJK (2022).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung melandasi konsep nilai serah pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan tabel nilai serah polis bayar penuh ke polis <em>limited-pay</em> tanpa menyesuaikan besar cadangannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kembali indeks <em>q</em><sub><em>t</em></sub> dan <em>p</em><sub><em>t</em></sub> pada fase bebas premi (<em>t</em> = 3 dan <em>t</em> = 4).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase bebas premi tidak berarti peserta berhenti menghadapi risiko kematian.</li>
    <li>Penggunaan <em>q</em><sub>3</sub> = 16/964 dan <em>p</em><sub>3</sub> = 948/964 pada tahun ke-4.</li>
    <li>Penggunaan <em>q</em><sub>4</sub> = 18/948 dan <em>p</em><sub>4</sub> = 930/948 pada tahun ke-5.</li>
    <li>Konfirmasi <em>p</em> + <em>q</em> = 1 di kedua baris tersebut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status bebas premi (<em>paid-up</em>) hanya menghentikan arus kas premi masuk; perusahaan tetap membayar klaim kematian <em>d</em><sub><em>t</em></sub> &times; <em>U</em> sepanjang sisa kontrak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kolom klaim kematian di tabel kelompok pada tahun ke-4 dan ke-5 untuk memastikan arus kas keluar tetap berjalan normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tahun ke-4 polis 3-pay: dari 964 peserta aktif awal tahun, 16 peserta wafat menerima total Rp1,6 miliar dan 948 peserta hidup meneruskan polis dengan cadangan Rp94.339.623/polis. Latihan: cek keseimbangan total dana kelompok tahun ke-4 (jawaban: 964 &times; 89.088.274 &times; 1,06 &minus; 1,6 M = 89.433.962.559 &approx; 948 &times; 94.339.623).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar audit kohort utuh SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk analisis kasus menyeluruh di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengosongkan kolom kematian pada tahun ke-4 dan ke-5 karena mengira polis sudah lunas berarti kontrak sudah selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus perencanaan proteksi keluarga</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan seluruh keterampilan Buku 13 untuk merancang rekomendasi proteksi dan dana pendidikan bagi satu keluarga dengan anggaran premi terbatas.</p>

  <details>
  <summary><h3>A. Membaca kebutuhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan tujuan keuangan, horison waktu, dan batas anggaran tahunan satu studi kasus keluarga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil: orang tua usia 40 tahun (mengacu kohort buku ini) dengan 1 anak usia 12 tahun.</li>
    <li>Kebutuhan 1: proteksi jiwa pengganti penghasilan sebesar Rp500.000.000 selama 5 tahun.</li>
    <li>Kebutuhan 2: dana pendidikan masuk kuliah 5 tahun lagi sebesar Rp150.000.000.</li>
    <li>Batas anggaran premi bersih total: maksimal Rp35.000.000/tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rencana proteksi keluarga yang baik memisahkan kebutuhan berbasis risiko (pengganti penghasilan) dari kebutuhan berbasis target tanggal (dana pendidikan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks 2 kebutuhan dengan kolom: Nominal Target, Horison, Produk Cocok, dan Estimasi Premi Tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kebutuhan keluarga: Rp500 jt (berjangka 5 th) + Rp150 jt (endowmen 5 th). Plafon anggaran: Rp35 jt/th. Latihan: identifikasi mana kebutuhan yang tidak boleh dikorbankan bila anggaran harus dipangkas (jawaban: proteksi jiwa Rp500 jt, sebab tidak dapat ditutup oleh tabungan bertahap bila musibah terjadi dini).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus menggunakan parameter pedagogis <em>i</em> = 6% (CEPAR, 2013); konsultasi keuangan riil harus menyesuaikan profil pajak dan kondisi aktual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman terpadu dari Bab 6, Bab 8, Bab 10, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan seluruh anggaran Rp35 jt ke satu polis endowmen sehingga proteksi jiwa jauh di bawah kebutuhan Rp500 jt.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung biaya premi bersih untuk dua alternatif desain paket proteksi dan pendidikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket A (Kombinasi berjangka + endowmen): berjangka Rp500 jt + endowmen Rp150 jt.</li>
    <li>Paket B (Berjangka + tabungan pasti terpisah): berjangka Rp650 jt + <em>sinking fund</em> Rp150 jt.</li>
    <li>Periksa kesesuaian kedua paket terhadap plafon Rp35.000.000/tahun.</li>
    <li>Hitung sisa anggaran bebas per tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan tarif bersih buku ini (<em>i</em> = 6%): berjangka = Rp1.328.683 per Rp100 jt; endowmen = Rp17.250.828 per Rp100 jt; tabungan pasti = Rp16.735.509 per Rp100 jt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya tiap komponen secara terpisah, jumlahkan, lalu bandingkan dengan plafon Rp35 jt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket A: berjangka Rp500 jt (Rp6.643.415) + endowmen Rp150 jt (Rp25.876.242) = Rp32.519.657/th (sisa Rp2.480.343/th). Paket B: berjangka Rp650 jt (Rp8.636.440) + tabungan pasti Rp150 jt (Rp25.103.263) = Rp33.739.703/th (sisa Rp1.260.297/th). Latihan: hitung premi bersih Paket A jika proteksi berjangka dinaikkan menjadi Rp600 jt (jawaban: Rp33.848.340/th, masih di bawah plafon Rp35 jt).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka diverifikasi konsisten terhadap tabel Bab 10 (SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori perbandingan Bab 6D dan Bab 16A ke keputusan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan premi berjangka Rp500 jt dengan premi kotor tanpa menyamakan basis biaya.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan trade-off likuiditas, fleksibilitas, dan biaya antara Paket A dan Paket B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket A lebih murah Rp1.220.046/th secara premi bersih dan mengunci disiplin tabungan.</li>
    <li>Paket B lebih likuid pada dana pendidikan (bebas penalti nilai serah jika butuh darurat) dan manfaat wafat berpotensi lebih tinggi.</li>
    <li>Dampak beban biaya kotor komersial: bila biaya endowmen 20%, Paket A melonjak di atas Rp35 jt.</li>
    <li>Rekomendasi berbasis asumsi biaya yang jelas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilihan optimal bergantung pada dua faktor nyata: besar biaya akuisisi produk endowmen yang ditawarkan dan kebutuhan likuiditas dana selama 5 tahun ke depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel pro-kontra 2 kolom (Paket A vs Paket B) dengan tolok ukur biaya bersih, biaya kotor 20%, likuiditas, dan manfaat kematian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya kotor kedua polis asuransi sama-sama 15%: Paket A kotor = Rp32.519.657 / 0,85 = Rp38.258.420/th (melebihi plafon Rp35 jt!). Pada Paket B kotor (tabungan bank tanpa biaya akuisisi 15%), total = Rp8.636.440 / 0,85 + Rp25.103.263 = Rp10.160.518 + Rp25.103.263 = Rp35.263.781/th (hampir pas dengan plafon!). Latihan: sebutkan strategi penyesuaian kecil agar Paket B kotor pas di bawah Rp35 jt (jawaban: kurangi porsi berjangka menjadi Rp600 jt sehingga total Rp34,48 jt/th).</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan dampak nyata biaya akuisisi sesuai prinsip transparansi OJK (2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti konkret mengapa simulasi biaya kotor selalu wajib ditambahkan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih paket hanya dari perbandingan premi bersih tanpa mengecek apakah premi kotor masih muat di anggaran.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan rekomendasi satu halaman yang jelas, terukur, dan bebas jargon membingungkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: Tujuan & plafon anggaran keluarga.</li>
    <li>Bagian 2: Tabel perbandingan Paket A vs Paket B (bersih & kotor).</li>
    <li>Bagian 3: Risiko bila berhenti di tengah jalan (rujuk Bab 19).</li>
    <li>Bagian 4: Daftar periksa dokumen polis sebelum penandatanganan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan perencanaan yang layak memuat satu rekomendasi utama, alasan numerik singkat, asumsi tingkat bunga/usia, serta peringatan eksplisit atas penalti pengakhiran dini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kalimat pendek dan tabel maksimal 4 kolom agar pengambil keputusan mudah memverifikasi seluruh angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan contoh: 'Dengan plafon Rp35 jt/th, skema terpisah (berjangka Rp600 jt + tabungan pendidikan Rp150 jt) memberi likuiditas lebih tinggi dan total biaya kotor Rp34,48 jt/th. Pastikan tertanggung utama adalah pencari nafkah dan simpan dana darurat terpisah sebelum memulai kontrak.' Latihan: sebutkan satu asumsi kunci yang wajib dicantumkan di kaki laporan (jawaban: tingkat bunga evaluasi 6% dan beban biaya kotor ilustratif 15%).</p>

  <h4>Batas Cakupan</h4>
  <p>Berpedoman pada prinsip komunikasi keuangan jelas dan bertanggung jawab (OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih penyajian hasil analisis sebelum membahas penutupan polis dini di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan deretan tabel angka mentah tanpa kesimpulan tegas dan tanpa catatan risiko likuiditas.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh asumsi, hasil perhitungan paket, dan langkah tinjau ulang tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat target nominal, usia masuk, dan tingkat bunga evaluasi.</li>
    <li>Catat premi tahunan bersih dan kotor untuk kedua paket.</li>
    <li>Jadwalkan tinjau ulang setiap 1 tahun (terutama saat ada perubahan tanggungan/penghasilan).</li>
    <li>Simpan catatan nilai serah aktual tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rencana proteksi bukan dokumen statis; perubahan pendapatan, utang baru, atau biaya pendidikan mewajibkan perhitungan ulang kebutuhan <em>U</em> setiap tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arsipkan lembar kerja bersama ringkasan polis (RIPLAY) dan jadwal jatuh tempo premi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catatan evaluasi tahunan memuat 3 baris cek: sisa masa sekolah anak, perubahan saldo tabungan pendidikan, dan kecukupan uang pertanggungan berjangka terhadap sisa kewajiban keluarga. Latihan: sebutkan dampak bila keluarga mengambil KPR baru Rp300 jt pada tahun ke-2 (jawaban: kebutuhan proteksi berjangka meningkat untuk menutup risiko utang baru tersebut).</p>

  <h4>Batas Cakupan</h4>
  <p>Sesuai praktik perencanaan keuangan berkesinambungan (OJK, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan mengantar menuju topik penutup buku di Bab 19 (Nilai serah).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencatat asumsi biaya 15% sehingga sulit membandingkan proyeksi awal dengan kinerja riil tahun depan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Nilai serah dan pengembalian premi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menjelaskan mekanisme nilai serah (surrender value) saat polis dihentikan sebelum jatuh tempo, perbandingan terhadap total premi yang sudah disetor, serta rekonsiliasi selisihnya.</p>

  <details>
  <summary><h3>A. Nilai serah polis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan nilai serah (<em>surrender value</em> / SV) sebagai hak dana yang diterima pemegang polis apabila mengakhiri kontrak bernilai tunai lebih awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis perhitungan nilai serah adalah cadangan premi (<sub><em>t</em></sub><em>V</em>) dikurangi biaya penghentian/penebusan (<em>surrender charge</em>).</li>
    <li>Alasan adanya biaya penebusan: perusahaan memulihkan biaya akuisisi awal yang belum lunas.</li>
    <li>Mengapa polis berjangka murni umumnya tidak memiliki nilai serah.</li>
    <li>Hak nilai penebusan di Indonesia merujuk prinsip keterbukaan OJK (2022).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai serah akhir tahun ke-<em>t</em> dirumuskan SV<sub><em>t</em></sub> = <sub><em>t</em></sub><em>V</em> &times; (1 &minus; <em>c</em><sub><em>t</em></sub>), dengan <em>c</em><sub><em>t</em></sub> adalah persentase biaya penghentian yang biasanya menurun hingga 0% saat jatuh tempo (CEPAR, 2013; OJK, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <sub><em>t</em></sub><em>V</em> terlebih dulu (Bab 5B), tentukan persentase <em>c</em><sub><em>t</em></sub> dari ketentuan polis, lalu kalikan dengan (1 &minus; <em>c</em><sub><em>t</em></sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada polis endowmen 5 tahun (<em>U</em> = Rp100 jt, <em>i</em> = 6%), misalkan biaya penghentian <em>c</em><sub><em>t</em></sub> menurun bertahap: 20% (<em>t</em>=1), 15% (<em>t</em>=2), 10% (<em>t</em>=3), 5% (<em>t</em>=4), dan 0% (<em>t</em>=5). Pada akhir tahun ke-1: SV<sub>1</sub> = Rp17.460.482 &times; 0,80 = Rp13.968.386. Latihan: hitung SV<sub>5</sub> saat jatuh tempo (jawaban: Rp100.000.000 &times; 1,00 = Rp100.000.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu pada prinsip umum penebusan polis bernilai tunai (OJK, 2022; CEPAR, 2013); jadwal biaya aktual berbeda pada setiap produk komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung tabel cadangan Bab 5B dengan keputusan keluar dari polis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai serah sama dengan seluruh premi yang pernah dibayarkan (<em>total premiums paid</em>) tanpa memperhitungkan biaya risiko dan penalti penebusan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh polis berjalan lima tahun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel lengkap perbandingan cadangan, biaya penebusan, nilai serah, dan total premi terbayar dari tahun ke-1 sampai ke-5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom <sub><em>t</em></sub><em>V</em>: cadangan premi bersih akhir tahun ke-<em>t</em>.</li>
    <li>Kolom <em>c</em><sub><em>t</em></sub>: persentase biaya penebusan (20%, 15%, 10%, 5%, 0%).</li>
    <li>Kolom SV<sub><em>t</em></sub>: nilai serah rupiah yang benar-benar diterima nasabah.</li>
    <li>Kolom selisih bersih: SV<sub><em>t</em></sub> &minus; (<em>t</em> &times; <em>P</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik impas nominal (<em>nominal breakeven</em>) terjadi pada tahun pertama ketika SV<sub><em>t</em></sub> melampaui total premi yang sudah disetor (<em>t</em> &times; <em>P</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun 5 baris sejajar untuk <em>t</em> = 1 sampai 5 agar lintasan kerugian awal menuju keuntungan akhir terlihat gamblang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>P</em> = Rp17.250.828/th: (1) <em>t</em>=1: setor Rp17.250.828, SV Rp13.968.386 (selisih &minus;Rp3.282.442); (2) <em>t</em>=2: setor Rp34.501.656, SV Rp30.615.687 (&minus;Rp3.885.969); (3) <em>t</em>=3: setor Rp51.752.483, SV Rp50.249.875 (&minus;Rp1.502.608); (4) <em>t</em>=4: setor Rp69.003.311, SV Rp73.234.355 (+Rp4.231.044); (5) <em>t</em>=5: setor Rp86.254.139, SV Rp100.000.000 (+Rp13.745.861). Latihan: pada tahun ke berapa nasabah pertama kali balik modal secara nominal? (jawaban: akhir tahun ke-4).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengilustrasikan fenomena kerugian nilai tunai tahun awal yang juga dijelaskan pada dokumen literasi OJK (2022).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi data inti bagi evaluasi keuntungan berhenti dini pada subbab 19C dan 19D.</p>

  <h4>Kesalahan umum</h4>
  <p>Terkejut mendapati selisih negatif lebih besar di tahun ke-2 (&minus;Rp3,89 jt) dibanding tahun ke-1 (&minus;Rp3,28 jt) karena belum menghitung penalti 15% atas cadangan yang jauh lebih besar.</p>

  </details>

  <details>
  <summary><h3>C. Memeriksa nilai serah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi batas matematis bahwa 0 &le; SV<sub><em>t</em></sub> &le; <sub><em>t</em></sub><em>V</em> &le; <em>U</em> pada setiap akhir tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji batas atas: nilai serah tidak boleh melampaui cadangan bersih <sub><em>t</em></sub><em>V</em>.</li>
    <li>Uji batas terminal: SV<sub><em>n</em></sub> = <sub><em>n</em></sub><em>V</em> = <em>U</em> saat jatuh tempo (<em>c</em><sub><em>n</em></sub> = 0).</li>
    <li>Uji tren monoton: SV<sub><em>t</em></sub> naik dari tahun ke tahun pada polis endowmen.</li>
    <li>Cek selisih rupiah antara <sub><em>t</em></sub><em>V</em> dan SV<sub><em>t</em></sub> sebagai biaya penebusan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya penebusan nominal pada tahun ke-<em>t</em> adalah <sub><em>t</em></sub><em>V</em> &minus; SV<sub><em>t</em></sub> = <em>c</em><sub><em>t</em></sub> &times; <sub><em>t</em></sub><em>V</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kolom biaya penebusan nominal dan pastikan nilainya mengecil menuju tepat nol di akhir kontrak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya penebusan nominal (<em>t</em> = 1..5): Rp3.492.096 (20%); Rp5.402.768 (15%); Rp5.583.320 (10%); Rp3.854.440 (5%); dan Rp0 (0%). Semua nilai SV berada di antara 0 dan <sub><em>t</em></sub><em>V</em>. Latihan: bila seseorang melaporkan SV<sub>3</sub> = Rp58.000.000 pada tabel ini, apa kesalahannya? (jawaban: melampaui cadangan bersih Rp55.833.195).</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi selaras dengan definisi aktuaria nilai penebusan CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir antara nilai tunai ilustrasi kotor dan nilai serah bersih.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung penalti 15% dari premi tahunan bukan dari cadangan <sub><em>t</em></sub><em>V</em>.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan manfaat berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan opsi menebus polis menjadi uang tunai (SV) dengan opsi alternatif seperti polis bebas premi (<em>reduced paid-up</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menebus polis (<em>surrender</em>) memutus perlindungan jiwa seketika dan mengenakan penalti tunai.</li>
    <li>Jika masih membutuhkan proteksi namun tak mampu bayar premi, opsi <em>reduced paid-up</em> mengonversi SV menjadi polis lunas ber-<em>U</em> lebih kecil.</li>
    <li>Kapan berhenti lebih bijak: saat biaya produk terlalu mahal dibanding alternatif dan kerugian penebusan dapat dipulihkan oleh sisa masa investasi.</li>
    <li>Menghindari penutupan polis sebelum memahami hilangnya masa tunggu/seleksi risiko baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada opsi <em>reduced paid-up</em> di akhir tahun ke-<em>t</em>, uang pertanggungan baru ditentukan dengan membagi nilai serah terhadap NSP sisa masa polis: <em>U</em><sub>baru</sub> = SV<sub><em>t</em></sub> / <em>A</em><sub><em>x</em>+<em>t</em>:<em>n</em>&minus;<em>t</em></sub>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua angka sebelum menutup polis: uang tunai yang didapat sekarang (SV) vs perlindungan yang masih bisa dipertahankan (<em>U</em><sub>baru</sub>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan nasabah berhenti di akhir tahun ke-4 (SV<sub>4</sub> = Rp73.234.355) dan sisa masa polis 1 tahun. Faktor NSP 1 tahun = <em>v</em> = 0,943396. Uang pertanggungan bebas premi yang dijamin di akhir tahun ke-5 = Rp73.234.355 / 0,943396 = Rp77.628.416. Latihan: sebutkan mengapa angka tersebut lebih besar dari SV<sub>4</sub> (jawaban: dana tetap bertumbuh bunga 6% selama tahun ke-5).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep opsi non-penghangusan (<em>non-forfeiture options</em>) merujuk literatur SOA (2012) dan CEPAR (2013).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi penutup praktis bagi pengambil keputusan ketika kondisi arus kas memburuk.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membatalkan polis lama dan membeli polis baru di usia lebih tua tanpa membandingkan kenaikan premi dan penalti berhenti.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat selisih premi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekonsiliasi selisih antara total premi yang telah dibayar dan nilai serah menjadi tiga pos yang jelas: bunga investasi, biaya risiko kematian, dan biaya penebusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pos 1: akumulasi bunga yang telah diperoleh cadangan.</li>
    <li>Pos 2: porsi premi yang dipakai membayar klaim peserta yang meninggal (<em>cost of insurance</em>).</li>
    <li>Pos 3: biaya penebusan <em>c</em><sub><em>t</em></sub> &times; <sub><em>t</em></sub><em>V</em>.</li>
    <li>Uji identitas rekonsiliasi hingga nol rupiah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara matematis pada akhir tahun ke-<em>t</em>: SV<sub><em>t</em></sub> = (<em>t</em> &times; <em>P</em>) + Bunga Bersih &minus; Biaya Risiko &minus; Biaya Penebusan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rekonsiliasi satu baris pada <em>t</em> = 1 agar pembaca melihat ke mana setiap rupiah premi tahun pertama mengalir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekonsiliasi <em>t</em> = 1 (<em>P</em> = Rp17.250.828): premi awal bertambah bunga 6% (+Rp1.035.050) menjadi Rp18.285.878. Setelah dikurangi porsi risiko kematian dan penyesuaian bertahan hidup (&minus;Rp825.396 = 18.285.878 &minus; 17.460.482, mencerminkan porsi risiko klaim dan penyesuaian peserta bertahan), terbentuk cadangan <sub>1</sub><em>V</em> = Rp17.460.482. Dikurangi biaya penebusan 20% (&minus;Rp3.492.096) menghasilkan tepat SV<sub>1</sub> = Rp13.968.386! Latihan: hitung selisih neto antara bunga (+Rp1.035.050) dan biaya risiko (Rp825.396) (jawaban: +Rp209.654).</p>

  <h4>Batas Cakupan</h4>
  <p>Rekonsiliasi transparan mengikuti logika cadangan SOA (2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan seluruh alur hitung dari Bab 1 sampai Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh selisih Rp3,28 jt antara premi awal dan nilai serah tahun ke-1 adalah biaya penalti semata padahal sebagian digunakan menutup klaim risiko.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa peluang hidup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengecek konsistensi kohort peserta yang keluar (menebus) vs peserta yang wafat agar tidak terjadi pencampuran asumsi pada buku penutup ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model premi bersih baku tidak memasukkan tingkat penebusan (<em>lapse rate</em>) ke dalam tabel mortalitas.</li>
    <li>Jika peserta sehat keluar massal (<em>anti-selection</em>), risiko rata-rata peserta tersisa memburuk.</li>
    <li>Konfirmasi seluruh 19 bab menggunakan satu tabel kohort konsisten <em>l</em> = [1.000, 990, 978, 964, 948, 930].</li>
    <li>Rangkuman keterhubungan penuh Buku 13 dengan kelompok Matematika Keuangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemodelan lanjutan aktuaria, tingkat penghentian polis (<em>lapse rate</em>) dimodelkan terpisah dari mortalitas karena keputusan berhenti dipengaruhi kondisi ekonomi dan suku bunga pasar (CEPAR, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menutup lembar kerja, periksa satu kali lagi bahwa tidak ada perubahan angka <em>l</em><sub>0</sub>..<em>l</em><sub>5</sub> atau <em>i</em> = 6% yang terlewat di antara bab acuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada akhir tahun ke-5 tabel buku ini, tepat 70 peserta telah menerima klaim kematian dan 930 peserta masih hidup menerima manfaat jatuh tempo (total 1.000 peserta tertutup sempurna). Latihan: sebutkan mengapa pada produk asuransi nyata perusahaan mengenakan biaya penebusan di tahun-tahun awal (jawaban: untuk memulihkan biaya akuisisi dan menekan risiko penebusan massal peserta sehat).</p>

  <h4>Batas Cakupan</h4>
  <p>Menandai batas tegas antara model pedagogis buku ini dan pemodelan opsi penebusan stokastik tingkat pascasarjana (CEPAR, 2013; SOA, 2012).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 13 dan membuka jalan menuju Buku 14 (Instrumen Pendapatan Tetap dan Pasar Modal).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan tingkat kematian dan tingkat berhenti polis menjadi satu angka peluang tunggal tanpa membedakan manfaat yang dibayarkan pada masing-masing kejadian.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>ARC Centre of Excellence in Population Ageing Research (CEPAR, 2013). (2013). <em>Life Annuities: Products, Guarantees, Basic Actuarial Models</em> (Lecture Notes). <a href="https://cepar.edu.au/sites/default/files/Life_Annuities_Products_Guarantees_Basic_Actuarial_Models_Revised.pdf">https://cepar.edu.au/sites/default/files/Life_Annuities_Products_Guarantees_Basic_Actuarial_Models_Revised.pdf</a>.</li>
  <li>Society of Actuaries (SOA). (2012). <em>Supplementary Notes for Actuarial Mathematics for Life Contingent Risks</em> (Exam MLC Study Notes). <a href="https://www.soa.org/globalassets/assets/files/edu/edu-2012-spring-mlc-studynotes.pdf">https://www.soa.org/globalassets/assets/files/edu/edu-2012-spring-mlc-studynotes.pdf</a>.</li>
  <li>Millersville University (2020) (R. Buchanan). (2020). <em>MATH 372 Financial Mathematics I: Valuation of Annuities (Part I)</em>. <a href="https://sites.millersville.edu/rbuchanan/math372/Annuities+I-handout.pdf">https://sites.millersville.edu/rbuchanan/math372/Annuities+I-handout.pdf</a>.</li>
  <li>Otoritas Jasa Keuangan (OJK). (2022). <em>Surat Edaran Otoritas Jasa Keuangan Nomor 5/SEOJK.05/2022 tentang Produk Asuransi yang Dikaitkan dengan Investasi (PAYDI)</em>. <a href="https://www.ojk.go.id/id/regulasi/Documents/Pages/Produk-Asuransi-yang-Dikaitkan-Dengan-Investasi/SEOJK%205%20-%2005%20-%202022.pdf">https://www.ojk.go.id/id/regulasi/Documents/Pages/Produk-Asuransi-yang-Dikaitkan-Dengan-Investasi/SEOJK%205%20-%2005%20-%202022.pdf</a>.</li>
</ul>
