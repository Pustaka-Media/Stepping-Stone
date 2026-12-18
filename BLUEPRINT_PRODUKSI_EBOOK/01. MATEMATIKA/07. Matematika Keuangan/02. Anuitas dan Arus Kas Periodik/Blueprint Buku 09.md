<h1>Arus Kas Umum dan Persamaan Nilai</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 07. Matematika Keuangan | <strong>Rumpun:</strong> 02. Anuitas dan Arus Kas Periodik | <strong>Berkas:</strong> Blueprint Buku 09.md</p>

<p><strong>Batas Cakupan:</strong> arus kas tidak seragam dan penyeimbangan persamaan nilai pada tanggal fokus yang setara (bunga majemuk, bunga tunggal komersial, serta kekuatan bunga berubah); arus kas level menjadi milik Buku 06 sampai Buku 08, perhitungan yield berbagai alternatif menjadi milik Buku 16, analisis NPV serta IRR proyek investasi menjadi milik Buku 19, dan imunisasi serta pencocokan arus kas menjadi milik Buku 24 [S1][S2].</p>

<details>
<summary><h2>Bab 1: Hakikat Arus Kas Umum</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan struktur arus kas tidak seragam beserta aturan tanggal, tanda, dan validasi data sebelum persamaan nilai disusun, terpisah dari anuitas level Buku 06 sampai Buku 08 [S1].</p>
  <details>
  <summary><h3>A. Waktu dan besar arus kas tidak seragam</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan transaksi bernominal berubah dengan jeda waktu tidak tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan transaksi acak ke pasangan $(t_k, CF_k)$ serta membedakannya dari anuitas biasa [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri transaksi tak seragam pada kontrak dagang dan kas proyek</li>
    <li>Notasi pasangan terurut $(t_k, CF_k)$</li>
    <li>Perbedaan jeda tetap versus tanggal jatuh tempo acak</li>
    <li>Pencatatan tiga termin berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus kas umum adalah himpunan berhingga pasangan $(t_k, CF_k)$ dengan $t_k \ge 0$ dalam satuan periode bunga dan $CF_k \in \mathbb{R}$ bertanda [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan $t_1 < t_2 < \dots < t_m$, samakan satuan waktu terhadap $i$, lalu hitung $PV_k = CF_k(1+i)^{-t_k}$ sebelum dijumlahkan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=8\%$, penerimaan $(1, 12\,\text{jt})$, $(3, 18{,}5\,\text{jt})$, $(4, 9\,\text{jt})$ bernilai kini Rp32.412.276,25. Latihan: ubah $t_2$ menjadi $2$ dan hitung selisihnya [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas arus diskret berhingga deterministik; arus stokastik atau kontinu tak terbatas berada di luar Buku 09 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari Bab 1B (diagram waktu) dan Bab 5 (nilai kini campuran) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan tiga termin tak sama ke rumus anuitas level $a_{\overline{3}|i}$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Diagram garis waktu dan konvensi tanda</h3></summary>
  <p><strong>Catatan:</strong> Membakukan sketsa garis waktu horizontal beserta tanda arus masuk dan keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar garis waktu lengkap dengan satu sudut pandang pihak secara konsisten [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu waktu $t=0$ sampai $t=T$ berlabel satuan</li>
    <li>Panah atas ($+$) masuk dan panah bawah ($-$) keluar</li>
    <li>Simetri tanda debitur versus kreditur</li>
    <li>Penandaan laju bunga $i$ per selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram garis waktu menyajikan urutan posisi $t_k$ dari kiri ke kanan beserta besaran bertanda $CF_k$ dan laju bunga aktif $i$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu pihak acuan; semua uang masuk bertanda $+$, uang keluar bertanda $-$. Untuk pihak lawan, balik seluruh tanda secara serempak [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sudut pandang debitur ($i=5\%$/semester): $+5\,\text{jt}$ ($t=0$), $-2\,\text{jt}$ ($t=1$), $+8\,\text{jt}$ ($t=2$); nilai bersih di $t=0$ ialah Rp10.351.473,92. Latihan: gambar ulang untuk kreditur [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Tanda kas murni menyatakan arah fisik uang, bukan debit/kredit akuntansi neraca [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menopang pemisahan ruas pada Bab 2B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur sudut pandang bank dan nasabah dalam satu diagram yang sama [S4].</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan tegas dari anuitas level Buku 06 sampai Buku 08</h3></summary>
  <p><strong>Catatan:</strong> Memilah bagian jadwal yang seragam dan bagian pencar secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan memakai rumus anuitas level dan kapan menghitung arus tunggal [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat anuitas level: nominal, jarak waktu, dan laju bunga tetap</li>
    <li>Strategi hibrida blok level ditambah arus pencar</li>
    <li>Efisiensi hitung saat hanya satu arus menyimpang</li>
    <li>Rujukan ke Buku 06 (biasa), 07 (dimuka), 08 (tertunda)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu aliran disebut umum apabila minimal satu dari tiga syarat anuitas level tidak terpenuhi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesamaan $CF_k$, kesamaan $\Delta t$, dan konstansi $i$; bila salah satu gagal, pisahkan suku penyimpang dari blok level [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembayaran Rp3.000.000 di $t=1..4$ ditambah biaya Rp1.200.000 di $t=5$ ($i=6\%$) memberi nilai kini total Rp11.292.026,65. Latihan: ubah arus $t=3$ menjadi Rp3.500.000 [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Buku 09 tidak menurunkan ulang rumus $a_{\overline{n}|i}$ atau $s_{\overline{n}|i}$ milik Buku 06 sampai Buku 08 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan dalam Rumpun 02 agar bebas tumpang tindih [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya penutup Rp1.200.000 di $t=5$ ke dalam periode $t=4$ [S1].</p>
  </details>
  <details>
  <summary><h3>D. Indeks tanggal transaksi dan pecahan periode</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi selisih tanggal kalender ke bilangan riil $t$ menurut basis hitung hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan koordinat $t=d/B$ secara konsisten untuk basis 365, 360, atau kabisat [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan basis aktual/365, aktual/360, dan 30/360</li>
    <li>Penetapan titik acuan $t=0$</li>
    <li>Penanganan tahun kabisat 366 hari</li>
    <li>Menghindari pembulatan dini pada $t$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pecahan dinyatakan sebagai $t = d/B$ dengan $d$ selisih hari dan $B \in \{360, 365, 366\}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan satu basis hari untuk seluruh jadwal, lalu substitusikan $t=d/B$ langsung ke $(1+i)^t$ atau $(1+i)^{-t}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tempo 90 hari pada $i=10\%$/tahun menghasilkan faktor $(1{,}10)^{-90/365} = 0.976773$ (basis 365) dibanding $(1{,}10)^{-0{,}25} = 0.976454$ (basis 360). Latihan: hitung selisihnya atas nominal Rp100.000.000 [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi hari obligasi pemerintah lintas negara (actual/actual ICMA) dibahas pada Buku 14 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar ketelitian waktu bagi Bab 4 dan Bab 13 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur basis 360 untuk satu transaksi dan 365 untuk transaksi lain dalam satu persamaan [S4].</p>
  </details>
  <details>
  <summary><h3>E. Validasi kelengkapan data arus kas</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkapan tanggal, mata uang, dan konvensi suku bunga sebelum memodelkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan transaksi bertanggal sama dan menyamakan satuan sebelum berhitung [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji baris lengkap $(t_k, CF_k)$ tanpa nilai kosong</li>
    <li>Keseragaman mata uang tunggal</li>
    <li>Identifikasi laju nominal vs efektif</li>
    <li>Penggabungan arus ganda pada tanggal sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan aditivitas tanggal sama menyatakan $CF^*(t) = \sum_{k: t_k = t} CF_k$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan entri bertanggal kembar, konversi $i^{(m)}$ ke efektif per periode $t$, dan pastikan setiap nominal bertanda jelas [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t=6$ bulan tercatat masuk Rp4.000.000 dan tagihan Rp750.000; nilai bersih tunggal ialah $+Rp3.250.000$. Jika $i^{(12)}=12\%$, pakai $j=1\%$/bulan. Latihan: gabungkan tiga transaksi di $t=12$ bulan [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit forensik akuntansi maupun rekonsiliasi rekening koran bank [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga mutu masukan untuk tabel audit Bab 12 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan laju nominal tahunan $12\%$ langsung pada eksponen $t$ bersatuan bulan [S2].</p>
  </details>
  <details>
  <summary><h3>F. Peta empat tipe masalah pada Buku 09</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi cepat variabel yang dicari dalam persamaan nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggolongkan soal cerita ke tipe cari $X$, cari $t$, cari $i$, atau uji keseimbangan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe 1: mencari pembayaran pengganti $X$</li>
    <li>Tipe 2: mencari waktu $t$ atau $t^*$</li>
    <li>Tipe 3: mencari suku bunga efektif tersirat $i$</li>
    <li>Tipe 4: memverifikasi kesetaraan dua jadwal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap persamaan nilai memuat $(CF_k, t_k, i, t_f)$ dengan tepat satu besaran sebagai variabel utama [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat keempat kelompok besaran, lingkari variabel tak diketahui, lalu ikuti prosedur pada Bab 7 sampai Bab 11 [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp10 jt ($t=1$) dan Rp15 jt ($t=3$) dilunasi Rp26 jt ($t=2$) dengan $i$ dicari merupakan Tipe 3; jika $i=8\%$ diketahui dan nominal $X$ di $t=2$ dicari, itu Tipe 1. Latihan: klasifikasikan tiga soal pendanaan [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis yield multi-alternatif dan IRR proyek penuh dibahas di Buku 16 dan Buku 19 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kompas navigasi Bab 2 sampai Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan pemangkatan tanpa menentukan lebih dulu variabel bebasnya [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Persamaan Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan inti buku: menyamakan nilai dua himpunan arus kas pada satu titik waktu acuan [S1].</p>
  <details>
  <summary><h3>A. Aksioma kesetaraan nilai uang terhadap waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengapa nominal di tanggal berbeda tidak boleh dijumlahkan langsung saat $i > 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat kesetaraan dua arus kas di bawah fungsi akumulasi $a(t)$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep nilai waktu uang deterministik</li>
    <li>Larangan penjumlahan nominal lintas tanggal</li>
    <li>Syarat kesetaraan $A/a(t_1) = B/a(t_2)$</li>
    <li>Sifat positif monoton naik $a(t)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nominal $A$ di $t_1$ setara dengan $B$ di $t_2$ bila $A/a(t_1) = B/a(t_2)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada bunga majemuk $i$, cek kesamaan $A(1+i)^{-t_1} = B(1+i)^{-t_2}$ atau $B = A(1+i)^{t_2 - t_1}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=10\%$, Rp10.000.000 di $t=0$ setara dengan Rp12.100.000,00 di $t=2$. Latihan: tentukan nilai setaranya di $t=5$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas preferensi waktu psikologis di luar suku bunga pasar [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan rumus umum Bab 2C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan Rp10 jt hari ini dan Rp10 jt dua tahun lagi sebagai Rp20 jt hari ini saat $i > 0$ [S4].</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan arus masuk dan arus keluar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun dua ruas persamaan nilai dari kewajiban dan pelunasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan arus masuk di ruas kiri dan arus keluar di ruas kanan tanpa duplikasi [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $\sum PV(\text{masuk}) = \sum PV(\text{keluar})$</li>
    <li>Kesetaraan dengan $\sum PV(CF_k) = 0$</li>
    <li>Uji tiap transaksi muncul tepat satu kali</li>
    <li>Pola peminjaman versus pelunasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan indeks arus masuk $I$ dan keluar $O$, persamaan pada $t_f$ berbentuk $\sum_{k\in I} |CF_k|m(t_k,t_f) = \sum_{j\in O} |CF_j|m(t_j,t_f)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua kolom (Terima dan Bayar) bernilai positif, kalikan tiap entri dengan faktor ke $t_f$, lalu samakan jumlah kedua kolom [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman $L$ di $t=0$ dilunasi Rp5 jt ($t=1$) dan Rp7 jt ($t=2$) pada $i=6\%$, memberi $L = Rp10.946.956,21$. Latihan: tambahkan biaya admin Rp250.000 di $t=0$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi kelayakan proyek NPV/IRR dipisahkan ke Buku 19 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan konvensi tanda Bab 1B ke aljabar Bab 9 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan arus keluar bertanda negatif di ruas kanan sehingga diperoleh $L < 0$ [S4].</p>
  </details>
  <details>
  <summary><h3>C. Struktur umum persamaan nilai bunga majemuk</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan satu persamaan baku untuk tanggal fokus $t_f$ sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun $\sum CF_k(1+i)^{t_f - t_k} = 0$ untuk posisi $t_f$ di awal, tengah, atau akhir [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus umum majemuk</li>
    <li>Eksponen positif saat $t_f > t_k$</li>
    <li>Eksponen negatif saat $t_f < t_k$</li>
    <li>Eksponen nol tepat di $t_f = t_k$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk laju efektif $i > -1$, persamaan nilai majemuk di $t_f$ adalah $\sum_{k=1}^m CF_k (1+i)^{t_f - t_k} = 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tanda $\Delta t_k = t_f - t_k$ untuk setiap arus; maju jika positif, mundur jika negatif, tetap jika nol [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=8\%$, utang Rp4 jt ($t=1$) dan Rp6 jt ($t=4$) dilunasi $X$ di $t=2$: $X = 4(1{,}08)^1 + 6(1{,}08)^{-2} = Rp9.464.032,92$. Latihan: pindahkan $t_f$ ke $t=4$ dan cek ulang [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva hasil stokastik antar-tenor tidak dibahas di sini melainkan di Buku 14–16 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai berulang di seluruh Bab 3 sampai Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis eksponen $t_k - t_f$ sehingga arus lampau justru mengecil [S1].</p>
  </details>
  <details>
  <summary><h3>D. Persamaan nilai di bawah bunga tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan faktor linear $(1+r\Delta t)$ yang bersifat tidak multiplikatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan nilai bunga tunggal dengan tanggal fokus eksplisit [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor akumulasi $1 + r(t_f - t_k)$</li>
    <li>Faktor diskonto $[1 + r(t_k - t_f)]^{-1}$</li>
    <li>Ketidaksetaraan $(1+rt_1)(1+rt_2) \ne 1+r(t_1+t_2)$</li>
    <li>Kewajiban menyebut tanggal fokus di kontrak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah bunga tunggal $r$, faktor perpindahan bernilai $1+r(t_f-t_k)$ bila $t_f \ge t_k$ dan $1/[1+r(t_k-t_f)]$ bila $t_f < t_k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci tanggal fokus di awal, terapkan faktor akumulasi atau diskonto sesuai arah masing-masing arus, lalu selesaikan [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp10 jt di $t=1$ dilunasi $X$ di $t=0{,}5$ pada $r=12\%$ tunggal memberi $X = 10/1{,}06 = Rp9.433.962,26$. Latihan: uji bila ada dua utang berbeda di $t=0{,}25$ dan $t=1$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan Pedagang dan Aturan AS secara rinci berada di Bab 13 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kontras invariansi di Bab 3C [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $(1-r\Delta t)$ tanpa menyatakan asumsi diskonto tunggal (*simple discount*) [S2].</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi keseimbangan kedua sisi persamaan</h3></summary>
  <p><strong>Catatan:</strong> Disiplin substitusi balik untuk memastikan solusi akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung residu keseimbangan $\varepsilon(t_f)$ pada dua tanggal fokus berbeda [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi balik ke ruas kiri dan kanan</li>
    <li>Uji silang di tanggal fokus kedua $t_f'$</li>
    <li>Ambang toleransi pembulatan di bawah Rp1</li>
    <li>Pencatatan ringkas bukti cek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu didefinisikan $\varepsilon(t_f) = \sum_{k\in I} |CF_k|m(t_k,t_f) - \sum_{j\in O} |CF_j|m(t_j,t_f)$, idealnya bernilai $0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai kedua ruas secara terpisah setelah menemukan solusi; untuk bunga majemuk, ulangi di $t_f' \ne t_f$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji $X=9464032.92$ dari Bab 2C di $t_f'=0$: kiri Rp8.113.882,82, kanan Rp8.113.882,82 (selisih pembulatan nol). Latihan: uji di $t_f''=4$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Kepekaan terhadap perubahan parameter $i$ atau $t$ dibahas pada Bab 17 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi protokol standar seluruh bab hitungan [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti sesudah kalkulator memberi angka tanpa menguji substitusi balik [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pemilihan Tanggal Fokus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peran tanggal fokus, sifat invariansinya pada bunga majemuk, serta strategi memilih tanggal paling ringkas [S1].</p>
  <details>
  <summary><h3>A. Definisi dan peran tanggal fokus</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan satu titik acuan perbandingan bagi seluruh transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan posisi tanggal fokus (*focal date*) pada diagram garis waktu [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Padanan istilah: tanggal fokus, perbandingan, dan valuasi</li>
    <li>Hubungan dengan arah pemindahan arus</li>
    <li>Fungsi referensi bersama saat negosiasi utang</li>
    <li>Kebebasan posisi $t_f$ pada majemuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanggal fokus $t_f$ adalah satu titik tetap tempat seluruh arus kas dipindahkan untuk dibandingkan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai garis vertikal `TF` di titik yang diinginkan sebelum menuliskan eksponen satu pun [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk utang Rp15 jt ($t=6$ bln) dan pembayaran Rp7 jt ($t=3$ bln) plus $X$ ($t=9$ bln), memilih $t_f=9$ membuat $X$ berkoefisien $1$. Latihan: gambarkan posisi `TF` pada $t=0, 3, 6, 9$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tanggal pengakuan akuntansi akrual [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2C menuju pembuktian Bab 3B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser `TF` diam-diam di tengah perhitungan [S4].</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian invariansi tanggal fokus pada bunga majemuk</h3></summary>
  <p><strong>Catatan:</strong> Bukti aljabar mengapa solusi majemuk tidak berubah bila $t_f$ digeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan invariansi lewat faktor tak nol $(1+i)^{t_f' - t_f}$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat $(1+i)^{t_f'-t_f} > 0$</li>
    <li>Pemfaktoran bersama di depan tanda sigma</li>
    <li>Implikasi praktis kebebasan memilih $t_f$</li>
    <li>Kapan invariansi gugur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berlaku $\sum_k CF_k(1+i)^{t_f'-t_k} = (1+i)^{t_f'-t_f}\sum_k CF_k(1+i)^{t_f-t_k}$ sehingga akar persamaan tidak berubah [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menggeser persamaan dari $t_f$ ke $t_f'$, cukup kalikan seluruh suku dengan $(1+i)^{t_f'-t_f}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=7\%$, $X$ di $t=2$ melunasi Rp5 jt ($t=0$) dan Rp8 jt ($t=5$). Baik di $t_f=2$ maupun $t_f'=5$, diperoleh $X = Rp12.254.883,02$. Latihan: buktikan di $t_f''=0$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Perluasan untuk $a(t)$ kontinu umum ada pada Bab 14E [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan efisiensi hitung Bab 3D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua hasil berbeda di bunga majemuk akibat sifat teori, bukan salah eksponen [S3].</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan tanggal fokus pada bunga tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan selisih nyata saat $t_f$ bunga tunggal dipindahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan hasil antara $t_f=1$ dan $t_f=2$ pada bunga tunggal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh dua utang digabung ke satu pembayaran</li>
    <li>Kegagalan pemfaktoran linear</li>
    <li>Potensi sengketa akibat selisih nominal</li>
    <li>Pentingnya klausul $t_f$ tertulis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $[1+r(t_f'-t_k)] \ne [1+r(t_f'-t_f)][1+r(t_f-t_k)]$, solusi bunga tunggal bergantung pada pilihan $t_f$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $X$ di dua tanggal fokus berbeda dan ukur selisih absolutnya [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp6 jt ($t=1$) dan Rp9 jt ($t=2$) diganti $X$ di $t=1$ ($r=10\%$ tunggal). Di $t_f=1$: Rp14.181.818,18. Di $t_f=2$: Rp14.181.818,18. Latihan: hitung untuk $t_f=0$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan Merchant's Rule vs U.S. Rule dibahas lengkap di Bab 13 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap Bab 3B [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selisih kedua tanggal fokus di bunga tunggal adalah salah tekan kalkulator [S2].</p>
  </details>
  <details>
  <summary><h3>D. Strategi memilih tanggal fokus paling hemat hitung</h3></summary>
  <p><strong>Catatan:</strong> Aturan memilih $t_f$ untuk memangkas langkah aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $t_f^*$ yang menghilangkan pecahan negatif atau langsung mengisolasi $X$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari $X$ tunggal: pilih $t_f = t_X$</li>
    <li>Cari $t$: pilih $t_f = 0$ atau akhir</li>
    <li>Cari $i$: pilih $t_f = t_{\max}$ agar menjadi polinomial</li>
    <li>Pengurangan risiko salah pangkat negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanggal fokus optimal $t_f^*$ menyederhanakan koefisien variabel utama menjadi $1$ atau seluruh eksponen menjadi non-negatif [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tipe masalah dari Bab 1F lalu langsung tempatkan `TF` sesuai aturan di atas [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman Rp10 jt ($t=0$) dilunasi Rp5 jt ($t=1$) dan Rp7 jt ($t=2$): $t_f=2$ langsung memberi polinomial $10u^2 - 5u - 7 = 0$ ($u=1+i$). Latihan: tuliskan bentuknya di $t_f=3$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik numerik akar polinomial dibahas pada Bab 10 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung di Bab 8, Bab 9, dan Bab 10 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memaksakan $t_f=0$ meski membuat aljabar penuh pecahan berpangkat negatif [S4].</p>
  </details>
  <details>
  <summary><h3>E. Alih bentuk persamaan antar-tanggal fokus</h3></summary>
  <p><strong>Catatan:</strong> Uji kesetaraan cepat dua persamaan yang ditulis pada titik fokus berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa rasio suku demi suku untuk memastikan ekuivalensi aljabar [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengalian menyeluruh $(1+i)^{\Delta t}$</li>
    <li>Uji rasio antarsuku</li>
    <li>Deteksi kesalahan satu suku yang tertinggal</li>
    <li>Transformasi nilai kini ke nilai akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua persamaan majemuk ekuivalen bila $F_2(X) = (1+i)^{t_2 - t_1} F_1(X)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi setiap suku di persamaan kedua dengan suku pasangan di persamaan pertama; semua rasio wajib identik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan $10 - 4v - 7v^2 = 0$ ($t_f=0$) dan $10(1+i)^2 - 4(1+i) - 7 = 0$ ($t_f=2$) memiliki rasio tepat $(1+i)^2$ di setiap suku. Latihan: cek bila suku terakhir berubah menjadi $-7(1+i)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk satu laju bunga tetap $i$ [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3B sebelum masuk ke pemindahan arus Bab 4 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya satu ruas persamaan dengan $(1+i)^{\Delta t}$ [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pemindahan Nilai Arus pada Banyak Titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pergeseran maju, mundur, campuran, serta lintas pergantian suku bunga [S2].</p>
  <details>
  <summary><h3>A. Akumulasi ke masa depan dengan faktor $(1+i)^t$</h3></summary>
  <p><strong>Catatan:</strong> Mekanika pertumbuhan eksponensial ke tanggal fokus di sisi kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai akumulasi untuk eksponen bulat maupun pecahan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti $(1+i)^t$ untuk $t>0$</li>
    <li>Pemajemukan tahunan, semesteran, bulanan</li>
    <li>Sifat perkalian selang berturutan</li>
    <li>Urutan eksponen menurun kronologis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai akumulasi arus $CF_k$ dari $t_k$ ke $t_f > t_k$ ialah $AV_k = CF_k(1+i)^{t_f - t_k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lama pengendapan $\Delta t_k = t_f - t_k > 0$ dalam satuan $i$, lalu kalikan $CF_k$ dengan $(1+i)^{\Delta t_k}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setoran Rp5 jt ($t=1$) dan Rp8 jt ($t=3$) ke $t_f=6$ pada $i=9\%$ menghasilkan Rp18.053.351,77. Latihan: hitung ulang jika $t_1=2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kekuatan bunga kontinu dibahas khusus di Bab 14 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar Bab 6 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai posisi $t_k$ sebagai eksponen, bukan lama pengendapan $t_f - t_k$ [S4].</p>
  </details>
  <details>
  <summary><h3>B. Diskonto ke masa kini dengan faktor $v^t$</h3></summary>
  <p><strong>Catatan:</strong> Menarik mundur nilai nominal masa depan memakai faktor diskonto $v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai $v=(1+i)^{-1}$ untuk banyak arus tanpa pembulatan dini [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $v=(1+i)^{-1}=1-d$</li>
    <li>Perpindahan mundur $CF_k v^{t_k - t_f}$</li>
    <li>Penurunan nilai seiring jauhnya tanggal</li>
    <li>Uji kewajaran nilai terdiskonto lebih kecil dari nominal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $v=(1+i)^{-1}$, perpindahan dari $t_k$ ke $t_f < t_k$ menghasilkan $CF_k v^{t_k - t_f}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan selisih mundur $\Delta t_k = t_k - t_f > 0$, lalu kalikan $CF_k$ dengan $v^{\Delta t_k}$ memakai presisi penuh [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kewajiban Rp12 jt ($t=3$) dan Rp20 jt ($t=5$) ditarik ke $t_f=1$ pada $i=7\%$ bernilai Rp25.739.168,98. Latihan: tarik ke $t=0$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Laju diskonto nominal T-bill dibahas terpisah di modul pasar uang [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 5 dan Bab 12 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $v=1/1{,}07$ menjadi $0{,}93$ sebelum dipangkatkan [S4].</p>
  </details>
  <details>
  <summary><h3>C. Pemindahan campuran melewati tanggal fokus</h3></summary>
  <p><strong>Catatan:</strong> Menangani tanggal fokus di tengah garis waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan arus di kiri, tepat di, dan di kanan $t_f$ tanpa keliru arah [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi tiga zona: kiri, tepat, kanan</li>
    <li>Satu rumus universal $(1+i)^{t_f - t_k}$</li>
    <li>Uji arah membesar vs mengecil</li>
    <li>Tabel kerja tiga kolom</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai di $t_f$ adalah $CF_k(1+i)^{\Delta t_k}$ dengan $\Delta t_k = t_f - t_k$ positif (kiri), nol (tepat), atau negatif (kanan) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tiap arus dengan huruf `A` (akumulasi), `T` (tetap), atau `D` (diskonto) sebelum berhitung [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $t_f=3$ ($i=6\%$): Rp4 jt ($t=1$, A), Rp5 jt ($t=3$, T), Rp7 jt ($t=5$, D) memberi total Rp15.724.375,08. Latihan: uji di $t_f=4$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk rezim satu suku bunga tetap [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan inti Bab 8 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakumulasi semua arus termasuk yang jatuh tempo sesudah `TF` [S4].</p>
  </details>
  <details>
  <summary><h3>D. Pemindahan dengan suku bunga berubah antar-subperiode</h3></summary>
  <p><strong>Catatan:</strong> Perkalian berantai faktor pertumbuhan saat laju efektif berganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memotong perjalanan arus di batas pergantian suku bunga [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi selang $i_1, i_2, \dots, i_r$</li>
    <li>Faktor gabungan $\prod (1+i_j)^{\tau_j}$</li>
    <li>Kebalikan faktor saat bergerak mundur</li>
    <li>Uji tidak ada celah antarbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $i_1$ berlaku di $[0, t_1)$ dan $i_2$ di $[t_1, t_2]$, faktor akumulasi $0 \to t_2$ adalah $(1+i_1)^{t_1}(1+i_2)^{t_2 - t_1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah durasi tiap arus menurut selang suku bunga aktif, hitung faktor tiap segmen, lalu kalikan semuanya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Modal Rp10 jt ($t=0$) ke $t=3$ dengan $i=6\%$ di $[0,2)$ dan $9\%$ di $[2,3]$ tumbuh menjadi Rp12.247.240,00. Latihan: tarik mundur Rp15 jt dari $t=3$ ke $t=1$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kekuatan bunga kontinu diuraikan di Bab 14 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 4A–4C ke bunga berubah terjadwal [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata aritmetika $(6\%+9\%)/2 = 7{,}5\%$ selama 3 tahun [S2].</p>
  </details>
  <details>
  <summary><h3>E. Audit faktor perpindahan pada deret tanggal acak</h3></summary>
  <p><strong>Catatan:</strong> Checklist kendali eksponen saat jumlah arus lebih dari lima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan jumlah porsi waktu tepat sama dengan $|t_f - t_k|$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji jumlah $\tau_j = |t_f - t_k|$</li>
    <li>Uji monotonisitas faktor pada $i > 0$</li>
    <li>Cek titik awal dan akhir dulu</li>
    <li>Deteksi perubahan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat konsistensi partisi setiap baris adalah $\sum_j \tau_{k,j} = |t_f - t_k|$ dengan $\tau_{k,j} \ge 0$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom kontrol $\sum \tau - |t_f - t_k|$ yang wajib bernilai $0$ pada setiap baris [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $t=0{,}5$ ke $t=3{,}0$ dengan batas bunga di $t=2{,}0$: $\tau_1 = 1{,}5$, $\tau_2 = 1{,}0$, kontrol $= 2{,}5 - 2{,}5 = 0$. Latihan: audit empat arus dengan dua batas pergantian [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas otomatisasi makro spreadsheet [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin audit Bab 12 dan Bab 18 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan segmen awal $0{,}5$ tahun saat arus dimulai di tengah periode [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Nilai Kini Arus Kas Campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan pembahasan pada penghitungan nilai kini di $t=0$ untuk berbagai kombinasi arus [S2].</p>
  <details>
  <summary><h3>A. Penjumlahan nilai kini arus diskret berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $PV_0$ tunggal dari deret arus masa depan tak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $PV_0$ total serta porsi kontribusi tiap arus [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $PV_0 = \sum CF_k (1+i)^{-t_k}$</li>
    <li>Urutan kronologis menaik</li>
    <li>Makna modal awal setara</li>
    <li>Porsi persen tiap arus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kini total adalah $PV_0 = \sum_{k=1}^m CF_k v^{t_k}$ dengan $v=(1+i)^{-1}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom $(t_k, CF_k, v^{t_k}, PV_k)$, simpan minimal 6 desimal faktor, lalu jumlahkan $PV_k$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=8\%$: Rp15 jt ($t=1$), Rp20 jt ($t=2$), Rp10 jt ($t=4$), Rp25 jt ($t=5$) memberi $PV_0 = Rp55.400.543,75$. Latihan: hitung porsi persen arus $t=5$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menilai kelayakan bisnis berbasis NPV/IRR (ranah Buku 19) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Padanan mundur dari Bab 6 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus celah tahun ke-3 sehingga menggeser $t=4$ dan $t=5$ menjadi $3$ dan $4$ [S3].</p>
  </details>
  <details>
  <summary><h3>B. Penanganan arus di $t=0$ dan arus tertunda</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan uang muka langsung dari penerimaan di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan DP dan periode jeda tanpa salah menggeser pangkat [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uang muka $CF_0$ bernilai penuh ($v^0=1$)</li>
    <li>Pemisahan transaksi sekarang vs tertunda</li>
    <li>Kombinasi DP + termin acak</li>
    <li>Contoh paket pembelian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika ada transaksi di $t=0$, maka $PV_0 = CF_0 + \sum_{k=1}^m CF_k v^{t_k}$ dengan $t_k > 0$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $CF_0$ di baris teratas berfaktor $1$; diskontokan hanya arus dengan $t_k > 0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>DP Rp10 jt ($t=0$), termin Rp12 jt ($t=2$), dan Rp18 jt ($t=4$) pada $i=9\%$ bernilai kini Rp32.851.813,72. Latihan: naikkan DP menjadi Rp15 jt [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Anuitas tertunda level tetap merujuk ke Buku 08 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah indeks jadwal pinjaman Bab 15 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut mendiskonto DP di $t=0$ dengan $v^1$ [S4].</p>
  </details>
  <details>
  <summary><h3>C. Arus kas negatif atau penarikan di tengah periode</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai kini bersih aliran dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga tanda negatif pada setiap penarikan/biaya selama penjumlahan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti arus positif dan negatif segaris waktu</li>
    <li>Larangan pembatalan nominal lintas tanggal</li>
    <li>Contoh biaya perawatan berkala</li>
    <li>Interpretasi $PV_0 < 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada arus bertanda $CF_k \in \mathbb{R}$, nilai $PV_0$ dapat positif, nol, atau negatif sesuai bobot diskontonya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diskontokan setiap arus masuk dan keluar dengan tanda aslinya lalu jumlahkan secara aljabar [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=10\%$: $+20$ jt ($t=1$), $-18$ jt ($t=2$), $+10$ jt ($t=4$) memberi $PV_0 = Rp10.135.919,68$. Latihan: cari biaya $t=2$ agar $PV_0=0$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis *multiple IRR* dibahas penuh pada Buku 19 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar tanda berubah untuk Bab 10E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $20 - 18 + 10 = 12$ juta dulu baru didiskonto sekali [S2].</p>
  </details>
  <details>
  <summary><h3>D. Nilai kini dengan frekuensi pemajemukan sub-tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan suku bunga nominal $i^{(m)}$ ke tanggal bulanan/kuartalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai laju per sub-periode $j=i^{(m)}/m$ secara akurat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi $j = i^{(m)}/m$</li>
    <li>Konversi $n_k = m \cdot t_k$</li>
    <li>Alternatif efektif tahunan $i=(1+j)^m-1$</li>
    <li>Bukti kesamaan dua jalur hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor diskonto sub-tahunan adalah $(1+i^{(m)}/m)^{-mt} = (1+i)^{-t}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $j$, ubah seluruh tanggal menjadi satuan sub-periode $mt_k$, lalu diskontokan tiap arus [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $i^{(4)}=12\%$ ($j=3\%$), arus Rp8 jt ($6$ bln) dan Rp12 jt ($15$ bln) bernilai kini Rp17.892.072,69. Latihan: buktikan identik dengan efektif tahunan [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Anuitas umum $p \ne m$ dirinci dalam Buku 07 dan lanjutan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1D ke perhitungan nilai kini [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $i^{(4)}$ dengan 4 tetapi lupa mengalikan waktu tahun dengan 4 [S1].</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan batas bawah dan batas atas nilai kini</h3></summary>
  <p><strong>Catatan:</strong> Pagar cepat kewajaran angka $PV_0$ memakai tanggal ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengapit nilai $PV_0$ untuk arus positif dalam hitungan detik [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah $(1+i)^{-t_{\max}} \sum CF_k$</li>
    <li>Batas atas $(1+i)^{-t_{\min}} \sum CF_k$</li>
    <li>Uji wajib $PV_0 \le \sum CF_k$</li>
    <li>Deteksi salah tekan pangkat positif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh $CF_k \ge 0$ dan $i > 0$, maka $(1+i)^{-t_{\max}} S \le PV_0 \le (1+i)^{-t_{\min}} S \le S$ dengan $S=\sum CF_k$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan total nominal $S$ dengan faktor diskonto tanggal terjauh dan terdekat untuk mengapit hasil rinci [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Bab 5A ($S=70$ jt, $t \in [1,5]$, $i=8\%$), rentang wajib ialah [Rp47.640.823,79; Rp64.814.814,81], mengapit Rp55.400.543,75. Latihan: buat pagar untuk Bab 5D [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku langsung bila semua arus bertanda sama [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kendali mutu sebelum masuk ke Bab 6 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil $PV_0 > S$ saat $i > 0$ karena lupa tanda negatif di eksponen [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Nilai Akumulasi Arus Kas Campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas akumulasi saldo masa depan dari transaksi tak seragam ke satu horizon akhir $T$ [S1].</p>
  <details>
  <summary><h3>A. Akumulasi saldo pada tanggal akhir</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa setoran berbeda ke satu tanggal akhir $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $AV_T$ dari seluruh arus sebelum $T$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $AV_T = \sum CF_k(1+i)^{T-t_k}$</li>
    <li>Perbedaan $T-t_k$ vs $t_k$</li>
    <li>Arti saldo rekening akhir</li>
    <li>Perencanaan dana proyek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai akumulasi pada horizon $T \ge t_m$ adalah $AV_T = \sum_{k=1}^m CF_k(1+i)^{T-t_k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan tiap tanggal arus dari $T$, hitung $(1+i)^{T-t_k}$, kalikan nominal, lalu jumlahkan [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setoran Rp5 jt ($t=0$), Rp8 jt ($t=2$), Rp6 jt ($t=3$) pada $i=7\%$ memberi $AV_4 = Rp22.133.180,05$. Latihan: tambah setoran Rp4 jt tepat di $T=4$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Bunga tabungan berjenjang (*tiering*) berada di luar bab ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Kebalikan langsung dari Bab 5A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai indeks tanggal $t_k$ sebagai pangkat, bukan lama pengendapan $T-t_k$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Arus bertahap dengan jeda waktu tidak sama</h3></summary>
  <p><strong>Catatan:</strong> Menghitung saldo dana cadangan dari pengisian sporadis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $AV_T$ dan total bunga yang terkumpul dari jadwal tak teratur [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transaksi berjarak bulan acak</li>
    <li>Eksponen pecahan tahun</li>
    <li>Pengaruh lama pengendapan</li>
    <li>Total bunga $I = AV_T - \sum CF_k$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total bunga bersih selama $[0,T]$ ialah $I_{\text{total}} = AV_T - \sum_{k=1}^m CF_k$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satuan waktu terkecil secara konsisten lalu kurangkan total nominal setoran dari $AV_T$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=6\%$: Rp10 jt ($t=0$), Rp5 jt ($t=0{,}5$), Rp7 jt ($t=1{,}25$) menghasilkan $AV_2 = Rp24.005.378,62$ (bunga Rp2.005.378,62). Latihan: geser $t_2$ ke $0{,}75$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya administrasi bulanan tetap diperlakukan sebagai arus negatif terpisah [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis urutan waktu Bab 6C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh Rp22 jt mengendap penuh selama 2 tahun [S4].</p>
  </details>
  <details>
  <summary><h3>C. Efek urutan waktu terhadap nilai akhir</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua jadwal bernominal total sama tetapi urutan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur keuntungan setoran lebih awal saat $i > 0$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jadwal *front-loaded* vs *back-loaded*</li>
    <li>Selisih $\Delta[(1+i)^{T-t_a}-(1+i)^{T-t_b}]$</li>
    <li>Dampak pada likuiditas</li>
    <li>Persentase perbedaan saldo akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memindahkan nominal $\Delta > 0$ lebih awal sebesar $h>0$ menaikkan $AV_T$ sebesar $\Delta[(1+i)^{T-t_a} - (1+i)^{T-t_b}]$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $AV_T$ kedua jadwal pada $T$ identik lalu cek selisihnya langsung dari suku yang berpindah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>A: 12 jt ($t=0$), 6 jt ($t=2$); B: 6 jt ($t=0$), 12 jt ($t=2$). Pada $T=3$ ($i=8\%$): selisih $AV_A - AV_B = Rp1.078.272,00$. Latihan: verifikasi sama dengan $6\,\text{jt}(1{,}08^3-1{,}08)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Risiko likuiditas di luar $i$ tidak dimodelkan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung intuisi waktu ekivalen Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua jadwal semata dari jumlah nominal totalnya [S3].</p>
  </details>
  <details>
  <summary><h3>D. Akumulasi lintas rezim suku bunga nominal dan efektif</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan akun berbeda format penulisan suku bunga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyamakan $i^{(m)}$ dan $i$ ke satu faktor pertumbuhan tahunan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan $(1+i) = (1+i^{(m)}/m)^m$</li>
    <li>Efek frekuensi majemuk</li>
    <li>Rangkaian dua rezim berurutan</li>
    <li>Laju efektif rata-rata tahunan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua rezim setara bila menghasilkan faktor tahunan sama: $(1+i) = (1+i^{(m)}/m)^m = e^{\delta}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor pertumbuhan masing-masing selang dalam satu basis konsisten lalu kalikan berantai [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rp10 jt selama 2 tahun: tahun 1 memakai $i^{(12)}=12\%$ ($(1{,}01)^{12}$), tahun 2 memakai $i=10\%$ efektif. Saldo akhir Rp12.395.075,33. Latihan: cari laju efektif rata-rata tahunannya [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pajak atas bunga deposito tidak dimasukkan kecuali diminta [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar menuju Bab 14 (kekuatan bunga berubah) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan $i^{(12)}=12\%$ dengan $12\%$ efektif tahunan [S2].</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi nilai akumulasi terhadap nilai kini</h3></summary>
  <p><strong>Catatan:</strong> Uji silang bahwa $AV_T = PV_0(1+i)^T$ terpenuhi tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan dua hitungan terpisah konsisten via faktor $(1+i)^T$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti $AV_T = PV_0(1+i)^T$</li>
    <li>Deteksi salah tekan eksponen</li>
    <li>Rasio $AV_T/PV_0$ bebas nominal</li>
    <li>Batas selisih pembulatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bunga majemuk konstan $i$, selalu berlaku identitas eksak $AV_T = PV_0 (1+i)^T$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi $AV_T$ dengan $PV_0$ dari dua hitungan terpisah; wajib sama persis dengan $(1+i)^T$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 6A ($i=7\%$, $T=4$): $PV_0=Rp16.885.297,09$ dan $PV_0(1{,}07)^4=Rp22.133.180,05 = AV_4$. Latihan: rekonsiliasi Bab 5A pada $T=5$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku umum untuk bunga tunggal [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok Bab 4–6 sebelum pemecahan variabel Bab 7–11 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan selisih ribuan rupiah akibat memotong desimal terlalu awal [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Waktu Ekivalen Tunggal (Equated Time)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas satu tanggal $t^*$ saat pembayaran tunggal sebesar jumlah nominal melunasi seluruh kewajiban [S1].</p>
  <details>
  <summary><h3>A. Masalah satu pembayaran pengganti sebesar jumlah nominal</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat pembayaran pengganti $X = \sum CF_k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan $(\sum CF_k)v^{t^*} = \sum CF_k v^{t_k}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi nominal pengganti tepat $S = \sum CF_k$</li>
    <li>Makna pusat waktu nilai uang</li>
    <li>Syarat seluruh $CF_k > 0$</li>
    <li>Rentang jaminan $t_{\min} \le t^* \le t_{\max}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu ekivalen tunggal $t^*$ memenuhi $\left(\sum_{k=1}^m CF_k\right) v^{t^*} = \sum_{k=1}^m CF_k v^{t_k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan semua arus positif, hitung $S = \sum CF_k$, lalu jadikan $t^*$ sebagai variabel tunggal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp10 jt ($t=1$), Rp20 jt ($t=3$), Rp15 jt ($t=5$) diganti Rp45 jt ($i=8\%$): $45 v^{t^*} = 10v + 20v^3 + 15v^5$. Latihan: buktikan $1 < t^* < 5$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Nominal pengganti berbeda dari $S$ dibahas pada Bab 8 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menuju solusi eksak logaritmik Bab 7B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $t^*$ selalu sama dengan rata-rata sederhana $(1+3+5)/3$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Solusi eksak waktu ekivalen dengan logaritma</h3></summary>
  <p><strong>Catatan:</strong> Penurunan rumus tertutup $t^*$ untuk bunga majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $t^*$ eksak dan mengonversinya ke bulan/hari [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi $v^{t^*} = PV_0/S$</li>
    <li>Rumus $t^* = \ln(S/PV_0)/\ln(1+i)$</li>
    <li>Konversi pecahan tahun ke hari</li>
    <li>Substitusi balik verifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $S = \sum CF_k > 0$ dan $PV_0 = \sum CF_k v^{t_k}$, solusi eksak ialah $t^* = \frac{\ln(S/PV_0)}{\ln(1+i)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $S$ dan $PV_0$, ambil rasio $S/PV_0 > 1$, lalu bagi $\ln(S/PV_0)$ dengan $\ln(1+i)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 7A ($i=8\%$): $PV_0=Rp35.344.652,04$, sehingga $t^* = 3.1382$ tahun (37.66 bulan). Latihan: uji balik $45\,\text{jt}(1{,}08)^{-3.1382}$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Keunikan terjamin untuk $CF_k > 0$ dan $i > 0$ [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Tolok ukur akurasi bagi pendekatan Bab 7C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda $\ln(PV_0/S)$ tanpa minus sehingga menghasilkan $t^* < 0$ [S3].</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan rata-rata tertimbang (method of equated time)</h3></summary>
  <p><strong>Catatan:</strong> Rumus aproksimasi klasik tanpa logaritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{t}$ sebagai estimasi awal tanpa kalkulator ilmiah [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\bar{t} = \sum t_k CF_k / \sum CF_k$</li>
    <li>Asumsi linearitas saat $i$ kecil</li>
    <li>Ketidakbergantungan $\bar{t}$ terhadap $i$</li>
    <li>Fungsi sebagai tebakan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode waktu ekivalen pendekatan mendefinisikan $\bar{t} = \frac{\sum_{k=1}^m t_k CF_k}{\sum_{k=1}^m CF_k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan hasil kali $t_k CF_k$ lalu bagi dengan total nominal $S = \sum CF_k$ [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Bab 7A: $\bar{t} = (10\cdot 1 + 20\cdot 3 + 15\cdot 5)/45 = 3.2222$ tahun, sedikit melebihi $t^* = 3.1382$ tahun. Latihan: hitung ulang jika arus $t=5$ menjadi Rp30 jt [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang akurat untuk suku bunga tinggi atau rentang waktu panjang [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Objek pembuktian Jensen di Bab 7D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\bar{t}$ sebagai angka final kontrak bernilai besar [S1].</p>
  </details>
  <details>
  <summary><h3>D. Pembuktian ketaksamaan $\bar{t} \ge t^*$</h3></summary>
  <p><strong>Catatan:</strong> Bukti analitis bahwa pendekatan selalu melebihi atau sama dengan eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\bar{t} \ge t^*$ lewat ketaksamaan Jensen [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konveksitas ketat $f(t)=v^t$ untuk $i>0$</li>
    <li>Bobot probabilitas $w_k = CF_k/S$</li>
    <li>Pembalikan tanda saat mengambil $\log_v$</li>
    <li>Syarat kesamaan ($i=0$ atau satu tanggal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $v^t$ konveks, $v^{\bar{t}} = v^{\sum w_k t_k} \le \sum w_k v^{t_k} = v^{t^*}$, sehingga $\bar{t} \ge t^*$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan Jensen pada bobot $w_k > 0$, lalu terapkan $\log_v$ yang membalik ketaksamaan karena $0<v<1$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 7B–7C, $v^{\bar{t}}=0.780371 < v^{t^*}=0.785437$, selisih $\bar{t}-t^* = 0.0841$ tahun (30.7 hari). Latihan: uji pada $i=20\%$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib seluruh $CF_k > 0$ agar bobot sah [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan bias sistematis bagi penerima pembayaran [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda pertidaksamaan ketika mengambil $\log_v$ [S3].</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi galat pendekatan pada rentang suku bunga berbeda</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pelebaran selisih $\bar{t} - t^*$ saat suku bunga meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat orde kedua memakai variansi waktu bobot [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi galat untuk $i=2\%$ sampai $18\%$</li>
    <li>Keterkaitan terhadap $\delta$ dan variansi waktu</li>
    <li>Rumus taksiran $\frac{\delta}{2}\text{Var}_w(t)$</li>
    <li>Ambang beralih ke solusi eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi orde kedua menghasilkan taksiran $\bar{t} - t^* \approx \frac{\delta}{2} \sum_{k=1}^m w_k(t_k - \bar{t})^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung variansi bobot $\text{Var}_w(t)$, kalikan dengan $\delta/2$, lalu bandingkan terhadap ambang toleransi hari [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\text{Var}_w(t)=2.1728$ dan $i=8\%$ ($\delta=0.0770$), taksiran galat ialah 0.0836 tahun, dekat dengan eksak 0.0841 tahun. Latihan: cek untuk $i=15\%$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Durasi Macaulay obligasi menjadi bahasan Buku 24 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum desain pembayaran pengganti Bab 8 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selisih hari $\bar{t}-t^*$ konstan terlepas dari tingkat bunga [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pembayaran Pengganti Tunggal dan Jamak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan nilai pada konsolidasi utang maupun penjadwalan ulang menjadi dua, tiga, atau pembayaran balon [S4].</p>
  <details>
  <summary><h3>A. Konsolidasi beberapa utang menjadi satu pembayaran</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tiga kewajiban jatuh tempo berbeda ke satu tanggal $t_x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pembayaran tunggal pengganti $X$ di $t_x$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan $t_f = t_x$</li>
    <li>Akumulasi kiri dan diskonto kanan</li>
    <li>Perbandingan $X$ terhadap total nominal</li>
    <li>Uji silang di $t_f=0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembayaran tunggal di $t_x$ adalah $X = \sum_{k=1}^m D_k (1+i)^{t_x - t_k}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci `TF` di $t_x$, pindahkan seluruh utang lama ke $t_x$, lalu jumlahkan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp10 jt ($t=1$), Rp15 jt ($t=3$), Rp20 jt ($t=5$) diganti $X$ di $t_x=3$ ($i=8\%$) memberi Rp43.810.776,41. Latihan: geser ke $t_x=4$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Denda pelunasan dipercepat dibahas pada Bab 15 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakumulasi utang $t=5$ meski dibayar lebih cepat di $t=3$ [S4].</p>
  </details>
  <details>
  <summary><h3>B. Penjadwalan ulang satu utang menjadi dua pembayaran</h3></summary>
  <p><strong>Catatan:</strong> Memecah kewajiban menjadi dua cicilan sama besar $X$ pada $t_1, t_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan koefisien $X$ untuk memecahkan dua pembayaran setara [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan nilai di $t_f = t_1$</li>
    <li>Pemfaktoran $X(1 + v^{t_2 - t_1})$</li>
    <li>Perbandingan total bayar $2X$ terhadap pokok</li>
    <li>Verifikasi di $t_f = t_2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila dua pembayaran sama besar $X$ di $t_1, t_2$ menggantikan $D$ di $t_D$, maka $X = \frac{D(1+i)^{t_1 - t_D}}{1 + v^{t_2 - t_1}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $t_f = t_1$, faktorkan $X$, lalu bagi nilai utang di $t_1$ dengan koefisiennya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp30 jt ($t=0$, $i=6\%$) dilunasi $X$ di $t=2$ dan $t=4$: $X = Rp17.834.954,23$ (total $2X=Rp35.669.908,46$). Latihan: uji di $t_f=4$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel amortisasi pokok/bunga bulanan dibahas pada Buku 10 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 8A ke jadwal dua pembayaran [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi utang dengan $2$ lalu memajukan masing-masing tanpa memfaktorkan persamaan [S3].</p>
  </details>
  <details>
  <summary><h3>C. Penjadwalan ulang ke tiga pembayaran dengan perbandingan tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tiga pembayaran berasio seperti $X, 2X, 2X$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan pembayaran berasio dalam satu variabel $X$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $c_1 X, c_2 X, c_3 X$</li>
    <li>Pemilihan $t_f = t_3$</li>
    <li>Cek akhir rasio nominal</li>
    <li>Pola arus musiman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan rasio $(c_1, c_2, c_3)$ pada $t_f=t_3$, $X \sum_{j=1}^3 c_j (1+i)^{t_3 - t_j} = \text{Utang di } t_3$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan koefisien $X$ pada $t_f$, selesaikan $X$, lalu kalikan dengan $c_j$ [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp50 jt ($t=0$, $i=7\%$) dibayar $X, 2X, 2X$ di $t=1,2,3$ memberi $X=Rp11.590.030,09$. Latihan: hitung ketiganya dan cek $PV_0$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Deret tumbuh panjang ($n$ besar) merujuk ke topik anuitas berubah [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 9B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $1+2+2=5$ lalu membagi nilai akhir utang langsung dengan $5$ [S4].</p>
  </details>
  <details>
  <summary><h3>D. Pengaturan pembayaran akhir (balloon payment)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa besar $B$ di akhir kontrak ketika cicilan awal lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan *balloon payment* $B$ agar saldo akhir tepat nol [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran cicilan awal $P_k < $ angsuran normal</li>
    <li>Pemilihan $t_f = T$</li>
    <li>Rumus $B = L(1+i)^T - \sum P_k(1+i)^{T-t_k}$</li>
    <li>Uji kemampuan bayar di $T$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembayaran balon di akhir tenor $T$ adalah $B = L(1+i)^T - \sum_k P_k(1+i)^{T-t_k}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akumulasi pokok dan semua cicilan awal ke $T$, lalu ambil selisih keduanya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp80 jt ($t=0$, $i=8\%$) dicicil Rp15 jt ($t=1$) dan Rp20 jt ($t=2$); sisa balon $B$ di $t=3$ ialah Rp61.680.960,00. Latihan: naikkan cicilan $t=1$ sebesar Rp5 jt [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Risiko *refinancing* perbankan tidak dibahas di buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Landasan restrukturisasi Bab 15 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $80 - 15 - 20 = 45$ jt dulu baru dimajukan ke $t=3$ [S2].</p>
  </details>
  <details>
  <summary><h3>E. Uji sensitivitas waktu jatuh tempo pembayaran pengganti</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak menggeser tanggal pembayaran pengganti sebesar $\Delta t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan $X_1$ ke tanggal kandidat $t_2$ dalam satu langkah [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $X_2 = X_1 (1+i)^{t_2 - t_1}$</li>
    <li>Tambahan biaya penundaan</li>
    <li>Penghematan percepatan bayar</li>
    <li>Tabel opsi tanggal bayar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X_1$ di $t_1$ setara dengan jadwal lama, maka $X_2 = X_1(1+i)^{t_2 - t_1}$ setara di $t_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup geser nilai acuan $X_1$ menggunakan $(1+i)^{\Delta t}$ tanpa menghitung ulang utang lama [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 8A ($i=8\%$): $X(3)=Rp43.810.776,41$, $X(4)=Rp47.315.638,52$, $X(2)=Rp40.565.533,71$. Latihan: hitung selisih $X(5)-X(2)$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan lokal dibahas pada Bab 17 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7–8 menuju Bab 9 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang semua utang lama setiap kali menggeser tanggal bayar [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Persamaan Nilai dengan Variabel Nilai Tak Diketahui</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas isolasi aljabar untuk satu maupun dua pembayaran tak diketahui beserta arus tertahan [S3].</p>
  <details>
  <summary><h3>A. Isolasi aljabar satu pembayaran tak diketahui $X$</h3></summary>
  <p><strong>Catatan:</strong> Menata ulang persamaan linear saat suku tersebar di kedua ruas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bentuk $aX = b$ dengan rapi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan suku $X$ ke satu ruas</li>
    <li>Pengumpulan konstanta ke ruas lain</li>
    <li>Penyederhanaan koefisien $(1+i)^{t_f - t_X}$</li>
    <li>Uji balik nilai akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap persamaan nilai linear dalam satu variabel $X$ dapat direduksi menjadi $aX = b$ ($a > 0$) sehingga $X = b/a$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih `TF`, kumpulkan koefisien $X$, pindahkan semua konstanta ke ruas seberang, lalu bagi $b/a$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=7\%$, kewajiban Rp12 jt ($t=1$) dan $X$ ($t=4$) diimbangi Rp8 jt ($t=0$) dan Rp15 jt ($t=3$), memberi $X=Rp11.835.852,08$. Latihan: ulangi di $t_f=0$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan non-linear untuk $i$ dan $t$ dibahas di Bab 10–11 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Template aljabar dasar bagi Bab 9B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda konstanta saat menyeberangi tanda sama dengan [S4].</p>
  </details>
  <details>
  <summary><h3>B. Dua pembayaran tak diketahui dengan relasi linear</h3></summary>
  <p><strong>Catatan:</strong> Menangani syarat seperti $Y = X + c$ atau $Y = kX$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mensubstitusikan relasi linear hingga tersisa satu variabel [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi selisih tetap $Y = X + c$</li>
    <li>Substitusi proporsional $Y = kX$</li>
    <li>Pemisahan konstanta $c(1+i)^{t_f - t_Y}$</li>
    <li>Verifikasi dua syarat sekaligus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $Y=kX+c$, maka $X[(1+i)^{t_f-t_X}+k(1+i)^{t_f-t_Y}] = K - c(1+i)^{t_f-t_Y}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $Y$, pindahkan suku $c$ ke ruas konstanta, cari $X$, lalu hitung $Y$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp40 jt ($t=0$, $i=8\%$) dilunasi $X$ ($t=2$) dan $Y=X+5\,\text{jt}$ ($t=4$), memberi $X=Rp22.811.834,56$. Latihan: ganti syarat menjadi $Y=1{,}2X$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Dua variabel bebas dibahas singkat pada Bab 9F [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8C dengan suku selisih tetap [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memindahkan nilai konstanta $c=5$ jt ke tanggal fokus [S4].</p>
  </details>
  <details>
  <summary><h3>C. Persamaan linear gabungan dengan arus tertahan</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan saldo awal $B_0$ dan target saldo akhir $B_T$ secara benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari setoran/penarikan tak diketahui di tengah masa tabungan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo awal $B_0$ sebagai arus di $t=0$</li>
    <li>Target $B_T$ sebagai saldo di $t=T$</li>
    <li>Kombinasi penarikan tengah jalan</li>
    <li>Pengecekan saldo tidak turun di bawah nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Target akhir memenuhi $B_T = B_0(1+i)^T + \sum CF_k(1+i)^{T-t_k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $t_f = T$, masukkan $B_0$ dan semua transaksi sebelum $T$, lalu selesaikan variabel setoran [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saldo awal Rp15 jt ($t=0$, $i=6\%$), tarik Rp8 jt ($t=2$), setor $X$ ($t=3$), target Rp30 jt ($t=5$) memberi $X=Rp17.314.653,20$. Latihan: cek saldo tepat sesudah $t=2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Penalti saldo minimum bank tidak dimodelkan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 12C [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bunga atas saldo awal sesudah penarikan sebagian [S1].</p>
  </details>
  <details>
  <summary><h3>D. Pemecahan masalah penarikan dan setoran berulang tak seragam</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beberapa setoran sama $X$ di antara jadwal penarikan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan faktor perpindahan seluruh lokasi $X$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan setoran dan penarikan</li>
    <li>Koefisien total $\sum (1+i)^{t_f-s_j}$</li>
    <li>Cek saldo antara tidak negatif</li>
    <li>Uji silang di $t=0$ dan $T$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k$ setoran $X$ di $s_1,\dots,s_k$, koefisien $X$ pada $t_f$ adalah $\sum_{j=1}^k (1+i)^{t_f - s_j}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan faktor setiap posisi $X$, lalu bagi nilai target bersih dengan koefisien total [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penarikan Rp10 jt ($t=2$) dan Rp12 jt ($t=4$) pada $i=5\%$ ditutup dua setoran $X$ ($t=0,1$), memberi $X=Rp9.702.371,08$. Latihan: verifikasi saldo di $t=2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Anuitas jiwa berbasis tabel mortalitas di luar lingkup buku ini [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung ke tabel saldo berjalan Bab 12 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa kecukupan saldo saat penarikan pertama tiba [S2].</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan kewajaran tanda dan besar $X$</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan makna finansial bila solusi $X$ bernilai negatif atau nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda negatif sah (*refund*) dari kesalahan tanda hitung [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti $X>0$, $X=0$, $X<0$</li>
    <li>Kasus kelebihan bayar</li>
    <li>Uji kasar terhadap total nominal</li>
    <li>Penelusuran mundur jika orde meleset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi $X < 0$ pada model pembayaran berarti kewajiban telah terlampaui sehingga terjadi pengembalian dana $|X|$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit ulang semua eksponen dan tanda; bila benar, tafsirkan nilai negatif sebagai arus berbalik arah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp20 jt ($t=0$, $i=10\%$) sudah dibayar Rp25 jt ($t=1$); sisa di $t=2$ ialah $24{{,}}2 - 27{{,}}5 = -3{{,}}3$ jt (kreditur mengembalikan Rp3,3 jt). Latihan: hitung nilai pengembalian di $t=1$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek hukum pengembalian kelebihan bayar tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Filter logika sebelum masuk ke Bab 10 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda minus secara sepihak dan tetap menagih debitur [S3].</p>
  </details>
  <details>
  <summary><h3>F. Sistem dua persamaan nilai dengan dua variabel bebas</h3></summary>
  <p><strong>Catatan:</strong> Pengantar penyelesaian sistem linear $2 \times 2$ independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dua pembayaran bebas $(X, Y)$ dari dua syarat independen [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat independensi dua persamaan</li>
    <li>Metode eliminasi $2 \times 2$</li>
    <li>Uji determinan $\Delta \ne 0$</li>
    <li>Contoh dua tingkat bunga berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem $a_1 X + b_1 Y = c_1$ dan $a_2 X + b_2 Y = c_2$ unik bila $a_1 b_2 - a_2 b_1 \ne 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua persamaan independen, periksa determinan tak nol, lalu eliminasi salah satu variabel [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $X$ ($t=1$) dan $Y$ ($t=2$) bernilai kini Rp18 jt pada $i=5\%$ dan Rp16,5 jt pada $i=10\%$, eliminasi menghasilkan $(X, Y)$ unik. Latihan: hitung determinan sistem dan nilai $X, Y$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi portofolio multi-aset dibahas pada Buku 23–24 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok aljabar linear Bab 9 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membentuk persamaan kedua sekadar dengan menggeser tanggal fokus persamaan pertama [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pencarian Suku Bunga dari Persamaan Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pencarian suku bunga efektif tersirat $i$ dari persamaan nilai dasar tanpa menggantikan analisis yield lanjutan Buku 16 [S3].</p>
  <details>
  <summary><h3>A. Pengantar inversi suku bunga sebagai akar polinomial</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan nilai bertanggal bulat menjadi polinomial dalam $u=1+i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis polinomial baku $P(u)=0$ pada tanggal fokus paling kanan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $u=1+i>0$ di $t_f=t_{\max}$</li>
    <li>Derajat sama dengan rentang $t_{\max}-t_{\min}$</li>
    <li>Syarat $u>0$ ($i>-100\%$)</li>
    <li>Batas dibanding MWRR/TWRR Buku 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $t_f=T$ dengan $t_k \in \mathbb{Z}$, persamaan nilai menjadi polinomial $P(u)=\sum CF_k u^{T-t_k}=0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan pangkat $T-t_k$ menurun lalu sederhanakan koefisien dengan FPB [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman Rp10 jt ($t=0$) dilunasi Rp4 jt ($t=1$), Rp4 jt ($t=2$), Rp5 jt ($t=3$) membentuk $10u^3-4u^2-4u-5=0$. Latihan: susun ulang bila pembayaran $t=2$ dihapus [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan metrik yield lanjutan ada pada Buku 16 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan trik Bab 3D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisakan eksponen negatif sehingga salah membaca derajat polinomial [S3].</p>
  </details>
  <details>
  <summary><h3>B. Kasus eksak satu atau dua periode (linear dan kuadratik)</h3></summary>
  <p><strong>Catatan:</strong> Solusi tertutup untuk rentang satu atau dua periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan akar positif eksak $i$ memakai rumus kuadratik [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu periode: $i = AV_1/PV_0 - 1$</li>
    <li>Dua periode: rumus ABC</li>
    <li>Pemilihan akar $u>0$</li>
    <li>Uji substitusi balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $au^2+bu+c=0$ ($a>0, c<0$), akar positif tunggal ialah $u=(-b+\sqrt{b^2-4ac})/(2a)$ dan $i=u-1$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi $a,b,c$, hitung $\Delta=b^2-4ac$, ambil akar positif $u$, lalu kurangi $1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $10u^2-5u-7=0$: $\Delta=305$, $u=1.123212$, sehingga $i=12.3212\%$. Latihan: selesaikan $8u^2-3u-6=0$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup derajat tiga atau empat tidak dianjurkan untuk hitungan tangan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pembanding eksak bagi aproksimasi Bab 10C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $1$ dari $u$ saat melaporkan nilai $i$ [S4].</p>
  </details>
  <details>
  <summary><h3>C. Metode interpolasi linear untuk estimasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Menaksir akar di antara dua persentase berbeda tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan interpolasi linear satu langkah [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua titik awal $f(i_L)f(i_R)<0$</li>
    <li>Rumus interpolasi linear</li>
    <li>Pengaruh lebar selang</li>
    <li>Iterasi berulang untuk presisi tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f(i_L)f(i_R)<0$, aproksimasi linear memberi $i_1 = i_L - f(i_L)\frac{i_R-i_L}{f(i_R)-f(i_L)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua angka persen bulat berlawanan tanda, hitung $i_1$, lalu persempit selang [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $f(i)=10(1+i)^2-5(1+i)-7$: $f(10\%)=-0.4000$, $f(15\%)=0.4750$, interpolasi memberi $12.2857\%$ (eksak $12.3212\%$). Latihan: ulangi pada $[12\%, 13\%]$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Metode Newton-Raphson atau secant berada pada cabang metode numerik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Praktis tanpa kalkulator keuangan [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan ekstrapolasi di luar selang bila tanda kedua titik sama [S3].</p>
  </details>
  <details>
  <summary><h3>D. Metode bagi dua (bisection) untuk rentang aman</h3></summary>
  <p><strong>Catatan:</strong> Menjamin konvergensi pencarian $i$ dengan membelah dua selang pengapit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan iterasi *bisection* hingga galat di bawah $0{,}01\%$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Nilai Antara pada $[a_0,b_0]$</li>
    <li>Titik tengah $m_k=(a_k+b_k)/2$</li>
    <li>Pembaruan selang berdasarkan tanda $f(m_k)$</li>
    <li>Batas galat $(b_0-a_0)/2^{k+1}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sesudah $k$ iterasi, lebar selang menjadi $(b_0-a_0)/2^k$ sehingga titik tengah aman dari divergensi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $f(m)$; ganti ujung selang yang bertanda sama dengan $f(m)$ hingga lebar cukup kecil [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $[0{,}10;0{,}14]$, $m_1=0{,}12$ memberi $f=-0{,}056<0$ sehingga selang menjadi $[0{,}12;0{,}14]$; $m_2=0{,}13$ memberi $f=+0{,}119>0$, menjadi $[0{,}12;0{,}13]$. Latihan: lanjutkan dua iterasi [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Lebih lambat dari Newton-Raphson tetapi kebal divergensi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang untuk mencari $t$ di Bab 11C [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ujung baru berdasarkan kecilnya $|f(m)|$ bukan tandanya [S2].</p>
  </details>
  <details>
  <summary><h3>E. Penafsiran akar ganda dan syarat kelayakan ekonomis</h3></summary>
  <p><strong>Catatan:</strong> Menguji jumlah kemungkinan akar positif menggunakan perubahan tanda arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan tanda Descartes pada barisan arus kas [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan pergantian tanda arus dengan akar positif</li>
    <li>Satu pergantian tanda menjamin keunikan $i$</li>
    <li>Arus bolak-balik dapat memicu dua akar</li>
    <li>Penyaringan $u \le 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Tanda Descartes membatasi banyaknya akar riil positif paling banyak sama dengan jumlah perubahan tanda koefisien $P(u)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perubahan tanda $+$ ke $-$ (dan sebaliknya) pada arus terurut waktu sebelum menyimpulkan keunikan $i$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Arus $(+10, -23, +13{,}2)$ memiliki dua perubahan tanda sehingga memiliki dua akar positif: $i=10\%$ dan $i=20\%$. Latihan: substitusi balik keduanya [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan investasi pada proyek *multiple IRR* dibahas penuh di Buku 19 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pencarian $i$ menuju pencarian $t$ di Bab 11 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim suku bunga selalu unik tanpa memeriksa tanda arus [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pencarian Waktu Tidak Diketahui dalam Arus Campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pencarian tanggal $t$ secara logaritmik maupun numerik agar persamaan nilai seimbang [S4].</p>
  <details>
  <summary><h3>A. Persamaan waktu pada dua arus berbeda arah</h3></summary>
  <p><strong>Catatan:</strong> Mencari lama pengendapan modal tunggal untuk menyamai satu target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $t=\ln(B/A)/\ln(1+i)$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $A(1+i)^t = B$</li>
    <li>Logaritma natural atau basis 10</li>
    <li>Syarat $B>A$ untuk $t>0$</li>
    <li>Uji balik pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $A, B > 0$ dan $i > 0$, waktu eksak ialah $t = \frac{\ln(B/A)}{\ln(1+i)}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi $B/A$, ambil $\ln$ kedua ruas, lalu bagi dengan $\ln(1+i)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rp12 jt tumbuh menjadi Rp20 jt pada $i=9\%$ dalam $t=5.9276$ tahun. Latihan: ulangi bila $i^{(2)}=9\%$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Waktu untuk anuitas seragam sudah dicakup Buku 06 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar aljabar bagi Bab 11B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $\ln(B/A)$ dengan $i$ langsung alih-alih $\ln(1+i)$ [S4].</p>
  </details>
  <details>
  <summary><h3>B. Persamaan logaritmik saat jumlah arus dapat difaktorkan</h3></summary>
  <p><strong>Catatan:</strong> Menarik faktor persekutuan $v^t$ dari dua pembayaran berjarak tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan bentuk $v^t(C_1 + C_2 v^k) = P$ secara tertutup [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola $t$ dan $t+k$</li>
    <li>Pemilihan $t_f=0$</li>
    <li>Pemfaktoran $v^t$</li>
    <li>Perluasan ke tiga arus berjarak relatif tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tanggal pembayaran berbentuk $t+d_j$, maka $v^t = P / \sum_j C_j v^{d_j}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarkan $v^t$, hitung angka dalam kurung, bagi $P$, lalu selesaikan dengan logaritma [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembayaran Rp10 jt ($t$) dan Rp15 jt ($t+2$) melunasi Rp18 jt ($t=0$, $i=6\%$) pada $t=4.4659$ tahun. Latihan: cek $PV_0$ keduanya [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Bila terdapat arus tetap bukan di $t=0$ dan lebih dari satu suku $t$, pakai Bab 11C [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ide Bab 7B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\ln(C_1 v^t + C_2 v^{t+2})$ seolah sama dengan penjumlahan logaritma [S3].</p>
  </details>
  <details>
  <summary><h3>C. Pencarian waktu secara numerik pada arus campuran</h3></summary>
  <p><strong>Catatan:</strong> Mengapit $t$ saat faktor $v^t$ tidak dapat diisolasi secara aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan $t$ memakai pengapitan selang dan bagi dua [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus campuran tanggal tetap dan variabel</li>
    <li>Uji monotonisitas saldo $g(t)$</li>
    <li>Pengapitan $[t_L, t_R]$</li>
    <li>Presisi satu hari ($\approx 0{,}003$ tahun)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sisa monoton $g(t)$ menjamin akar unik di $[t_L, t_R]$ saat $g(t_L)g(t_R)<0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai bulat $t$ hingga tanda berganti lalu jalankan *bisection* seperti Bab 10D [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Utang Rp25 jt ($t=0$, $i=8\%$) dibayar Rp10 jt ($t=1$) dan Rp18 jt ($t>1$): $18(1{,}08)^{-t} = 25 - 10(1{,}08)^{-1} = 15{,}7407$ jt. Latihan: selesaikan $t$ eksaknya lalu uji numerik bila bunga berganti di $t=2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi pustaka numerik pemrograman tidak dibahas di sini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali metode Bab 10D [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $\bar{t}$ Bab 7C padahal jumlah pembayaran berbeda dari pokok [S1].</p>
  </details>
  <details>
  <summary><h3>D. Pembulatan waktu ke hari atau periode pembayaran utuh</h3></summary>
  <p><strong>Catatan:</strong> Mengubah bilangan riil $t^*$ menjadi tanggal kalender nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur efek pembulatan ke atas maupun ke bawah pada saldo [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi desimal tahun ke hari ($\times 365$)</li>
    <li>Efek kurang/lebih bayar saat pembulatan</li>
    <li>Konvensi hari kerja akhir bulan</li>
    <li>Kebutuhan penyesuaian nominal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membulatkan $t^*$ ke $t_{\text{bulat}} = t^* + \Delta t$ mengubah nilai bayar menjadi $X_{\text{baru}} = X_{\text{lama}}(1+i)^{\Delta t}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bulatkan $t^*$ ke tanggal sah lalu lanjutkan koreksi rupiah di Bab 11E [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 11A ($t^*=5.9276$ thn), membulatkan ke $t=6$ thn mengubah akumulasi Rp12 jt menjadi Rp20.125.201,33. Latihan: hitung selisihnya terhadap Rp20 jt [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan kliring hari libur bank antar-negara di luar bahasan ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung ke Bab 11E [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan waktu ke bilangan bulat tetapi tetap mempertahankan nominal lama [S4].</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian selisih pembayaran akibat pembulatan waktu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung *drop payment* atau koreksi akhir agar saldo kembali nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\Delta X$ tepat pada tanggal jatuh tempo bulat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo pada pembulatan bawah</li>
    <li>Kelebihan bayar pada pembulatan atas</li>
    <li>Penggabungan ke pembayaran akhir</li>
    <li>Rekonsiliasi nol rupiah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi pembayaran di $t_{\text{bulat}}$ ialah $\Delta X = S(t_{\text{bulat}}) - S(t^*)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung saldo terutang pada $t_{\text{bulat}}$ memakai akumulasi Bab 6 agar pelunasan bersih [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 11A ($i=9\%$), jika dibayar tepat di $t=5$ tahun, nilai utang ialah Rp18.463.487,46, menghemat Rp1.536.512,54 dari rencana Rp20 jt. Latihan: cek untuk $t=5{,}5$ tahun [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Penyesuaian bunga harian kartu kredit dibahas di buku amortisasi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok variabel $(X, i, t)$ Bab 7–11 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan selisih pembulatan waktu pada pinjaman nominal besar [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel Arus Kas dan Audit Rekonsiliasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan format tabel kerja standar agar perpindahan nilai dan saldo berjalan mudah diaudit [S4].</p>
  <details>
  <summary><h3>A. Penyusunan tabel kronologis arus masuk dan keluar</h3></summary>
  <p><strong>Catatan:</strong> Menata semua transaksi ke satu tabel urut waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat kolom Tanggal, $t_k$, Masuk, Keluar, dan Bersih [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan menaik $t_k$</li>
    <li>Penggabungan tanggal sama</li>
    <li>Pemisahan kolom Masuk/Keluar</li>
    <li>Label satuan dan bunga di header</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiap baris memuat $(t_k, CF_k^{\text{masuk}}, CF_k^{\text{keluar}}, CF_k^{\text{bersih}})$ dengan selisih bersih di kolom terakhir [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan kronologis, gabungkan tanggal kembar, lalu jumlahkan kolom Bersih sebagai kontrol awal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ($i=8\%$): `t=0` (+50 jt), `t=1` (-15 jt), `t=3` (-25 jt); total nominal bersih +Rp10 jt (sebelum bunga). Latihan: sisipkan arus masuk Rp5 jt di `t=2` [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Format PSAK 2 / IAS 7 laporan arus kas tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Masukan utama bagi Bab 12B [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tanggal acak sehingga perhitungan bunga berjalan tertukar [S4].</p>
  </details>
  <details>
  <summary><h3>B. Kolom faktor akumulasi dan diskonto per baris</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan faktor $(1+i)^{t_f - t_k}$ dan nilai setara di $t_f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menjumlahkan kolom `Nilai di tf` [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta $t_f$ dan $i$ di header</li>
    <li>Kolom $\Delta t_k = t_f - t_k$</li>
    <li>Minimal 6 desimal faktor</li>
    <li>Syarat jumlah total nol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai baris ke-$k$ pada $t_f$ adalah $V_k(t_f) = CF_k^{\text{bersih}}(1+i)^{t_f - t_k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom `dt`, `Faktor`, dan `Nilai di tf`; cek apakah jumlahnya mendekati nol [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $t_f=3$ ($i=8\%$): `t=0` (+50 jt) menjadi Rp62.985.600,00, `t=1` (-15 jt) menjadi Rp-17.496.000,00, `t=3` (-25 jt). Latihan: cari pelunasan di `t=3` agar total nol [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Sintaks rumus spreadsheet `XNPV`/`XIRR` tidak dibahas khusus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel sebelum saldo berjalan Bab 12C [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong faktor `1,259712` menjadi `1,26` pada nominal besar [S3].</p>
  </details>
  <details>
  <summary><h3>C. Kolom saldo berjalan dari periode ke periode</h3></summary>
  <p><strong>Catatan:</strong> Melacak perkembangan saldo secara rekursif di setiap tanggal transaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan saldo sebelum ($B_k^-$) dan sesudah ($B_k^+$) transaksi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekursi $B_k^- = B_{k-1}^+(1+i)^{t_k - t_{k-1}}$</li>
    <li>Pembaruan $B_k^+ = B_k^- + CF_k$</li>
    <li>Bunga selang $I_k = B_k^- - B_{k-1}^+$</li>
    <li>Pemantauan pergantian tanda saldo</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saldo berjalan diperbarui lewat $B_k^- = B_{k-1}^+(1+i)^{t_k-t_{k-1}}$ dan $B_k^+ = B_k^- + CF_k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari $B_0^+ = CF_0$, kembangkan saldo antar-tanggal, catat bunga, lalu tambahkan arus [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Rp50 jt ($t=0$, $i=8\%$): bayar 15 jt di $t=1$ menyisakan $B_1^+=39$ jt; di $t=3$, $B_2^-=Rp45.489.600,00$, setelah bayar 25 jt tersisa $B_2^+=Rp20.489.600,00$. Latihan: samakan dengan jumlah kolom Bab 12B [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Jadwal amortisasi angsuran tetap bulanan ada di Buku 10 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar rekonsiliasi retrospektif-prospektif Bab 12D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung bunga selang baru dari saldo sesudah pembayaran keliru [S2].</p>
  </details>
  <details>
  <summary><h3>D. Rekonsiliasi metode retrospektif dan prospektif</h3></summary>
  <p><strong>Catatan:</strong> Uji kesamaan saldo dari masa lalu dan masa depan di sembarang titik $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $B_t^{\text{retro}} = B_t^{\text{prosp}}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi retrospektif ($t_k \le t$)</li>
    <li>Definisi prospektif ($t_k > t$)</li>
    <li>Bukti kesetaraan saat saldo seimbang</li>
    <li>Pencarian entri terlewat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat persamaan nilai seimbang, $\sum_{t_k \le t} CF_k(1+i)^{t-t_k} = -\sum_{t_k > t} CF_k(1+i)^{t-t_k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua sisi secara independen di titik tengah $t$ lalu pastikan selisihnya nol [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 12C, pelunasan di $t=5$ adalah Rp23.899.069,44; nilai prospektif di $t=1$ tepat Rp39.000.000,00 (= Rp39 jt). Latihan: uji di $t=2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya administrasi tertangguh dibahas pada Buku 10–11 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Wujud operasional invariansi Bab 3B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan transaksi tepat di tanggal $t$ ke kedua metode sekaligus [S1].</p>
  </details>
  <details>
  <summary><h3>E. Deteksi selisih pembulatan dan kesalahan entri tanda</h3></summary>
  <p><strong>Catatan:</strong> Aturan cepat melacak sumber residu $\varepsilon(t_f) \ne 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai tes bagi-2 untuk menemukan entri bertanda terbalik [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Residu kecil (< Rp1) vs besar</li>
    <li>Tes bagi-2: $\Delta \varepsilon = 2|CF_k|m(t_k,t_f)$</li>
    <li>Indikasi salah geser satu periode</li>
    <li>Penyesuaian akhir bersih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda pada satu arus bernilai $A$ menyebabkan residu tepat $\Delta \varepsilon = 2A(1+i)^{t_f-t_k}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi residu dengan $2$ lalu cocokkan hasilnya dengan kolom `Nilai di tf` [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika arus `t=1` (-15 jt, nilai `t=3` = -17.496.000) keliru bertanda +, residu menjadi +34.992.000; dibagi 2 langsung menunjuk baris `t=1`. Latihan: lacak jika residu dua kali baris `t=0` [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Skrip audit ERP elektronik di luar lingkup buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju aturan komersial Bab 13 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis selisih besar sebagai pembulatan tanpa melacak baris sumbernya [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Arus Kas Berbasis Bunga Tunggal dan Aturan Komersial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pelunasan sebagian jangka pendek di bawah Aturan Pedagang (*Merchant's Rule*) dan Aturan AS (*U.S. Rule*) [S2].</p>
  <details>
  <summary><h3>A. Perbandingan konseptual Aturan Pedagang dan Aturan AS</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan perlakuan bunga berjalan saat pembayaran sebagian diterima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rumus dan dampak saldo antara Merchant's Rule dan U.S. Rule [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Merchant's Rule: semua pokok/cicilan diakumulasi ke $T$</li>
    <li>U.S. Rule: bunga dilunasi tiap tanggal cicilan</li>
    <li>Pemajemukan implisit pada U.S. Rule</li>
    <li>Perbandingan di bawah 1 tahun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Merchant's Rule: $B_T = L(1+rT) - \sum P_k(1+r(T-t_k))$; U.S. Rule memperbarui pokok pada setiap $t_k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa klausul kontrak terlebih dahulu; bila tidak tertulis, sajikan kedua hasil beserta selisihnya [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rp10 jt ($r=12\%$, 12 bln) dicicil 4 jt (bln 3) dan 3 jt (bln 8): Merchant's Rp3.720.000,00 vs U.S. Rule Rp3.759.600,00. Latihan: jelaskan sumber selisih Rp39.600,00 [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas hukum kredit konsumen di luar lingkup buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 3C [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pengurangan bunga U.S. Rule dengan akumulasi cicilan Merchant's Rule [S2].</p>
  </details>
  <details>
  <summary><h3>B. Penerapan Merchant's Rule pada pembayaran sebagian</h3></summary>
  <p><strong>Catatan:</strong> Langkah hitung sisa utang akhir di tanggal jatuh tempo $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan Merchant's Rule pada 2–4 cicilan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akumulasi pokok $L(1+rT)$</li>
    <li>Akumulasi tiap cicilan $P_k(1+r(T-t_k))$</li>
    <li>Pengurangan kedua blok</li>
    <li>Basis hari 365/360</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Merchant's Rule mengunci tanggal fokus bunga tunggal pada $t_f = T$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sisa waktu $T-t_k$ tiap cicilan, kalikan $[1+r(T-t_k)]$, lalu kurangkan dari $L(1+rT)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pokok 11,2 jt dikurangi cicilan 1 ($4\times 1{,}09=4{,}36$ jt) dan cicilan 2 ($3\times 1{,}04=3{,}12$ jt) menghasilkan Rp3.720.000,00. Latihan: ubah tenor menjadi 15 bulan [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang sesuai untuk kontrak lebih dari satu tahun [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pembanding langsung bagi Bab 13C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai waktu berjalan $t_k$ alih-alih sisa waktu $T-t_k$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Penerapan U.S. Rule pada tanggal setiap transaksi</h3></summary>
  <p><strong>Catatan:</strong> Pembaruan pokok bertahap dengan pelunasan bunga berjalan dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel U.S. Rule termasuk kasus cicilan lebih kecil dari bunga [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunga berjalan $I_k = B_{k-1}r(t_k-t_{k-1})$</li>
    <li>Pengurangan pokok bila $P_k \ge I_k$</li>
    <li>Penyimpanan bunga tertahan $U_k$ tanpa bunga</li>
    <li>Penyelesaian akhir di $T$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $P_k \ge I_k + U_{k-1}$, maka $B_k = B_{k-1} - (P_k - I_k - U_{k-1})$ dan $U_k = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kolom Pokok ($B$) dan Bunga Tertahan ($U$) baris demi baris [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bulan 3: bunga 0,3 jt, $B_1=6{,}3$ jt; bulan 8: bunga 0,315 jt, $B_2=3{,}615$ jt; bulan 12: saldo akhir Rp3.759.600,00. Latihan: uji bila cicilan bulan 3 hanya Rp200.000 [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Metode *average daily balance* kartu kredit tidak dibahas di sini [S4].</p>
  <h4>Keterkaitan</h4>
  <p>Setara bunga majemuk di tanggal cicilan [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan kekurangan bunga langsung ke pokok berbunga [S2].</p>
  </details>
  <details>
  <summary><h3>D. Dampak pemilihan tanggal fokus terhadap saldo akhir</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih angka rupiah akibat pergeseran $t_f$ pada bunga tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil $t_f=0$ dan $t_f=T$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus diskonto di $t_f=0$</li>
    <li>Perbandingan dengan $t_f=T$</li>
    <li>Pelebaran selisih saat $r$ naik</li>
    <li>Pentingnya kesepakatan awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di $t_f=0$, saldo akhir adalah $X(0) = \left(L - \sum P_k/(1+rt_k)\right)(1+rT) \ne X(T)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $X(0)$ dan $X(T)$ paralel untuk memetakan rentang sengketa [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 13B: $X(T)=Rp3.720.000,00$, sedangkan $X(0)=Rp3.739.374,33$. Latihan: tentukan pihak mana yang diuntungkan bila memilih $t_f=0$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis arbitrase teoretis bunga tunggal di luar bab ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Konfirmasi numerik Bab 3C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selisih $X(0)$ dan $X(T)$ sekadar galat pembulatan [S4].</p>
  </details>
  <details>
  <summary><h3>E. Kriteria kejelasan kontrak untuk menghindari sengketa bunga</h3></summary>
  <p><strong>Catatan:</strong> Empat elemen wajib dalam klausul pinjaman jangka pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun checklist klausul bunga yang bebas tafsir ganda [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rezim bunga (tunggal vs majemuk)</li>
    <li>Basis hitung hari (365/360/30-360)</li>
    <li>Aturan cicilan sebagian</li>
    <li>Tanggal fokus acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi kontrak lengkap bila tupel $(\text{rezim},\, \text{basis hari},\, \text{aturan cicilan},\, t_f)$ ditetapkan tunggal [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai draf perjanjian sebagai ambigu bila satu saja elemen tersebut tidak tertulis [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lengkap: 'Bunga tunggal 12%/thn basis aktual/365; pembayaran sebagian memakai U.S. Rule per tanggal dana efektif.' Latihan: lengkapi klausul faktur tempo 6 bulan [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan nasihat hukum penyusunan akta [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 menuju kekuatan bunga Bab 14 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyepakati bunga tanpa menuliskan basis hari dan aturan cicilan [S4].</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Arus Kas dengan Kekuatan Bunga Berubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat persamaan nilai ke fungsi akumulasi umum $a(t)$ berbasis kekuatan bunga kontinu $\delta_s$ [S3].</p>
  <details>
  <summary><h3>A. Definisi fungsi akumulasi berbasis kekuatan bunga $\delta_s$</h3></summary>
  <p><strong>Catatan:</strong> Hubungan integral $\delta_s$ terhadap fungsi akumulasi $a(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $a(t)=\exp(\int_0^t \delta_s\,ds)$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna laju pertumbuhan seketika $\delta_t$</li>
    <li>Syarat $a(0)=1, a(t)>0$</li>
    <li>Kasus konstan $e^{\delta t}$</li>
    <li>Hubungan $\delta=\ln(1+i)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi akumulasi kontinu adalah $a(t) = \exp\left(\int_0^t \delta_s\,ds\right)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan $\delta_s$ dari $0$ ke $t$ lalu ambil fungsi eksponensialnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\delta_s = 0{,}04+0{,}02s$, diperoleh $a(t)=e^{0{,}04t+0{,}01t^2}$ sehingga $a(3)=1.233678$. Latihan: hitung $a(2)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Model stokastik Vasicek/CIR di luar Buku 09 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi Bab 14B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $a(t)=1+\int_0^t \delta_s\,ds$ tanpa eksponensial [S3].</p>
  </details>
  <details>
  <summary><h3>B. Pemindahan nilai antar dua titik $t_1$ dan $t_2$</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan arus lewat rasio $a(t_2)/a(t_1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\exp(\int_{t_1}^{t_2}\delta_s\,ds)$ untuk maju maupun mundur [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio $a(t_2)/a(t_1)$</li>
    <li>Tanda integral otomatis negatif saat $t_2<t_1$</li>
    <li>Larangan memakai $a(t_2-t_1)$</li>
    <li>Penggunaan di tabel arus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor perpindahan $t_1 \to t_2$ adalah $m(t_1,t_2) = a(t_2)/a(t_1) = \exp\left(\int_{t_1}^{t_2}\delta_s\,ds\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasang $t_1$ sebagai batas bawah dan $t_2$ sebagai batas atas integral [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\delta_s=0{,}04+0{,}02s$, memindahkan Rp10 jt dari $t_1=1$ ke $t_2=3$ memberi $10\,e^{0{,}16}=Rp11.735.108,71$. Latihan: bandingkan dengan $10\,a(2)$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi spline kurva hasil dirujuk ke buku obligasi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Generalisasi Bab 2C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $a(t_2-t_1)$ saat $\delta_s$ bergantung waktu [S1].</p>
  </details>
  <details>
  <summary><h3>C. Persamaan nilai dengan kekuatan bunga sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Memecah integral pada titik pergantian fungsi $\delta_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan nilai bila $\delta_s$ berganti rumus [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi integral di titik sambung $c$</li>
    <li>Kontinuitas $a(c)$</li>
    <li>Penyelesaian pembayaran $X$</li>
    <li>Penggunaan $t_f=0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $t>c$, $a(t)=a(c)\exp(\int_c^t \delta_s\,ds)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $a(t_k)$ di tiap tanggal transaksi lalu terapkan $\sum CF_k/a(t_k)=0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\delta_s=0{,}05$ di $[0,2)$ dan $0{,}08$ di $[2,5]$, maka $a(4)=e^{0{,}26}$; pelunasan Rp10 jt ($t=0$) di $t=4$ ialah Rp12.969.300,87. Latihan: tambah arus Rp5 jt di $t=2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Arus kas kontinu $\int \rho(t)\,dt$ berada di buku anuitas kontinu [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Versi kontinu dari Bab 4D [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor akumulasi awal $a(c)$ saat $t>c$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan terhadap suku bunga efektif konstan setara</h3></summary>
  <p><strong>Catatan:</strong> Mencari $i_{\text{{eq}}}$ yang menyamakan akumulasi pada $[0,T]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{\delta}=\frac{1}{T}\int_0^T \delta_s\,ds$ dan $i_{\text{{eq}}}=e^{\bar{\delta}}-1$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $i_{\text{{eq}}}=[a(T)]^{1/T}-1$</li>
    <li>Ketidaksamaan di titik tengah $(0,T)$</li>
    <li>Hubungan dengan rata-rata waktu $\bar{\delta}$</li>
    <li>Makna imbal hasil nol-kupon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju efektif setara di atas $[0,T]$ ialah $i_{\text{{eq}}} = [a(T)]^{1/T} - 1$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil akar ke-$T$ dari $a(T)$ lalu kurangi $1$; uji apakah nilai di titik tengah ikut berubah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 14A ($T=3, a(3)=e^{0{,}21}$), $i_{\text{eq}}=e^{0{,}07}-1=7.2508\%$, namun di $t=1$, $a(1)=e^{0{,}05} \ne e^{0{,}07}$. Latihan: hitung selisihnya atas Rp10 jt di $t=1$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi kurva *spot/forward* dibahas di Buku 14–16 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas penggunaan suku bunga konstan [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $i_{\text{{eq}}}$ tepat untuk semua tanggal perantara di dalam $(0,T)$ [S3].</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi sifat invariansi tanggal fokus untuk $a(t)$ umum</h3></summary>
  <p><strong>Catatan:</strong> Syarat rasio $a(t_f)/a(t_k)$ sebagai akar invariansi tanggal fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan invariansi bagi sembarang fungsi $a(t)>0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemfaktoran bersama $a(t_f)$</li>
    <li>Bukti konsistensi transitif $m(t_k,t_f')$</li>
    <li>Kontras kegagalan bunga tunggal</li>
    <li>Penerapan pada tabel panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $m(t_k,t_f)=a(t_f)/a(t_k)$ memenuhi transitivitas sehingga akar $\sum CF_k m(t_k,t_f)=0$ invarian terhadap $t_f$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang faktor sebagai $a(t_f)/a(t_k)$ dan tarik $a(t_f)$ keluar penjumlahan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $a(t_f)>0$, persamaan $\sum CF_k/a(t_k)=0$ dan $\sum CF_k[a(t_f)/a(t_k)]=0$ selalu identik akarnya. Latihan: uji dengan fungsi linear $a(t)=1+0{,}1t$ sebagai rasio [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Teori bebas arbitrase menyeluruh dibahas di Buku 25 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup teori Bab 13–14 sebelum restrukturisasi Bab 15 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua fungsi akumulasi termasuk $1+r\Delta t$ otomatis invarian [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Restrukturisasi Utang dan Perpanjangan Jatuh Tempo</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan perpindahan kewajiban dari jadwal kontrak lama ke jadwal kontrak baru di tanggal negosiasi ulang $t_R$ [S4].</p>
  <details>
  <summary><h3>A. Pemodelan kewajiban lama sebelum tanggal perubahan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sejarah lama (kiri $t_R$) dari skema baru (kanan $t_R$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan transaksi lama beserta biaya negosiasi di $t_R$ [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan tanggal potong $t_R$</li>
    <li>Arus historis dengan $i_{\text{lama}}$</li>
    <li>Biaya admin/penalti $F_R$</li>
    <li>Pemisahan dua fase kontrak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanggal $t_R$ membagi garis waktu menjadi fase lama ($t \le t_R$, laju $i_{\text{lama}}$) dan fase baru ($t > t_R$, laju $i_{\text{baru}}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik garis batas vertikal di $t_R$ lalu isi seluruh transaksi aktual di sisi kiri [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pinjaman Rp100 jt ($t=0, i_{\text{lama}}=9\%$), cicilan Rp20 jt ($t=1$) dan Rp15 jt ($t=2$); biaya admin Rp2 jt di $t_R=2$. Latihan: gambar diagram dua fase [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Kolektibilitas kredit perbankan tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Langkah awal Bab 15B [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan suku bunga baru mundur ke transaksi sebelum $t_R$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Penentuan saldo terutang pada tanggal negosiasi ulang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pokok bersih awal $B_R$ untuk kontrak baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $B_R$ retrospektif ditambah biaya/dikurangi potongan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo retrospektif di $t_R$</li>
    <li>Penambahan biaya $F_R$ atau *haircut* $H_R$</li>
    <li>Uji perbandingan sisa lama</li>
    <li>Penguncian $B_R$ di $t'=0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pokok baru ialah $B_R = L(1+i_{\text{lama}})^{t_R} - \sum_{t_k\le t_R} P_k(1+i_{\text{lama}})^{t_R-t_k} + F_R - H_R$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akumulasi pokok dan cicilan lama ke $t_R$ memakai $i_{\text{lama}}$, lalu tambahkan $F_R - H_R$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 15A: saldo sebelum biaya Rp82.010.000,00; ditambah admin Rp2 jt menjadi $B_R=Rp84.010.000,00$. Latihan: hitung jika ada *haircut* 5% [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pajak atas penghapusan utang tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Nilai ruas kiri bagi Bab 15C [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakumulasi cicilan yang jatuh tepat di $t_R$ sekali lagi [S1].</p>
  </details>
  <details>
  <summary><h3>C. Penyusunan skema cicilan tak seragam pasca-restrukturisasi</h3></summary>
  <p><strong>Catatan:</strong> Merancang pembayaran baru sesuai kapasitas pemulihan kas debitur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecahkan skema berasio pada waktu relatif $t'=t-t_R$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skema *step-up*</li>
    <li>Waktu relatif $t'=t-t_R$</li>
    <li>Koefisien rasio pembayaran</li>
    <li>Verifikasi nilai kini sama dengan $B_R$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema baru $\{Q_j\}$ wajib memenuhi $\sum_j Q_j(1+i_{\text{baru}})^{-t_j'} = B_R$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi tanggal ke $t'=t-t_R$, hitung koefisien $X$ pada $i_{\text{baru}}$, lalu pecahkan $X$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i_{\text{baru}}=10\%$, cicilan $X, 1{,}5X, 2X$ di $t'=1,2,3$ memberi $X=Rp23.007.676,95$. Latihan: hitung ketiga nominal cicilannya [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel amortisasi rinci ada pada Buku 10 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8C ke kasus nyata [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $t_R$ sehingga memakai koordinat waktu lama $t$ [S1].</p>
  </details>
  <details>
  <summary><h3>D. Dampak penundaan pembayaran (grace period)</h3></summary>
  <p><strong>Catatan:</strong> Beda antara bunga dikapitalisasi dan bunga dibayar berjalan saat jeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lonjakan pokok $B_R(1+i_{\text{baru}})^g$ selama masa jeda [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapitalisasi bunga penuh</li>
    <li>Pembayaran bunga berjalan saja</li>
    <li>Perbandingan total bayar</li>
    <li>Tekanan arus kas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama masa jeda kapitalisasi $g$, pokok tumbuh menjadi $B_R(1+i_{\text{baru}})^g$ sebelum cicilan pertama dimulai [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan $B_R$ dengan $(1+i_{\text{baru}})^g$ untuk menentukan pokok efektif sesudah masa jeda [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $B_R=Rp84.010.000,00$ dan $i=10\%$, jeda kapitalisasi 1 tahun menaikkan pokok menjadi Rp92.411.000,00. Latihan: bandingkan dengan bayar bunga saja tahun ke-1 [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Program subsidi bunga pemerintah berada di luar lingkup buku [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah kaprah *grace period* = bebas bunga [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pokok tetap $B_R$ setelah masa jeda tanpa pembayaran bunga [S1].</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi kesetaraan nilai kewajiban lama dan baru</h3></summary>
  <p><strong>Catatan:</strong> Audit keadilan matematis kedua jadwal pada tanggal $t_R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan selisih nilai kini tepat sama dengan $F_R - H_R$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $PV_{t_R}$ baru vs sisa lama</li>
    <li>Tambahan nominal akibat tenor panjang</li>
    <li>Ringkasan audit kontrak</li>
    <li>Uji ulang suku bunga acuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Restrukturisasi seimbang bila $PV_{t_R}(\text{baru}) - PV_{t_R}(\text{sisa lama}) = F_R - H_R$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi keduanya pada $t_R$ lalu pastikan selisihnya persis mencerminkan biaya dan potongan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nilai kini skema baru Bab 15C pada $10\%$ tepat Rp84.010.000,00; dikurangi saldo lama Rp82.010.000,00 menyisakan tepat Rp2.000.000,00 ($F_R$). Latihan: uji skema baru pada $i=9\%$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Uji modifikasi liabilitas PSAK 71/IFRS 9 merupakan ranah akuntansi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali dalam Bab 18D [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan total nominal baru dan lama tanpa mendiskonto [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Konseptual dan Jebakan Persamaan Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkodifikasi lima kekeliruan paling sering muncul beserta contoh tandingan terhitung [S1].</p>
  <details>
  <summary><h3>A. Menjumlahkan nilai uang dari tanggal yang berbeda</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan mengabaikan nilai waktu uang saat menjumlahkan nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar galat penjumlahan mentah lintas tanggal [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh tandingan nominal vs $PV_0$</li>
    <li>Pertumbuhan eksponensial galat</li>
    <li>Uji kesamaan indeks tanggal</li>
    <li>Pengecualian $i=0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $i>0$ dan $t_1<t_2$ ($CF_2>0$), selalu berlaku $CF_1+CF_2 > CF_1+CF_2(1+i)^{-(t_2-t_1)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan semua suku bertanggal $t_f$ sama sebelum menuliskan tanda $+$ [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rp20 jt ($t=0$) + Rp20 jt ($t=5$) pada $i=10\%$ bernilai kini Rp32.418.426,46, bukan Rp40 jt (galat Rp7.581.573,54). Latihan: uji di $i=4\%$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Inflasi makroekonomi tidak dimodelkan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Meneguhkan aksioma Bab 2A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kontrak dari total nominal terbesar tanpa diskonto [S1].</p>
  </details>
  <details>
  <summary><h3>B. Ketidaksesuaian satuan waktu antara $t$ dan suku bunga $i$</h3></summary>
  <p><strong>Catatan:</strong> Mencampur bunga tahunan dengan eksponen bulan atau nominal dengan efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi pasangan satuan sebelum pemangkatan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan wajib tahun-tahun / bulan-bulan</li>
    <li>Bahaya membagi efektif dengan 12</li>
    <li>Header tabel berlabel satuan</li>
    <li>Contoh perbedaan ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $(1+i_{\text{eff}})^{t_{\text{thn}}}$ atau $(1+i^{(m)}/m)^{m t_{\text{thn}}}$, bukan $(1+i_{\text{thn}})^{t_{\text{bln}}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan eksplisit di sebelah setiap angka sebelum menghitung [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rp10 jt selama 6 bln pada $i=12\%$ efektif/thn: benar Rp10.583.005,24; salah pakai $t=6$ menjadi Rp19.738.226,85. Latihan: hitung bila $i^{(12)}=12\%$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi lintas pasar uang didalami di Cabang 01 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga presisi Bab 1D dan 5D [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi suku bunga efektif tahunan dengan 12 untuk mendapatkan laju bulanan [S2].</p>
  </details>
  <details>
  <summary><h3>C. Salah membalik arah tanda arus masuk dan keluar</h3></summary>
  <p><strong>Catatan:</strong> Dampak fatal saat kedua arah arus diberi tanda sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala tanda terbalik pada hasil akhir [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan akar $i$ bila semua arus bertanda sama</li>
    <li>Aturan satu sudut pandang</li>
    <li>Dampak ganda $2\times$ nilai arus</li>
    <li>Uji kasar tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika semua $CF_k$ bertanda sama, $\sum CF_k m(t_k, t_f)=0$ tak memiliki solusi riil [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu kalimat sudut pandang di awal soal lalu cocokkan setiap panah [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pinjam $+10$ jt ($t=0$), bayar $-6$ jt ($t=1$), $-6$ jt ($t=2$) memberi $i\approx 13{,}07\%$; menulis $+6$ membuat persamaan tak terpecahkan. Latihan: cek $PV_0$ pada $13{,}07\%$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembukuan berpasangan akuntansi di luar bab ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan tes bagi-2 Bab 12E [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada biaya admin di tengah jadwal [S3].</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan perubahan tanggal fokus pada bunga tunggal</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan memindahkan aturan invariansi majemuk ke bunga tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji sifat transitivitas sebelum menggeser $t_f$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar rezim invarian vs peka</li>
    <li>Uji transitivitas $m(t_1,t_3)=m(t_1,t_2)m(t_2,t_3)$</li>
    <li>Kasus selisih kecil menipu</li>
    <li>Pengingat cantum $t_f$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Invariansi $t_f$ hanya sah apabila $m(t_1,t_3) = m(t_1,t_2)m(t_2,t_3)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu langkah perkalian faktor sebelum bebas memindahkan $t_f$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bunga tunggal $10\%$, $1{,}1\times 1{,}1=1{,}21 \ne 1{,}20$; ini membuktikan ketidaktransitifan. Latihan: uji pada bunga majemuk [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian komersial sudah diulas di Bab 13 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman Bab 3C, 13D, dan 14E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap bunga tunggal invarian asal kedua ruas memakai tanggal yang sama [S2].</p>
  </details>
  <details>
  <summary><h3>E. Pembulatan terlalu dini pada faktor diskonto dan akumulasi</h3></summary>
  <p><strong>Catatan:</strong> Akumulasi galat ketika faktor dibulatkan ke dua desimal di awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga minimal 6 desimal di langkah antara [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak galat pada nominal besar</li>
    <li>Aturan simpan 6–8 desimal</li>
    <li>Rusaknya rekonsiliasi saldo</li>
    <li>Pembulatan hanya di hasil akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pembulatan $|\Delta v| \le \varepsilon$ merambat sebesar $|CF_k|\cdot\varepsilon$ tiap suku [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan memori penuh kalkulator; bulatkan hanya angka rupiah akhir [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rp500 jt di $t=5$ ($i=8\%$): eksak Rp340.291.598,52; membulatkan $v=0{,}93$ memberi Rp347.844.184,65 (meleset Rp7.552.586,13). Latihan: uji $0{,}926$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Representasi *floating-point* komputer berada di ilmu komputer [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Standar kerapian Bab 17–18 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan suku bunga efektif antara ke dua desimal untuk tenor 10 tahun [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Kepekaan Persamaan Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ukuran perubahan lokal nilai kini dan pembayaran pengganti sebagai jembatan sebelum durasi dan konveksitas Buku 24 [S1].</p>
  <details>
  <summary><h3>A. Kepekaan nilai kini terhadap perubahan suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Turunan pertama $dPV/di$ untuk melihat dampak kenaikan bunga kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $PV'(i) = -\sum t_k CF_k (1+i)^{-(t_k+1)}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti tanda negatif $PV'(i)<0$</li>
    <li>Bobot arus jauh lebih sensitif</li>
    <li>Taksiran $\Delta PV \approx PV'(i)\Delta i$</li>
    <li>Batas dibanding durasi Buku 24</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan pertama ialah $\frac{dPV_0}{di} = -\sum_{k=1}^m t_k CF_k (1+i)^{-(t_k+1)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan setiap $PV_k$ dengan $-t_k/(1+i)$, jumlahkan, lalu kalikan $\Delta i$ desimal [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Arus 10 jt ($t=1$), 15 jt ($t=3$), 20 jt ($t=5$) di $i=8\%$: $PV'=Rp-104.666.694,27$. Untuk $\Delta i=+0{,}01$, linear memberi Rp-1.046.666,94 vs eksak Rp-1.022.714,96. Latihan: hitung galatnya [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Durasi/konveksitas penuh ada di Buku 24 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5A dan turunan dasar [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $\Delta i=1$ alih-alih $0{,}01$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Kepekaan saldo terhadap pergeseran tanggal satu pembayaran</h3></summary>
  <p><strong>Catatan:</strong> Dampak menunda satu arus tertentu sebesar $\Delta t_k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan parsial $\partial PV_0/\partial t_k = -\delta\, PV_k$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus turunan terhadap $t_k$</li>
    <li>Proporsionalitas ke $PV_k$</li>
    <li>Biaya tunda 3 bulan</li>
    <li>Identifikasi arus paling peka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $\delta=\ln(1+i)$, berlaku $\frac{\partial PV_0}{\partial t_k} = -\delta\, PV_k$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan $PV_k$ arus yang digeser dengan $-\delta \Delta t_k$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menunda arus Rp20 jt ($t=5$, $i=8\%$) 0,25 thn menurunkan $PV_0$ sekitar Rp261.891,96 (eksak Rp259.388,60). Latihan: uji pada arus $t=1$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Denda keterlambatan tetap harian tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6C secara analitis [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tunda 3 bulan berdampak sama tanpa memperhatikan besar $PV_k$ [S3].</p>
  </details>
  <details>
  <summary><h3>C. Kepekaan pembayaran pengganti $X$ terhadap biaya modal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan naiknya $i$ justru menurunkan pembayaran pengganti $X$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca tanda $dX/di$ dari posisi $t_x$ terhadap utang lama [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$t_x$ di kanan pusat waktu: $X$ naik</li>
    <li>$t_x$ di kiri pusat waktu: $X$ turun</li>
    <li>Titik netral lokal</li>
    <li>Konfirmasi dua titik bunga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan $X(i)=\sum D_k(1+i)^{t_x-t_k}$ adalah $\frac{dX}{di}=\sum (t_x-t_k)D_k(1+i)^{t_x-t_k-1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selisih bertanda $t_x-t_k$ atau bandingkan $X(i+0{,}01)$ terhadap $X(i)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 8A ($t_x=3$), kenaikan $i$ dari $8\%$ ke $9\%$ justru menurunkan $X$ dari Rp43.810.776,41 ke Rp43.714.599,87. Latihan: uji saat $t_x=5$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Imunisasi aset-liabilitas ada di Buku 24 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7 dan Bab 8 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan suku bunga selalu menaikkan $X$ di tanggal mana pun [S2].</p>
  </details>
  <details>
  <summary><h3>D. Penaksiran perubahan lokal dengan pendekatan linear</h3></summary>
  <p><strong>Catatan:</strong> Diferensial total perubahan simultan suku bunga dan nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung estimasi cepat gabungan $\Delta PV$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus diferensial total</li>
    <li>Kepekaan nominal $v^{t_k}$</li>
    <li>Kegunaan saat negosiasi cepat</li>
    <li>Perbandingan dengan nilai eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pergeseran kecil, $\Delta PV \approx PV'(i)\Delta i + v^{t_k}\Delta CF_k$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kontribusi perubahan bunga dan perubahan nominal secara terpisah [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $i$ naik $0{,}5\%$ sekaligus arus $t=3$ naik Rp1 jt pada Bab 17A: taksiran $\Delta PV \approx Rp270.498,77$. Latihan: bandingkan dengan hitung eksak [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Suku turunan silang orde dua diabaikan untuk perubahan kecil [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Perangkat cepat bagi Bab 18 [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aproksimasi linear untuk lonjakan bunga $+10\%$ [S1].</p>
  </details>
  <details>
  <summary><h3>E. Batas validitas aproksimasi saat pergeseran besar</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kurva konveks $PV(i)$ membuat taksiran garis singgung selalu lebih rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas aman $|\Delta i| \le 1\%$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$PV''(i) > 0$ untuk semua $CF_k > 0$</li>
    <li>Garis singgung di bawah kurva</li>
    <li>Perbandingan galat untuk $\Delta i$ besar</li>
    <li>Kapan wajib hitung eksak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $PV''(i)>0$, taksiran linear $PV(i)+PV'(i)\Delta i$ selalu $\le PV(i+\Delta i)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan perhitungan eksak setiap kali $|\Delta i|>1\%$ atau tenor panjang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 17A ($8\%\to 9\%$), selisih konveksitas sebesar Rp23.951,98 (taksiran linear terlalu rendah). Latihan: uji untuk $8\%\to 13\%$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Lindung nilai berbasis konveksitas dibahas di Buku 24 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16–17 menuju sintesis Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat garis singgung simetris pada kenaikan dan penurunan bunga besar [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu dan Sintesis Pemodelan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh teknik Buku 09 pada empat kasus utuh serta satu daftar periksa akhir [S4].</p>
  <details>
  <summary><h3>A. Kasus kas usaha musiman dengan pendapatan tidak seragam</h3></summary>
  <p><strong>Catatan:</strong> Menilai arus kas musiman kuartalan pada suku bunga nominal $i^{(4)}=8\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $PV_0$ dan saldo berjalan empat kuartal [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendapatan kuartalan berubah (30, 80, 25, 60 jt)</li>
    <li>Konversi $j=2\%$/kuartal</li>
    <li>Gabungan dengan beban tetap</li>
    <li>Audit saldo berjalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $j=i^{(4)}/4$, $PV_0 = \sum_{q=1}^4 CF_q (1+j)^{-q}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah ke laju kuartalan, buat tabel 4 baris, jumlahkan nilai kini, lalu cek saldo akhir [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pendapatan 30, 80, 25, 60 jt pada $j=2\%$ bernilai kini Rp185.294.051,13. Latihan: kurangi beban tetap Rp40 jt/kuartal dan cek sisa di $t=0$ serta $t=4$ [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Peramalan statistik ARIMA berada di cabang statistika [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1B, 5D, 6E, dan 12A–C [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan Rp195 jt dibagi 4 menjadi anuitas tetap [S4].</p>
  </details>
  <details>
  <summary><h3>B. Kasus dana pendidikan multi-jenjang dengan biaya berubah</h3></summary>
  <p><strong>Catatan:</strong> Mencari setoran penutup $X$ di $t=2$ dengan saldo awal tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merakit persamaan nilai multi-arus dan menguji kepekaan bunga [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya di $t=3, 5, 7$</li>
    <li>Saldo awal $B_0$ di $t=0$</li>
    <li>Setoran tunggal $X$ di $t=2$</li>
    <li>Uji turun bunga $-1\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan nilai di $t_f$: $B_0(1+i)^{t_f} + X(1+i)^{t_f-t_X} = \sum E_k(1+i)^{t_f-t_k}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $t_f=2$, pisahkan $B_0$ dan seluruh biaya, pecahkan $X$, lalu uji ulang di $t_f=0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $B_0=20$ jt ($i=7\%$) dan biaya 30 ($t=3$), 45 ($t=5$), 50 ($t=7$) jt, setoran $X$ di $t=2$ ialah Rp77.522.096,61. Latihan: hitung jika $i=6\%$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Alokasi aset investasi portofolio berada di luar buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 9C dan Bab 17A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengakumulasi $B_0$ dari $t=0$ ke $t=2$ saat memakai $t_f=2$ [S3].</p>
  </details>
  <details>
  <summary><h3>C. Kasus penyelesaian sengketa faktur dan diskon bertahap</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan klaim pelunasan faktur di bawah tiga rezim bunga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel pembanding objektif bagi kedua pihak [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktur Rp60 jt tempo 9 bln</li>
    <li>Dua cicilan sebagian (bln 3 & 6)</li>
    <li>Tiga angka: MR, US, majemuk</li>
    <li>Klausul pencegahan sengketa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan mencakup $(B_T^{\text{MR}},\, B_T^{\text{US}},\, B_T^{\text{maj}})$ pada laju acuan sama [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan prosedur Bab 13B, 13C, dan Bab 6 terpisah tanpa mencampur rumus [S4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Faktur Rp60 jt ($r=12\%$), cicilan 25 jt (bln 3) dan 20 jt (bln 6), tempo 9 bln: Merchant's Rule = $65{,}4 - 26{,}5 - 20{,}6 = 18{,}3$ jt. Latihan: hitung U.S. Rule dan majemuk $j=1\%$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan opini hukum atas keabsahan bukti bayar [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan penuh Bab 13A–E [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan hasil MR dan US tanpa dasar kontrak [S2].</p>
  </details>
  <details>
  <summary><h3>D. Kasus konsolidasi tiga fasilitas kredit dengan tanggal berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tiga utang menjadi DP 40% di $t=2$ dan sisa di $t=4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai konsolidasi $K_c$ dan memverifikasi $PV_0$ lama sama dengan baru [S4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Utang 12 ($t=0$), 20 ($t=1$), 15 ($t=3$) jt</li>
    <li>Tanggal konsolidasi $t_c=2$</li>
    <li>DP 40% dan sisa $Y$ di $t=4$</li>
    <li>Uji rekonsiliasi penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai konsolidasi $K_c = \sum D_k(1+i)^{t_c-t_k}$; sisa di $t_Y$ ialah $Y = 0{,}6 K_c (1+i)^{t_Y-t_c}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $K_c$ di $t_c=2$, ambil 40% sebagai DP, akumulasi 60% ke $t=4$, lalu uji $PV_0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i=9\%$, $K_c=Rp49.818.667,89$, DP=Rp19.927.467,16, dan sisa di $t=4$ sebesar $Y=Rp35.513.735,59$. Latihan: cek $PV_0$ lama = $PV_0$ baru [S4].</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya notaris/provisi dikecualikan kecuali dimasukkan sebagai arus terpisah [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 8A, 8B, 12D, dan 15E [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sisa $Y=0{,}6K_c$ tanpa menambahkan bunga 2 tahun [S4].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir penyusunan dan audit persamaan nilai</h3></summary>
  <p><strong>Catatan:</strong> Tujuh titik kendali mutu sebelum hasil dilaporkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit seluruh alur pemodelan persamaan nilai secara mandiri [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1–2: kelengkapan data, satuan seragam, tanda</li>
    <li>Cek 3–4: rezim bunga dan ketepatan eksponen</li>
    <li>Cek 5–6: presisi $\ge 6$ desimal dan pagar kewajaran</li>
    <li>Cek 7: uji silang di tanggal fokus kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model lulus audit bila residu $|\varepsilon(t_f)| < Rp1$ dan lolos uji silang $t_f' \ne t_f$ pada rezim invarian [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang ketujuh cek berurutan; tahan laporan bila ada selisih tak terjelaskan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketujuh cek pada Bab 18D: tanggal 0–4 urut, satuan tahun efektif, sudut pandang debitur, majemuk invarian, faktor 6 desimal, $K_c$ wajar dekat 47 jt, serta residu $PV_0 < Rp0{,}01$. Latihan: terapkan pada Bab 18B [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 09; topik berikutnya berlanjut ke amortisasi (Buku 10–13) dan obligasi/yield (Buku 14–16) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis operasional seluruh Bab 1–18 Buku 09 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyerahkan hasil tanpa satu kali pun uji substitusi balik [S3].</p>
  </details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>

<ul>
  <li><strong>[S1]</strong> Kellison, S. G. (2008). <em>The Theory of Interest</em> (ed. ke-3). McGraw-Hill / Irwin. ISBN: 978-0-073-38244-9. (Persamaan nilai, tanggal fokus, waktu ekivalen, dan invariansi bunga majemuk.)</li>
  <li><strong>[S2]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (ed. ke-7). ACTEX Learning. ISBN: 978-1-63588-221-6. (Pengukuran bunga, arus tak seragam, Merchant's Rule, U.S. Rule, dan restrukturisasi pinjaman.)</li>
  <li><strong>[S3]</strong> Vaaler, L. J. F., Harper, S. K., &amp; Daniel, J. W. (2019). <em>Mathematical Interest Theory</em> (ed. ke-3). Providence, RI: MAA Press / American Mathematical Society. ISBN: 978-1-4704-4393-1. (Bab 2 persamaan nilai, fungsi akumulasi, dan kekuatan bunga berubah.)</li>
  <li><strong>[S4]</strong> Brown, R., &amp; Kopp, S. (2021). <em>Mathematics of Finance</em>. McGraw-Hill Ryerson. ISBN: 978-1-260-32693-2. (Pemodelan persamaan nilai, konversi hari, pencarian waktu/bunga tak diketahui, dan tabel rekonsiliasi.)</li>
</ul>
