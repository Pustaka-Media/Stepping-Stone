<h1>Studi Kasus Pemodelan Lintas Bidang</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Buku 08 membahas penerapan studi kasus pemodelan lintas bidang (logistik, persediaan, antrean kesehatan, alokasi air, perutean sampah, perawatan mesin, penetapan tarif, populasi hama, dan integrasi kota kecil); klasifikasi model menjadi milik Buku 01, sedangkan teknik validasi mendalam menjadi milik Buku 07.</p>

<p><strong>Pustaka Rujukan Utama:</strong> Giordano, Fox, & Horton (2014); Meerschaert (2013); Dym (2004); Albright & Fox (2019).</p>

<details>
<summary><h2>Bab 1: Pola studi kasus lintas bidang</h2></summary>

<p><strong>Catatan:</strong> Merangkum kerangka umum membedah studi kasus nyata dari perumusan masalah hingga rekomendasi keputusan lintas sektor.</p>

  <details>
  <summary><h3>A. Anatomi studi kasus pemodelan</h3></summary>

  <p><strong>Catatan:</strong> Kerangka lima tahap menata masalah, data, formulasi, penyelesaian, dan interpretasi secara konsisten pada kasus lintas bidang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali lima tahap baku dalam setiap studi kasus pemodelan terapan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merumuskan tujuan keputusan dan pemangku kepentingan.</li>
    <li>Mengidentifikasi variabel keputusan, parameter, dan kendala.</li>
    <li>Memilih keluarga model paling tepat.</li>
    <li>Menjalankan perhitungan dan memverifikasi kewajaran hasil.</li>
    <li>Menyampaikan rekomendasi yang dapat dieksekusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus studi kasus menghubungkan masalah dunia nyata dengan struktur matematis lalu mengembalikannya menjadi tindakan operasional (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola 5 tahap: Masalah -> Asumsi & Data -> Formulasi Model -> Uji & Interpretasi -> Rekomendasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada seluruh kasus Buku 08 (logistik, kesehatan, air, transportasi, pertanian), kerangka lima tahap ini dipakai seragam. Latihan: Terapkan lima tahap pada kasus irigasi dengan pasokan 800 ribu m³ dan tentukan keluaran yang harus dicatat pada setiap tahap.</p>

  <h4>Batas Cakupan</h4>
  <p>Kerangka ini mengatur alur studi kasus, bukan rumus khusus optimasi, antrean, atau persediaan yang dibahas pada bab lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta navigasi bagi seluruh studi kasus Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis rumus sebelum memperjelas keputusan apa yang ingin dijawab.</p>

  </details>

  <details>
  <summary><h3>B. Memetakan bidang ke tipe model</h3></summary>

  <p><strong>Catatan:</strong> Struktur keputusan, kendala, dan ketidakpastian menentukan pilihan antara optimasi, antrean, persediaan, dinamika populasi, dan penetapan harga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kelas model (optimasi, antrean, persediaan, dinamika populasi, penetapan harga) sesuai struktur masalah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan masalah deterministik vs stokastik.</li>
    <li>Mengenali tujuan maksimasi laba, minimasi biaya, atau minimasi waktu tunggu.</li>
    <li>Menghindari memaksakan satu model favorit ke semua jenis masalah.</li>
    <li>Mencatat alasan pemilihan model utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan model yang tepat sangat ditentukan oleh apakah keputusan bersifat alokasi statis, dinamika waktu, atau layanan acak (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peta cepat: stok -> EOQ; antrean -> M/M/1; jadwal/alokasi -> program linear; populasi -> logistik; tarif -> optimasi kuadratik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Masalah antrean klinik (Bab 4) membutuhkan model M/M/1, bukan rata-rata statis yang mengabaikan variabilitas kedatangan pasien. Latihan: Klinik menerima 12 pasien per jam dan melayani 15 pasien per jam; tentukan kelas model yang tepat dan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan kelas model tidak mencakup penyelesaian numerik M/M/1, yang dipaparkan khusus pada Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar latihan pemilihan model utama pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan deterministik rata-rata untuk masalah kemacetan antrean acak.</p>

  </details>

  <details>
  <summary><h3>C. Menyusun asumsi eksplisit lintas sektor</h3></summary>

  <p><strong>Catatan:</strong> Asumsi permintaan konstan menyederhanakan EOQ, tetapi mengabaikan lonjakan musiman yang dapat mengubah kebutuhan stok pengaman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan asumsi penyederhanaan secara jujur beserta dampaknya terhadap hasil model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan asumsi teknis (misal linearitas) dari asumsi operasional (misal jam buka tetap).</li>
    <li>Menandai asumsi mana yang paling rentan dilanggar di lapangan.</li>
    <li>Mengaitkan setiap asumsi dengan rencana pengecekan kewajaran.</li>
    <li>Menghindari menyembunyikan asumsi di balik istilah rumit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asumsi eksplisit memudahkan pembaca menilai kapan solusi studi kasus masih relevan dan kapan harus dimodifikasi (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format catatan: Asumsi | Alasan Dipakai | Risiko Jika Melenceng.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus EOQ apotek (Bab 3), permintaan diasumsikan konstan sepanjang tahun; lonjakan musiman menuntut stok pengaman tambahan. Latihan: Apotek memakai asumsi permintaan 1.200 unit per tahun, tetapi permintaan naik 20% selama dua bulan; jelaskan dampak asumsi terhadap stok.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada pencatatan asumsi dan dampaknya, bukan perhitungan EOQ atau ROP pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan disiplin batas domain yang dibahas di Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil hitungan seolah bebas asumsi penyederhanaan.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga konsistensi satuan dan skala</h3></summary>

  <p><strong>Catatan:</strong> Penyelarasan satuan waktu dan biaya mencegah kesalahan skala ketika data permintaan dimasukkan ke perhitungan model.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh data masukan pada kasus lintas bidang memakai satuan waktu, uang, dan kapasitas yang seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengonversi seluruh laju ke basis waktu yang sama (per jam, per hari, atau per tahun).</li>
    <li>Mencocokkan mata uang dan skala ribuan/jutaan.</li>
    <li>Memeriksa dimensi setiap suku kendala dan fungsi tujuan.</li>
    <li>Mencatat faktor konversi di awal lembar kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan satuan adalah penyebab kegagalan paling umum ketika tim menggabungkan data dari dua departemen berbeda (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek baku: laju kedatangan pasien (pasien/jam) harus satu basis dengan laju layanan dokter (pasien/jam).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika permintaan obat 100 kotak/bulan sementara biaya simpan dicatat per tahun, permintaan wajib dikalikan 12 menjadi 1.200 kotak/tahun sebelum masuk EOQ. Latihan: Permintaan obat 100 kotak per bulan dan biaya simpan Rp10.000 per kotak per tahun; ubah permintaan ke skala tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi satuan tidak menentukan kuantitas pesan optimal, yang menjadi fokus subbab EOQ.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan prinsip analisis dimensi dari Buku 07 ke kasus nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan permintaan bulanan ke rumus EOQ dengan biaya simpan tahunan.</p>

  </details>

  <details>
  <summary><h3>E. Standar pelaporan rekomendasi</h3></summary>

  <p><strong>Catatan:</strong> Rekomendasi operasional perlu menyebut keputusan, ukuran kinerja, biaya, dan kondisi yang dapat mengubah pelaksanaannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan format simpulan ringkas yang dapat langsung dipakai pengambil keputusan non-teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebutkan angka tindakan utama (berapa unit, berapa truk, berapa tarif).</li>
    <li>Menampilkan perkiraan dampak biaya atau waktu.</li>
    <li>Mencantumkan syarat batas dan risiko utama.</li>
    <li>Menyertakan langkah tindak lanjut operasional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus berhasil apabila rekomendasi teknis diterjemahkan menjadi keputusan jernih dalam bahasa pemangku kepentingan (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format 4 baris: Rekomendasi | Dampak Utama | Asumsi Kunci | Pengaman Risiko.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi apotek: pesan 190 unit per kali pesan (sekitar 6 kali/tahun) dengan biaya persediaan total terendah sekitar Rp1.897.367/tahun. Latihan: Apotek mencatat EOQ 190 unit, enam pemesanan per tahun, dan biaya Rp1.897.367; susun simpulan untuk kepala apotek.</p>

  <h4>Batas Cakupan</h4>
  <p>Format pelaporan tidak menggantikan analisis sensitivitas maupun penetapan kebijakan stok terperinci pada bab kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan format komunikasi resmi yang diperdalam pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup kajian kasus hanya dengan angka variabel x dan y tanpa arti operasional.</p>

  </details>

  <details>
  <summary><h3>F. Peta keterkaitan antar delapan kasus</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan struktur matematis menghubungkan keseimbangan biaya pada penjadwalan mesin dengan keputusan EOQ apotek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kesamaan struktur matematis di seluruh studi kasus lintas bidang Buku 08.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengelompokkan kasus berdasarkan tipe keputusan (optimasi, antrean, persediaan, tarif, dinamika).</li>
    <li>Menandai kasus yang saling terhubung pada skala kota.</li>
    <li>Memilih dua kasus acuan utama sebagai pembanding.</li>
    <li>Menyiapkan lembar catatan lintas kasus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta keterkaitan membantu pembaca mengenali pola pemodelan ulang tanpa menghafal rumus terpisah (Giordano et al., 2014; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat klaster: alokasi (Bab 2, 5, 6), keseimbangan biaya (Bab 3, 7), kapasitas & tarif (Bab 4, 8), dinamika (Bab 9).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan peta ini, pembaca segera melihat bahwa jadwal perawatan mesin dan EOQ apotek memakai logika keseimbangan biaya yang serupa. Latihan: Penjadwalan perawatan menyeimbangkan biaya berhenti Rp2 juta dan biaya perawatan Rp500 ribu; tunjukkan kesamaannya dengan logika EOQ.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta ini membandingkan struktur masalah, bukan menyatukan parameter atau solusi dari bidang yang berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar visual sebelum masuk studi kasus pertama Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari kedelapan kasus sebagai topik terpisah tanpa melihat kesamaan strukturnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kasus penjadwalan angkutan barang</h2></summary>

<p><strong>Catatan:</strong> Memodelkan alokasi pengiriman barang dari gudang ke beberapa titik tujuan agar total biaya angkutan minimum tanpa melanggar kapasitas armada.</p>

  <details>
  <summary><h3>A. Deskripsi operasi dan batas armada</h3></summary>

  <p><strong>Catatan:</strong> Keseimbangan pasokan dan permintaan menentukan kelayakan jadwal sebelum jarak dan biaya pengiriman dioptimalkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi permintaan tiap toko, kapasitas truk, dan jarak tempuh pada masalah penjadwalan harian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat volume muatan wajib setiap rute tujuan.</li>
    <li>Memeriksa total kapasitas truk terhadap total permintaan.</li>
    <li>Mengidentifikasi jendela waktu pengiriman.</li>
    <li>Menentukan satuan muatan seragam (ton atau palet).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model penjadwalan dan transportasi meminimalkan total biaya pemindahan barang dengan memenuhi kendala pasokan dan permintaan (Albright & Fox, 2019; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat kelayakan dasar: total kapasitas armada &ge; total muatan harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua gudang memasok 30 ton dan 40 ton (total 70 ton) ke tiga toko dengan kebutuhan 20, 25, dan 25 ton (total 70 ton), sehingga pasokan seimbang. Latihan: Dua gudang memiliki 30 dan 40 ton, sedangkan tiga toko meminta 20, 25, dan 25 ton; periksa keseimbangan total.</p>

  <h4>Batas Cakupan</h4>
  <p>Deskripsi operasi belum menetapkan rute optimal atau biaya, yang dibahas pada subbab formulasi dan optimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengenalkan kasus logistik dasar yang kelak dipadukan pada terminal barang Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan optimasi padahal total permintaan melebihi total kapasitas truk.</p>

  </details>

  <details>
  <summary><h3>B. Variabel keputusan dan biaya pengiriman</h3></summary>

  <p><strong>Catatan:</strong> Variabel x_ij menyatakan tonase dari gudang i ke toko j, sedangkan fungsi tujuan menjumlahkan seluruh biaya distribusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan variabel jumlah muatan x_ij dan fungsi tujuan minimasi total biaya distribusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan x_ij sebagai tonase dari gudang i ke toko j.</li>
    <li>Menetapkan biaya per ton c_ij berdasarkan jarak dan bahan bakar.</li>
    <li>Menulis fungsi tujuan Z = jumlah(c_ij * x_ij).</li>
    <li>Menambahkan syarat non-negativitas x_ij &ge; 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi biaya linear memungkinkan perbandingan langsung antar kombinasi jalur distribusi (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Z = sum_i sum_j c_ij * x_ij, tunduk pada x_ij &ge; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya gudang A ke toko 1 adalah Rp120.000/ton dan mengirim 20 ton, kontribusi biayanya Rp2.400.000. Latihan: Gudang A mengirim 20 ton ke toko 1 dengan tarif Rp120.000 per ton; hitung biaya pengiriman tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Perumusan biaya tidak membahas kapasitas armada atau pembuktian keoptimalan jadwal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka alokasi dasar sebelum kasus rute sampah Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan batas bawah x_ij &ge; 0 sehingga solusi menghasilkan pengiriman negatif.</p>

  </details>

  <details>
  <summary><h3>C. Kendala pasokan, permintaan, dan kelayakan</h3></summary>

  <p><strong>Catatan:</strong> Kendala keseimbangan membatasi total muatan keluar gudang dan memastikan setiap toko menerima jumlah yang diminta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis persamaan keseimbangan gudang serta pemenuhan permintaan setiap toko.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala kapasitas tiap gudang: jumlah pengiriman keluar &le; pasokan.</li>
    <li>Kendala pemenuhan tiap toko: jumlah kiriman masuk &ge; kebutuhan.</li>
    <li>Memeriksa apakah ada jalur terlarang bagi truk besar.</li>
    <li>Mengecek apakah solusi dasar layak secara operasional.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kendala keseimbangan menjamin tidak ada gudang mengirim lebih dari stoknya dan tidak ada toko kekurangan barang (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>sum_j x_ij &le; S_i untuk setiap gudang i; sum_i x_ij &ge; D_j untuk setiap toko j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk toko 2 yang butuh 25 ton, x_A2 + x_B2 = 25 memastikan pasokan tepat memenuhi pesanan. Latihan: Toko 2 meminta 25 ton dan menerima 10 ton dari gudang A; tentukan muatan yang harus dikirim gudang B.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendala ini mengasumsikan pasokan dapat dibagi tanpa batasan rute tambahan atau jadwal waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan struktur kendala yang serupa dengan alokasi air Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur kendala gudang dan kendala toko dengan tanda ketidaksamaan terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan jadwal heuristik vs optimal</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan biaya heuristik dan optimal mengukur penghematan yang diperoleh dari pemodelan distribusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rencana pengiriman berbasis kebiasaan (heuristik) dengan solusi model optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung biaya rencana lama yang mengirim dari gudang terdekat secara manual.</li>
    <li>Menghitung biaya rencana optimal hasil pemecahan terstruktur.</li>
    <li>Menghitung selisih penghematan biaya per hari dan per tahun.</li>
    <li>Mengevaluasi kemudahan eksekusi bagi sopir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tolok ukur baseline membuktikan nilai ekonomis nyata dari penerapan pemodelan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan (%) = (Biaya_baseline - Biaya_optimal) / Biaya_baseline * 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rencana manual menghabiskan Rp9.600.000/hari dan solusi optimal Rp8.400.000/hari, model menghemat Rp1.200.000/hari (12,5%). Latihan: Jadwal manual berbiaya Rp9.600.000 per hari, sedangkan solusi model Rp8.400.000; hitung penghematan harian dalam rupiah.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan biaya tidak mengukur dampak kemacetan atau keterlambatan yang dibahas pada subbab risiko.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis dampak keputusan pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan biaya optimal tanpa membandingkannya dengan biaya praktik saat ini.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi jadwal dan risiko keterlambatan</h3></summary>

  <p><strong>Catatan:</strong> Jadwal terpilih perlu menyertakan cadangan kapasitas untuk menghadapi pesanan mendadak, kemacetan, dan kenaikan konsumsi bahan bakar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum jadwal angkutan terpilih lengkap dengan catatan risiko kemacetan dan bahan bakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyajikan tabel matriks pengiriman ringkas gudang ke toko.</li>
    <li>Menandai jalur paling padat yang rawan terlambat.</li>
    <li>Menyiapkan rencana cadangan bila satu truk mogok.</li>
    <li>Menentukan kapan jadwal perlu dievaluasi ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal optimal di atas kertas wajib dilengkapi buffer operasional agar tahan gangguan lapangan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan buffer waktu 15% pada rute dengan kepadatan tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi mengunci pembagian muatan harian antar dua gudang sekaligus menjaga cadangan kapasitas 10% untuk pesanan mendadak. Latihan: Armada berkapasitas 70 ton menyediakan cadangan 10%; hitung kapasitas yang dapat dijadwalkan untuk pengiriman rutin.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi risiko tidak menghitung ulang solusi optimasi ketika terjadi gangguan nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kasus angkutan ke penggabungan model Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci seluruh kapasitas truk 100% tanpa ruang bagi gangguan lalu lintas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kasus persediaan apotek</h2></summary>

<p><strong>Catatan:</strong> Menentukan jumlah pemesanan obat optimal menggunakan model Economic Order Quantity (EOQ) agar total biaya pesan dan simpan minimum.</p>

  <details>
  <summary><h3>A. Karakteristik permintaan dan biaya apotek</h3></summary>

  <p><strong>Catatan:</strong> Parameter D, S, dan H merangkum permintaan tahunan, biaya pemesanan, serta biaya penyimpanan obat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi permintaan tahunan D, biaya pesan S, dan biaya simpan H untuk satu jenis obat utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan seluruh laju permintaan dan biaya simpan dalam satuan tahunan.</li>
    <li>Menghitung komponen biaya simpan (modal tertahan, ruang dingin, risiko kedaluwarsa).</li>
    <li>Mencatat waktu tunggu pengiriman pemasok (lead time).</li>
    <li>Memastikan obat tidak bersifat cepat rusak dalam hitungan hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model EOQ menyeimbangkan biaya tetap pemesanan (turun saat ukuran pesan besar) dengan biaya penyimpanan (naik saat ukuran pesan besar) (Albright & Fox, 2019; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter kasus: D = 1.200 unit/tahun, S = Rp150.000/pesan, H = Rp10.000/unit/tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika apotek memesan terlalu kecil (50 unit/pesan), frekuensi pesan mencapai 24 kali/tahun dan biaya pesan membengkak menjadi Rp3.600.000. Latihan: Apotek memesan 50 unit sebanyak 24 kali setahun dengan biaya Rp150.000 per pesanan; hitung total biaya pesan tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi parameter belum menentukan kuantitas optimal atau titik pemesanan ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus stok klasik yang melengkapi kasus antrean kesehatan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya kedaluwarsa obat pada estimasi biaya simpan H.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ukuran pesan optimal EOQ</h3></summary>

  <p><strong>Catatan:</strong> Rumus EOQ menyeimbangkan biaya pesan dan simpan untuk memperoleh ukuran pesanan serta biaya tahunan yang ekonomis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rumus EOQ untuk menentukan kuantitas pesan optimal Q*, frekuensi pesan, dan total biaya tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi D, S, dan H ke Q* = sqrt(2DS/H).</li>
    <li>Membulatkan Q* ke satuan kemasan jual pemasok.</li>
    <li>Menghitung jumlah pemesanan per tahun N = D/Q*.</li>
    <li>Memverifikasi bahwa biaya pesan sama dengan biaya simpan pada Q*.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik minimum EOQ, biaya pemesanan tahunan persis sama besar dengan biaya penyimpanan tahunan (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Q* = sqrt(2 * D * S / H); TC(Q) = (D/Q)*S + (Q/2)*H.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan D=1.200, S=Rp150.000, H=Rp10.000: Q* = 189,74 unit (dibulatkan 190 unit), frekuensi 6,32 kali/tahun, total biaya Rp1.897.367/tahun. Latihan: Gunakan D=1.200, S=Rp150.000, dan H=Rp10.000 untuk menghitung Q* serta bulatkan hasilnya ke unit terdekat.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan permintaan dan waktu tunggu tetap, tanpa memasukkan stok pengaman atau diskon kuantitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur efisiensi stok sebelum penggabungan dengan jadwal kirim.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan Q* dengan sembarangan tanpa mengecek kembali apakah total biaya naik tajam.</p>

  </details>

  <details>
  <summary><h3>C. Titik pemesanan ulang dan stok pengaman</h3></summary>

  <p><strong>Catatan:</strong> ROP menggabungkan permintaan selama waktu tunggu dengan stok pengaman untuk mengurangi risiko kehabisan obat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan apotek harus mengirim pesanan baru (ROP) agar tidak kehabisan obat saat menunggu kiriman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung pemakaian selama masa tunggu (lead time).</li>
    <li>Menambahkan stok pengaman (safety stock) sesuai risiko ketidakpastian.</li>
    <li>Menghitung ROP = permintaan harian x waktu tunggu + stok pengaman.</li>
    <li>Memeriksa apakah stok pengaman meningkatkan biaya simpan secara wajar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reorder Point (ROP) melindungi layanan pasien dari kekosongan stok (stockout) akibat keterlambatan pemasok atau lonjakan permintaan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>ROP = d_harian * L + SS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika permintaan rata-rata 3,3 unit/hari, waktu tunggu 6 hari, dan stok pengaman 15 unit, maka apotek wajib memesan ulang saat stok mencapai 35 unit. Latihan: Permintaan 3,3 unit per hari, waktu tunggu enam hari, dan stok pengaman 15 unit; hitung ROP.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ROP tidak menentukan ukuran pesanan EOQ dan mengasumsikan laju permintaan rata-rata diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Mewakili pengaman operasional pada model persediaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memesan baru saat stok sudah nol sehingga pasien kehabisan obat selama 6 hari pengiriman.</p>

  </details>

  <details>
  <summary><h3>D. Kepekaan biaya terhadap ukuran kemasan</h3></summary>

  <p><strong>Catatan:</strong> Selisih biaya pada kemasan kelipatan mengukur kepekaan keputusan ketika kuantitas praktis berbeda dari EOQ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkungan datar kurva EOQ ketika pemasok hanya menjual dalam kelipatan dus (misalnya 200 unit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan total biaya pada Q = 190 vs Q = 200 unit.</li>
    <li>Menghitung persentase selisih biaya dari titik optimal teoritis.</li>
    <li>Menilai apakah negosiasi diskon grosir layak diambil.</li>
    <li>Menghindari memaksakan angka desimal yang tidak praktis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva biaya total EOQ cenderung landai di sekitar Q*, sehingga pembulatan wajar ke ukuran dus jarang menaikkan biaya secara berarti (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>TC(200) = (1.200/200)*150.000 + (200/2)*10.000 = Rp900.000 + Rp1.000.000 = Rp1.900.000/tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih TC(200) terhadap optimum (Rp1.897.367) hanya Rp2.633/tahun (0,14%), sehingga memesan tepat 200 unit sangat praktis. Latihan: Biaya tahunan pada EOQ Rp1.897.367, sedangkan pemesanan 200 unit menambah Rp2.633; hitung persentase kenaikan biayanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dibatasi pada perbandingan biaya ukuran kemasan, bukan negosiasi harga atau perubahan permintaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kaitan analisis kepekaan Buku 07 dengan negosiasi pemasok.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa pemasok memecah dus hanya demi menghemat kurang dari 0,2% biaya.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi kebijakan stok apotek</h3></summary>

  <p><strong>Catatan:</strong> Aturan stok berbentuk pasangan ukuran pesan dan titik pemesanan memudahkan staf menjalankan kebijakan persediaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan operasional pemesanan sederhana untuk staf apotek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan aturan: pesan 200 unit setiap kali stok menyentuh 35 unit.</li>
    <li>Menjadwalkan audit stok fisik rutin untuk obat berputar cepat.</li>
    <li>Mencatat batas berlakunya kebijakan bila harga beli berubah.</li>
    <li>Menghubungkan pemantauan obat dengan catatan masa kedaluwarsa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebijakan stok yang mudah diingat staf meningkatkan kepatuhan pelaksanaan di lapangan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan dua angka: (Q = 200 unit, ROP = 35 unit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan aturan (200, 35) memangkas beban administrasi pemesanan dan menjaga ketersediaan obat utama sepanjang tahun. Latihan: Dengan kebijakan (200, 35), stok apotek mencapai 35 unit; tentukan tindakan staf dan jumlah yang dipesan.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan operasional mengasumsikan parameter tetap dan tidak mencakup penyesuaian musiman pada subbab asumsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh sukses penerjemahan model ke prosedur kerja.</p>

  <h4>Kesalahan umum</h4>
  <p>Meninggalkan rumus di laporan tanpa menentukan angka pemicu pesan untuk staf.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kasus antrean layanan kesehatan</h2></summary>

<p><strong>Catatan:</strong> Menganalisis waktu tunggu dan kepadatan antrean klinik rawat jalan menggunakan model M/M/1 guna menentukan kebutuhan kapasitas dokter.</p>

  <details>
  <summary><h3>A. Karakteristik kedatangan dan layanan klinik</h3></summary>

  <p><strong>Catatan:</strong> Laju kedatangan λ dan layanan μ menentukan utilisasi dokter serta kestabilan sistem antrean klinik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur laju kedatangan pasien lambda dan laju layanan dokter mu dalam satuan per jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung rata-rata kedatangan dari catatan pendaftaran.</li>
    <li>Menghitung rata-rata waktu konsultasi per pasien.</li>
    <li>Menghitung rasio utilisasi rho = lambda / mu.</li>
    <li>Memeriksa syarat kestabilan sistem rho kurang dari 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam model antrean M/M/1, kedatangan diasumsikan mengikuti proses Poisson dan waktu layanan berdistribusi eksponensial dengan satu loket/dokter (Meerschaert, 2013; Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>rho = lambda / mu; syarat stabilitas mutlak: rho kurang dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan lambda = 12 pasien/jam dan mu = 15 pasien/jam (4 menit per pasien), utilisasi dokter sebesar rho = 0,80 (80%). Latihan: Klinik menerima 12 pasien per jam dan dokter melayani 15 pasien per jam; hitung utilisasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan karakteristik mengasumsikan satu dokter dan tidak mencakup estimasi waktu tunggu pada subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan sektor kesehatan dari apotek Bab 3 ke layanan rawat jalan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan sistem stabil ketika laju kedatangan pasien sama atau melampaui kapasitas dokter (rho &ge; 1).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung panjang antrean dan waktu tunggu</h3></summary>

  <p><strong>Catatan:</strong> Indikator L_q, W_q, dan W menerjemahkan kinerja M/M/1 menjadi panjang antrean dan waktu pasien.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung indikator kinerja antrean L_q, W_q, dan waktu total W di klinik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi rho ke rumus L_q = rho^2 / (1 - rho).</li>
    <li>Hitung waktu tunggu antre W_q = L_q / lambda.</li>
    <li>Hitung waktu total di klinik W = 1 / (mu - lambda).</li>
    <li>Konversi hasil jam ke menit agar mudah dipahami.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunggu antrean tumbuh sangat cepat secara nonlinier ketika utilisasi mendekati 100% (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>L_q = rho^2 / (1 - rho); W_q = L_q / lambda; W = 1 / (mu - lambda).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rho = 0,80: rata-rata antrean L_q = 3,20 pasien, waktu tunggu antre W_q = 16,0 menit, waktu total W = 20,0 menit. Latihan: Pada M/M/1 dengan utilisasi 0,80, diketahui L_q=3,20 pasien; gunakan laju kedatangan 12 pasien per jam untuk menghitung W_q.</p>

  <h4>Batas Cakupan</h4>
  <p>Indikator berlaku bagi asumsi M/M/1 dan tidak mencakup lonjakan kedatangan yang dianalisis terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan fenomena lonjakan antrean saat jam sibuk.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata waktu tunggu secara linear tanpa memperhitungkan sifat acak kedatangan.</p>

  </details>

  <details>
  <summary><h3>C. Dampak lonjakan pasien saat jam sibuk</h3></summary>

  <p><strong>Catatan:</strong> Kenaikan laju kedatangan mendekati kapasitas layanan dapat memperbesar waktu tunggu secara tidak proporsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji skenario saat kedatangan pasien naik dari 12 menjadi 14 pasien/jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ulang rho, L_q, dan W_q pada kondisi sibuk.</li>
    <li>Membandingkan lonjakan waktu tunggu terhadap kenaikan jumlah pasien.</li>
    <li>Mengevaluasi apakah ruang tunggu klinik mencukupi.</li>
    <li>Menilai risiko kelelahan dokter dan penurunan mutu layanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan kedatangan hanya 16,7% (12 ke 14 pasien/jam) dapat melipatgandakan waktu tunggu bila kapasitas tetap (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada lambda = 14, mu = 15: rho = 0,933; W_q = (0,933^2 / 0,067) / 14 * 60 = 56,0 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tunggu melonjak dari 16,0 menit menjadi 56,0 menit (naik 3,5 kali lipat) hanya karena tambahan 2 pasien per jam. Latihan: W_q naik dari 16 menjadi 56 menit ketika kedatangan meningkat dari 12 menjadi 14 pasien per jam; hitung faktor kenaikannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Skenario mengubah laju kedatangan saja dan tidak memasukkan perubahan jumlah dokter atau jadwal janji temu.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kepekaan tinggi sistem antrean terhadap parameter beban.</p>

  <h4>Kesalahan umum</h4>
  <p>Merencanakan ruang tunggu berdasarkan rata-rata jam sepi alih-alih jam puncak.</p>

  </details>

  <details>
  <summary><h3>D. Opsi penambahan kapasitas atau penjadwalan</h3></summary>

  <p><strong>Catatan:</strong> Percepatan layanan atau pemerataan janji temu dapat menurunkan waktu tunggu tanpa selalu menambah dokter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan opsi membuka loket/dokter kedua vs meratakan kedatangan dengan janji temu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menilai biaya menambah dokter paruh waktu pada jam sibuk.</li>
    <li>Menilai manfaat sistem janji temu untuk menurunkan variabilitas.</li>
    <li>Memeriksa apakah target W_q &le; 15 menit tercapai.</li>
    <li>Memilih solusi paling seimbang antara biaya dan kenyamanan pasien.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengurangi variabilitas kedatangan melalui penjadwalan sering sama efektifnya dengan menambah kapasitas fisik (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target layanan: W_q &le; 15 menit dan utilisasi ideal 70% hingga 80%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan sedikit mempercepat administrasi awal hingga mu naik dari 15 ke 16 pasien/jam, W_q turun dari 16,0 menit menjadi 11,3 menit tanpa menambah dokter baru. Latihan: Laju layanan meningkat dari 15 menjadi 16 pasien per jam dan W_q turun dari 16 menjadi 11,3 menit; hitung penurunan waktunya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan tidak menghitung biaya penerapan atau mutu klinis dari setiap opsi kapasitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan perbandingan dampak keputusan pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membeli ruang baru tanpa menguji perbaikan alur kerja administrasi.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi layanan klinik</h3></summary>

  <p><strong>Catatan:</strong> Pemantauan waktu tunggu membantu klinik menilai kecukupan kapasitas dan menjaga mutu layanan selama jam praktik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun keputusan kapasitas dan tata cara pemantauan waktu tunggu harian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan batas pemicu pembukaan loket tambahan (misal antrean &ge; 6 pasien).</li>
    <li>Mencatat waktu kedatangan dan selesai periksa secara digital.</li>
    <li>Meninjau ulang laju layanan setiap bulan.</li>
    <li>Menyampaikan estimasi tunggu jujur di layar pendaftaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebijakan pemicu dinamis menjaga efisiensi biaya sekaligus kepuasan pasien (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemicu: jika antrean fisik &ge; 6 pasien selama 15 menit, aktifkan dokter cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klinik dapat menjaga rata-rata tunggu di bawah 15 menit dengan biaya operasional terkendali pada sebagian besar jam praktik. Latihan: Klinik menetapkan sasaran tunggu di bawah 15 menit dan mencatat rata-rata 18 menit; tentukan apakah kapasitas perlu ditinjau.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi tidak menetapkan jadwal dokter terperinci atau mengubah parameter antrean yang telah dihitung.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh kasus layanan publik yang dapat dipadukan pada model kota Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan jadwal dokter kaku sepanjang hari tanpa mempertimbangkan puncak kunjungan pagi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kasus alokasi air irigasi</h2></summary>

<p><strong>Catatan:</strong> Membagi pasokan air waduk terbatas ke beberapa petak lahan pertanian untuk memaksimalkan total hasil panen dengan tetap menjaga batas ekologis.</p>

  <details>
  <summary><h3>A. Kendala pasokan air dan kebutuhan lahan</h3></summary>

  <p><strong>Catatan:</strong> Pasokan efektif irigasi diperoleh setelah aliran ekologis dikurangkan sebelum air dialokasikan ke blok lahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi total air tersedia, batas aliran ekologis sungai, dan kebutuhan minimum tiap tanaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat volume air musiman dalam satuan ribu m^3.</li>
    <li>Memisahkan jatah wajib lingkungan agar hilir tetap terjaga.</li>
    <li>Mengidentifikasi luas lahan dan jenis komoditas.</li>
    <li>Menentukan produktivitas hasil per satuan air.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah alokasi sumber daya terbatas berupaya menyalurkan setiap unit air ke penggunaan yang memberi nilai tambah terbesar (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kendala utama: sum(x_i) &le; W_tersedia - W_lingkungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari pasokan 1.000 ribu m^3, 200 ribu m^3 dicadangkan untuk aliran ekologis, menyisakan 800 ribu m^3 bagi tiga blok lahan. Latihan: Pasokan sungai 1.000 ribu m³ dan aliran ekologis 200 ribu m³; hitung volume yang tersedia untuk lahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan pasokan tidak menentukan pembagian optimal antar tanaman atau nilai hasil panen.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan alokasi ke sektor sumber daya alam.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalokasikan 100% isi waduk ke lahan tanpa menyisakan aliran dasar sungai.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi manfaat hasil panen per komoditas</h3></summary>

  <p><strong>Catatan:</strong> Nilai marjinal hasil panen per volume air membantu membandingkan manfaat ekonomi antar komoditas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan volume air x_i dengan nilai ekonomi hasil panen pada tiap jenis tanaman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung manfaat marjinal per ribu m^3 untuk padi, jagung, dan kedelai.</li>
    <li>Memeriksa apakah ada batas atas luas tanam tiap komoditas.</li>
    <li>Mencatat kebutuhan air minimum agar tanaman tidak gagal panen.</li>
    <li>Membandingkan efisiensi air antar tanaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Produktivitas air yang berbeda antar komoditas menciptakan peluang peningkatan total panen melalui alokasi ulang (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Z = sum_i (b_i * x_i), dengan L_min_i &le; x_i &le; L_max_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika padi menghasilkan Rp4,5 jt per ribu m^3, jagung Rp3,8 jt, dan kedelai Rp5,2 jt, kedelai memberi nilai marjinal tertinggi. Latihan: Padi bernilai Rp4,5 juta, jagung Rp3,8 juta, dan kedelai Rp5,2 juta per ribu m³; tentukan komoditas bernilai tertinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan nilai marjinal tidak memperhitungkan kendala minimum tanaman atau optimasi alokasi air.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan struktur optimasi linear sederhana.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi air sama rata per hektare tanpa melihat nilai ekonomi dan kebutuhan air tanaman.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan alokasi prioritas dan cadangan</h3></summary>

  <p><strong>Catatan:</strong> Urutan alokasi memenuhi kebutuhan minimum setiap blok sebelum sisa air diarahkan menurut produktivitas marjinal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan pembagian air mulai dari kebutuhan dasar hingga pemenuhan blok paling produktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penuhi kebutuhan minimum seluruh blok agar tidak ada petani gagal panen.</li>
    <li>Alokasikan sisa air secara berurutan ke komoditas bermarjin tertinggi.</li>
    <li>Tahan cadangan kekeringan sesuai prakiraan musim.</li>
    <li>Verifikasi jumlah seluruh alokasi tidak melebihi batas bersih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan alokasi berkeadilan menggabungkan efisiensi ekonomi dengan batas perlindungan minimum bagi semua kelompok petani (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa_bagi = W_bersih - sum(L_min_i).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah memenuhi minimum 150 ribu m^3 per blok (450 ribu m^3 total), sisa 350 ribu m^3 diprioritaskan ke blok kedelai lalu padi. Latihan: Tiga blok memerlukan minimum masing-masing 150 ribu m³ dan tersedia 800 ribu m³; tentukan pembagian sisa 350 ribu m³ dengan kedelai sebagai prioritas pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap kebutuhan minimum telah diketahui dan tidak mencakup simulasi penurunan pasokan pada skenario musim kemarau.</p>

  <h4>Keterkaitan</h4>
  <p>Mengenalkan pertimbangan keadilan sosial pada keputusan kuantitatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan keuntungan total murni hingga satu blok petani tidak mendapat air sama sekali.</p>

  </details>

  <details>
  <summary><h3>D. Skenario musim kemarau</h3></summary>

  <p><strong>Catatan:</strong> Penurunan pasokan kemarau menguji kecukupan kebutuhan dasar dan ruang penyesuaian pola tanam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketahanan rencana alokasi saat pasokan air turun 25% akibat kemarau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung ulang air bersih yang tersisa pada skenario kering.</li>
    <li>Mengidentifikasi blok mana yang pertama harus mengurangi luas tanam.</li>
    <li>Membandingkan penurunan nilai panen total.</li>
    <li>Menyiapkan jadwal giliran air (rotasi) yang transparan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji skenario kemarau memastikan kesepakatan pembagian air tetap berlaku adil saat krisis (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skenario kering: W_tersedia turun dari 1.000 menjadi 750 ribu m^3 (bersih 550 ribu m^3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan cadangan kemarau, sisa air di atas batas minimum hanya 100 ribu m^3 sehingga pola tanam perlu bergeser ke komoditas hemat air. Latihan: Pasokan normal 1 juta m³ turun 25 persen, sedangkan kebutuhan minimum tiga blok berjumlah 450 ribu m³; hitung sisa air untuk menentukan penyesuaian tanam.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis mengubah ketersediaan air saja dan tidak mengoptimalkan prioritas marjinal atau merancang kesepakatan tata kelola.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan uji kepekaan skenario pada pengelolaan sumber daya air.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun jadwal irigasi hanya untuk tahun bercurah hujan normal.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi tata kelola irigasi</h3></summary>

  <p><strong>Catatan:</strong> Aturan pembagian menggabungkan jatah minimum, prioritas produktivitas, dan mekanisme pemantauan kelompok tani.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kesepakatan pembagian air yang mudah diawasi oleh kelompok tani.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menerbitkan tabel alokasi musiman per blok secara terbuka.</li>
    <li>Memasang penanda debit sederhana di pintu bagi air.</li>
    <li>Mengadakan evaluasi tengah musim bila curah hujan menyimpang.</li>
    <li>Mencatat hasil panen aktual untuk kalibrasi musim berikutnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transparansi aturan pembagian air mengurangi konflik antar petani dan meningkatkan kepatuhan jadwal (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga angka utama per blok: jatah minimum, jatah normal, dan jatah kemarau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi batas minimum dan prioritas marjinal menghasilkan peningkatan nilai panen sekaligus menjaga ketahanan air hilir. Latihan: Kelompok tani mengelola 800 ribu m³ untuk tiga blok dengan jatah minimum 150 ribu m³ per blok; rumuskan aturan pembagian yang dapat diawasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi membahas prosedur pembagian dan pengawasan, bukan perhitungan rinci dampak kemarau atau estimasi hasil panen.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ragam studi kasus publik pada paruh pertama Buku 08.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan alasan teknis di balik perbedaan jatah air antar blok.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kasus rute pengangkutan sampah</h2></summary>

<p><strong>Catatan:</strong> Merancang rute pengumpulan sampah perkotaan dengan kendala kapasitas truk agar jarak tempuh dan konsumsi bahan bakar berkurang.</p>

  <details>
  <summary><h3>A. Pemetaan titik kumpul dan kapasitas truk</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan menghubungkan volume harian tiap TPS, posisi depot, dan kapasitas muatan truk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendata volume sampah harian per titik TPS, posisi depot, dan kapasitas angkut tiap truk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung total volume sampah kota per hari.</li>
    <li>Menentukan jumlah trip minimum = ceil(total volume / kapasitas truk).</li>
    <li>Mencatat matriks jarak antar titik TPS.</li>
    <li>Mengidentifikasi jalan sempit yang hanya muat truk kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah rute kendaraan berkapasitas (CVRP) meminimalkan total jarak tempuh armada tanpa melampaui daya angkut truk (Meerschaert, 2013; Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Trip minimum = pembulatan ke atas(sum(v_j) / Kapasitas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 6 TPS menghasilkan 27 ton/hari dan truk berkapasitas 10 ton, kota membutuhkan minimal 3 trip angkutan penuh. Latihan: Enam TPS menghasilkan total 27 ton sampah per hari dan setiap truk memuat 10 ton; hitung jumlah minimum trip angkutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan menganggap volume harian diketahui dan tidak menentukan urutan kunjungan atau jarak antartitik.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kasus logistik Bab 2 menjadi masalah perutean melingkar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan rute hanya dari peta lurus tanpa memperhitungkan akses jalan satu arah.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun rute awal berbasis kedekatan</h3></summary>

  <p><strong>Catatan:</strong> Heuristik tetangga terdekat menyusun urutan kunjungan awal berdasarkan jarak dari titik terakhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan heuristik tetangga terdekat (nearest neighbor) sebagai solusi awal yang cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari depot lalu kunjungi TPS terdekat yang masih muat di truk.</li>
    <li>Lanjutkan hingga kapasitas truk penuh, lalu kembali ke TPS akhir/TPA.</li>
    <li>Ulangi untuk trip kedua dan ketiga.</li>
    <li>Hitung total jarak tempuh semua trip sebagai tolok ukur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heuristik tetangga terdekat mudah diterapkan manual tetapi sering meninggalkan satu titik jauh di akhir trip (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih argmin jarak(lokasi_kini, TPS_j) selama muatan + v_j &le; Kapasitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga rute awal menghasilkan total jarak 68 km/hari dengan satu trip terakhir hanya terisi 70%. Latihan: Tiga rute awal menempuh total 68 km per hari dan trip terakhir terisi 70 persen; tentukan jarak rata-rata setiap rute jika jaraknya setara.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ini menghasilkan solusi awal berbasis kedekatan, bukan jaminan rute minimum atau perbaikan 2-opt.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan baseline terukur sebelum perbaikan urutan titik.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada solusi awal tanpa mengecek kemungkinan penukaran urutan.</p>

  </details>

  <details>
  <summary><h3>C. Perbaikan rute dengan penukaran pasangan</h3></summary>

  <p><strong>Catatan:</strong> Penukaran urutan kunjungan dapat menghapus persilangan dan mengurangi total jarak lintasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan perbaikan lokal sederhana (2-opt / swap) untuk memendekkan jalur yang bersilangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendeteksi dua segmen jalan yang saling menyilang pada peta.</li>
    <li>Menukar urutan kunjungan dua TPS dan menghitung ulang jarak.</li>
    <li>Mempertahankan penukaran jika total jarak turun dan kapasitas tetap aman.</li>
    <li>Mengulangi hingga tidak ada lagi penukaran yang menguntungkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode penukaran 2-opt secara konsisten memangkas jalur silang dan mengurangi pemborosan bahan bakar (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan perubahan jika Jarak_baru kurang dari Jarak_lama dan muatan_trip &le; Kapasitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menukar urutan kunjungan TPS-3 dan TPS-4 menghilangkan persilangan tengah kota dan memangkas total jarak dari 68 km menjadi 57 km/hari (hemat 16,2%). Latihan: Pertukaran kunjungan TPS-3 dan TPS-4 memangkas jarak dari 68 km menjadi 57 km per hari; hitung penghematan kilometernya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbaikan dibatasi pada pertukaran lokal dan tidak menghitung konsumsi bahan bakar atau waktu kerja.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan iterasi perbaikan praktis tanpa perangkat lunak mahal.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan penukaran antar trip tanpa mengecek ulang kapasitas truk.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir dampak bahan bakar dan waktu kerja</h3></summary>

  <p><strong>Catatan:</strong> Penghematan jarak diterjemahkan menjadi kebutuhan solar tahunan melalui efisiensi kendaraan dan hari operasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi penghematan kilometer menjadi penghematan liter solar, biaya, dan jam kerja petugas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung penghematan km per bulan dan per tahun.</li>
    <li>Kalikan dengan rasio konsumsi BBM per km.</li>
    <li>Perkirakan penghematan biaya operasional dan emisi gas buang.</li>
    <li>Periksa kepatuhan terhadap batas jam kerja kru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terjemahan teknis ke rupiah dan jam kerja memperkuat dukungan anggaran dari pimpinan kota (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hemat BBM/thn = (Delta km/hari * 300 hari) / efisiensi (km/liter).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penghematan 11 km/hari selama 300 hari kerja (3.300 km/thn) pada truk 4 km/liter menghemat 825 liter solar setiap tahun. Latihan: Truk menghemat 11 km per hari selama 300 hari kerja dengan efisiensi 4 km per liter; hitung penghematan solar tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi menganggap efisiensi bahan bakar tetap dan tidak mengoptimalkan rute maupun menilai perubahan harga solar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi latihan dampak keputusan pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim penghematan jarak penuh padahal jalur pintas macet berat di pagi hari.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi rute dan penyesuaian musiman</h3></summary>

  <p><strong>Catatan:</strong> Rute resmi perlu menyediakan kapasitas cadangan bagi lonjakan volume pada hari pasar dan libur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peta rute resmi yang dilengkapi cadangan volume untuk hari pasar atau libur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cetak daftar urutan TPS per truk beserta jam perkiraan tiba.</li>
    <li>Siapkan kapasitas cadangan untuk lonjakan akhir pekan.</li>
    <li>Tinjau ulang rute setiap enam bulan seiring pertumbuhan pemukiman.</li>
    <li>Buka kanal laporan sopir jika muncul titik macet baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perutean yang adaptif menjaga kebersihan kota tetap lancar sepanjang perubahan musim (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas cadangan volume: rancang trip normal &le; 85% kapasitas truk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute baru menghemat biaya bahan bakar 16,2% sekaligus memberi ruang 15% untuk lonjakan sampah hari besar. Latihan: Volume dasar rute 20 ton per hari naik 15 persen saat hari besar; hitung kapasitas angkut yang perlu disediakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi mencakup cadangan musiman dan tidak mengulang optimasi urutan kunjungan atau estimasi biaya rute.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengelolaan kota menuju kajian akhir Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang truk terisi 100% setiap hari sehingga satu lonjakan kecil membuat sampah tertinggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kasus perawatan mesin pabrik</h2></summary>

<p><strong>Catatan:</strong> Menentukan jadwal perawatan pencegahan optimal dibandingkan strategi tunggu rusak (reaktif) berdasarkan biaya perbaikan dan waktu henti.</p>

  <details>
  <summary><h3>A. Biaya perawatan pencegahan vs rusak</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan biaya pencegahan dan kerusakan mendadak menjadi dasar keputusan penggantian komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan biaya penggantian terencana C_p terhadap biaya kerusakan mendadak C_f.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat biaya suku cadang dan upah teknisi.</li>
    <li>Memasukkan nilai kerugian produksi akibat berhenti mendadak.</li>
    <li>Menghitung rasio biaya rusak terhadap pencegahan (C_f / C_p).</li>
    <li>Menentukan rata-rata umur pakai komponen (TBF).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perawatan pencegahan hanya menguntungkan bila biaya rusak mendadak jauh melampaui biaya perawatan terencana (C_f jauh lebih besar dari C_p) (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh pabrik: C_p = Rp400.000, C_f = Rp1.800.000 (rasio 4,5x), rata-rata antar kerusakan 200 jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena satu kerusakan mendadak setara 4,5 kali biaya pencegahan, mengganti komponen sebelum aus berpotensi besar menekan biaya total. Latihan: Biaya pencegahan sebuah komponen Rp2 juta, sedangkan kerusakan mendadak menelan biaya 4,5 kali lipat; hitung selisih biayanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan mengabaikan peluang kerusakan dan interval penggantian yang dihitung pada analisis biaya per jam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus industri manufaktur dalam ragam kasus Buku 08.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan biaya pencegahan dan rusak tanpa menghitung kerugian berhentinya lini produksi.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung laju kerusakan dan biaya per jam</h3></summary>

  <p><strong>Catatan:</strong> Biaya per jam membandingkan strategi menunggu kerusakan dengan penggantian pada interval operasi tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir biaya rata-rata per jam operasi untuk strategi tunggu rusak vs interval pencegahan T.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung biaya per jam strategi reaktif: C_f / MTTF.</li>
    <li>Untuk interval T, hitung probabilitas rusak sebelum T dan bertahan sampai T.</li>
    <li>Hitung ekspektasi biaya per siklus dibagi ekspektasi lama siklus.</li>
    <li>Cari interval T yang meminimalkan biaya per jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebijakan penggantian berbasis umur (age-based replacement) menyeimbangkan risiko kerusakan dini dengan pemborosan mengganti komponen yang masih layak (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya reaktif = Rp1.800.000 / 200 jam = Rp9.000/jam operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika penggantian dilakukan tiap 150 jam saat peluang rusak dini hanya 10%, ekspektasi biaya per siklus turun drastis dibanding menunggu rusak. Latihan: Komponen diganti setiap 150 jam dengan peluang rusak dini 10 persen; hitung biaya harapan per siklus jika biaya pencegahan Rp2 juta dan kerusakan Rp9 juta.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan peluang dan biaya siklus diketahui, tanpa menilai mutu pencatatan jam operasi mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan peluang keandalan dasar dengan perhitungan biaya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti komponen secara terlalu sering sehingga biaya pencegahan melebihi biaya rusak.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh kualitas pencatatan riwayat mesin</h3></summary>

  <p><strong>Catatan:</strong> Riwayat jam operasi membantu mengungkap perbedaan laju keausan antarsif dan kondisi pendinginan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa data jam operasi nyata menentukan ketepatan jadwal perawatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat penyebab dan jam kerja setiap kali komponen gagal.</li>
    <li>Membedakan kegagalan acak dari kegagalan karena aus.</li>
    <li>Memperbarui perkiraan umur pakai setiap enam bulan.</li>
    <li>Menghindari menyalin jadwal pabrik lain tanpa menyesuaikan beban kerja.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model perawatan hanya akurat apabila distribusi kegagalan mencerminkan kondisi suhu, debu, dan beban kerja mesin yang sebenarnya (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Data minimum: tanggal, jam operasi saat gagal, mode kegagalan, dan durasi perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pencatatan jam operasi aktual mengungkap bahwa mesin shift malam aus 20% lebih cepat karena suhu pendingin lebih tinggi. Latihan: Mesin shift malam aus 20 persen lebih cepat daripada mesin shift siang; hitung laju relatifnya jika laju siang 5 persen per bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis menyoroti mutu data riwayat dan tidak menetapkan interval perawatan optimal atau jadwal produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menekankan mutu data empiris seperti pada Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jadwal kalender kaku untuk mesin yang jam operasinya tidak merata.</p>

  </details>

  <details>
  <summary><h3>D. Menyeimbangkan perawatan dengan target produksi</h3></summary>

  <p><strong>Catatan:</strong> Penggabungan pekerjaan servis dalam jeda produksi mengurangi frekuensi dan durasi waktu henti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadwalkan waktu henti terencana di luar jam sibuk pengiriman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyelaraskan jadwal servis dengan jeda pergantian shift atau akhir pekan.</li>
    <li>Memastikan suku cadang tersedia sebelum mesin dimatikan.</li>
    <li>Mengelompokkan perawatan beberapa komponen agar mesin cukup berhenti sekali.</li>
    <li>Memeriksa apakah keterlambatan servis jangka pendek menaikkan risiko rusak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi jadwal perawatan dan jadwal produksi meminimalkan gangguan terhadap janji kirim ke pelanggan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jendela servis ideal: durasi servis &le; jeda akhir pekan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggabungkan servis bantalan dan pelumasan dalam satu jeda Sabtu pagi menghemat 4 jam waktu henti per bulan. Latihan: Servis bantalan dan pelumasan yang digabung pada Sabtu pagi menghemat 4 jam waktu henti per bulan; hitung penghematan selama setahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjadwalan menganggap jeda tersedia dan tidak menghitung laju kerusakan atau biaya tiap strategi perawatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan potensi penggabungan model pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan mesin untuk perawatan tepat di tengah pemenuhan pesanan mendesak.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi kebijakan perawatan pabrik</h3></summary>

  <p><strong>Catatan:</strong> Kebijakan perawatan menetapkan tanggung jawab operator, pencatatan jam, dan pemicu servis terencana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur singkat bagi supervisor perawatan dan operator mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan interval servis standar berbasis jam operasi.</li>
    <li>Menyediakan daftar periksa gejala awal (getaran, panas berlebih).</li>
    <li>Memantau tren rasio biaya terencana vs darurat tiap kuartal.</li>
    <li>Menjaga stok minimum suku cadang kritis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target kebijakan perawatan yang sehat adalah menurunkan porsi perbaikan darurat dari tahun ke tahun (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator kinerja: porsi perawatan terencana &ge; 75% dari total kejadian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan transisi ke perawatan terencana per 150 jam operasi, pabrik menargetkan penurunan biaya kerusakan darurat secara signifikan. Latihan: Pabrik menjadwalkan penggantian tiap 150 jam operasi; susun prosedur singkat yang menentukan pencatatan dan pemberitahuan supervisor.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi berfokus pada tata cara kerja dan tidak menghitung biaya optimum atau dampak pencatatan terhadap keausan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi contoh kasus operasional industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jadwal perawatan selesai dibuat tanpa mengecek ketersediaan suku cadang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kasus harga tiket angkutan umum</h2></summary>

<p><strong>Catatan:</strong> Memodelkan hubungan tarif terhadap jumlah penumpang untuk menemukan harga tiket yang menyeimbangkan pendapatan dan keterjangkauan.</p>

  <details>
  <summary><h3>A. Fungsi permintaan linear terhadap tarif</h3></summary>

  <p><strong>Catatan:</strong> Dua pengamatan tarif dan jumlah penumpang membentuk fungsi permintaan linear terhadap harga tiket.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan respons penumpang terhadap kenaikan harga menjadi persamaan permintaan Q(p).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur jumlah penumpang pada beberapa titik tarif historis.</li>
    <li>Menyusun garis permintaan sederhana Q(p) = a - b*p.</li>
    <li>Menafsirkan kemiringan b sebagai penurunan penumpang per kenaikan Rp1.000.</li>
    <li>Mengecek batas domain tarif agar Q(p) tetap tidak negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva permintaan menangkap tarik-menarik antara tarif per penumpang dan volume keterisian kursi (Giordano et al., 2014; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan kasus (dalam satuan ribuan rupiah): Q(p) = 1.000 - 20p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tarif p = 20 (Rp20.000), penumpang 600 orang/hari; jika tarif naik ke p = 30, penumpang turun menjadi 400 orang/hari. Latihan: Tarif Rp20.000 menarik 600 penumpang per hari, sedangkan Rp30.000 menarik 400; tentukan persamaan linear Q(p).</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan hubungan linear pada rentang tarif yang diamati dan tidak menentukan tarif maksimum laba.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan ekonomi dasar dengan keputusan transportasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi garis permintaan ke tarif sangat tinggi hingga jumlah penumpang negatif.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung tarif maksimum laba</h3></summary>

  <p><strong>Catatan:</strong> Tarif optimum diperoleh dengan menggabungkan fungsi permintaan, pendapatan, biaya variabel, dan laba.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan pendapatan, biaya variabel, dan laba lalu menentukan tarif optimum p*.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis pendapatan R(p) = p * Q(p).</li>
    <li>Tulis laba Pi(p) = (p - c) * Q(p) dengan biaya variabel c per penumpang.</li>
    <li>Cari titik puncak parabola p*.</li>
    <li>Hitung jumlah penumpang Q* dan laba maksimum Pi*.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk permintaan linear Q = a - bp dan biaya variabel konstan c, tarif optimum laba terletak tepat di tengah antara biaya c dan harga maksimum a/b (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>p* = (a/b + c) / 2. Untuk Q = 1.000 - 20p dan c = 10: a/b = 50, sehingga p* = (50 + 10)/2 = 30.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p* = 30 (Rp30.000): Q* = 400 penumpang/hari dan laba operasi maksimum Pi* = 8000 ribu (Rp8.000.000/hari). Latihan: Pada tarif Rp30.000 terdapat 400 penumpang per hari dan laba operasi Rp8 juta; hitung pendapatan harian sebelum biaya.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi laba menganggap fungsi permintaan dan biaya telah ditentukan, tanpa memasukkan tujuan keterjangkauan layanan publik.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan optimasi kuadratik yang mudah diuji secara aljabar.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksimalkan pendapatan R(p) saja tanpa memasukkan biaya variabel per penumpang c.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan tujuan laba vs layanan publik</h3></summary>

  <p><strong>Catatan:</strong> Penilaian tarif membedakan sasaran laba komersial dari manfaat akses angkutan bagi masyarakat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan tarif optimum komersial dengan tarif terjangkau untuk penumpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung jumlah penumpang pada tarif subsidi p = 20 vs p* = 30.</li>
    <li>Menilai besar penurunan laba jika tarif diturunkan untuk melayani lebih banyak warga.</li>
    <li>Menghitung biaya subsidi yang diperlukan per penumpang.</li>
    <li>Menyusun opsi kompromi berbasis kartu langganan atau tarif jam sepi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemodelan kebijakan publik wajib menimbang efisiensi finansial sekaligus aksesibilitas warga (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada p = 20: Q = 600 penumpang (+50% lebih banyak), laba = (20-10)*600 = Rp6.000.000/hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih laba Rp2.000.000/hari dapat dibandingkan langsung dengan manfaat sosial bertambahnya 200 pengguna angkutan umum setiap hari. Latihan: Tarif terjangkau menambah 200 pengguna per hari dengan pengurangan laba Rp2 juta; hitung pengurangan laba rata-rata per pengguna tambahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan menyajikan pertukaran laba dan jumlah pengguna, bukan penilaian moneter menyeluruh atas manfaat sosial.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan pentingnya memilih fungsi tujuan yang tepat sesuai pemilik masalah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu angka p* otomatis terbaik bagi semua kepentingan sosial.</p>

  </details>

  <details>
  <summary><h3>D. Batas kapasitas kursi armada</h3></summary>

  <p><strong>Catatan:</strong> Kapasitas kursi membatasi jumlah penumpang yang dapat dilayani pada tarif tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah jumlah penumpang optimal Q* muat dalam armada bus yang tersedia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan Q* terhadap total kursi harian armada.</li>
    <li>Jika Q* melebihi kapasitas, naikkan tarif ke batas yang menyamakan permintaan dengan kursi.</li>
    <li>Evaluasi apakah menambah bus lebih menguntungkan daripada menaikkan tarif.</li>
    <li>Periksa kenyamanan penumpang pada jam puncak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi tak berkendala harus selalu diperiksa kembali terhadap batas fisik kapasitas nyata (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat fisik: Q(p) &le; Kapasitas_kursi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika armada hanya sanggup mengangkut 500 penumpang/hari, tarif p = 20 (permintaan 600) akan menimbulkan penumpukan 100 penumpang tertinggal. Latihan: Permintaan pada tarif Rp20.000 mencapai 600 orang per hari, sedangkan kapasitas armada 500 kursi; hitung penumpang yang tidak terangkut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kapasitas menganggap jumlah kursi harian tetap dan tidak mengubah fungsi permintaan atau tarif optimum.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan kasus harga tiket dengan kendala antrean/kapasitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan tarif rendah tanpa memeriksa kecukupan jumlah kursi armada.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi struktur tarif bertingkat</h3></summary>

  <p><strong>Catatan:</strong> Tarif bertingkat menguji perbedaan respons penumpang pada periode sibuk dan periode sepi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menawarkan kebijakan tarif berbeda untuk jam sibuk dan jam sepi serta pemantauan respons pasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertahankan tarif normal mendekati p* pada jam sibuk berkapasitas padat.</li>
    <li>Beri potongan tarif pada jam sepi untuk menarik penumpang tambahan.</li>
    <li>Uji coba perubahan tarif secara bertahap pada satu koridor.</li>
    <li>Ukur ulang elastisitas dari data penjualan tiket baru.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penetapan tarif bertingkat meningkatkan keterisian armada tanpa mengorbankan pendapatan utama (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pasca-uji: bandingkan total penumpang dan laba 30 hari sebelum vs sesudah perubahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji coba tarif bertingkat memberi data empiris baru untuk memperbaiki persamaan permintaan Q(p) pada periode berikutnya. Latihan: Uji coba menetapkan tarif Rp30.000 saat sibuk dan Rp20.000 saat sepi; hitung pendapatan kotor jika masing-masing periode melayani 400 dan 600 penumpang.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi berfokus pada pengumpulan data respons pasar dan tidak menganggap elastisitas permintaan telah diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan latihan memadukan dua model di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah tarif seluruh jaringan secara drastis dalam satu malam tanpa uji coba.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kasus pengendalian populasi hama</h2></summary>

<p><strong>Catatan:</strong> Memodelkan pertumbuhan populasi hama pertanian dengan model logistik untuk memilih waktu dan intensitas pengendalian yang efisien.</p>

  <details>
  <summary><h3>A. Pertumbuhan populasi dan daya dukung lahan</h3></summary>

  <p><strong>Catatan:</strong> Model logistik menggambarkan pertumbuhan hama yang dibatasi daya dukung lahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami parameter pertumbuhan intrinsik r dan daya dukung maksimum K pada model logistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi populasi awal N_0 hasil pengamatan lapangan.</li>
    <li>Menafsirkan r sebagai laju pertumbuhan tanpa batas makanan.</li>
    <li>Menafsirkan K sebagai jumlah hama maksimum yang dapat ditampung lahan.</li>
    <li>Mengenali bentuk kurva S dari pertumbuhan lambat, cepat, lalu mendatar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model pertumbuhan logistik membatasi pertumbuhan eksponensial dengan daya dukung lingkungan K (Giordano et al., 2014; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>N(t) = K / (1 + ((K - N_0)/N_0) * exp(-r*t)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan N_0 = 200, r = 0,5/minggu, dan K = 2.000: N(2) = 463,9 ekor dan N(4) = 901,7 ekor. Latihan: Gunakan N₀ = 200, r = 0,5 per minggu, dan K = 2.000 untuk menghitung populasi pada minggu keempat.</p>

  <h4>Batas Cakupan</h4>
  <p>Model menganggap parameter pertumbuhan dan daya dukung tetap, tanpa memasukkan ambang ekonomi pengendalian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ragam studi kasus sektor biologi dan pertanian.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai model eksponensial tanpa batas untuk memprediksi populasi hama jangka panjang.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan ambang ekonomi pengendalian</h3></summary>

  <p><strong>Catatan:</strong> Ambang ekonomi menandai populasi saat kerugian tanaman menyamai atau melampaui biaya pengendalian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas jumlah hama saat kerugian tanaman mulai melampaui biaya tindakan pengendalian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengukur kerugian hasil panen per 100 ekor hama.</li>
    <li>Mencatat biaya penyemprotan atau pengendalian hayati per hektare.</li>
    <li>Menghitung titik ambang ekonomi (economic threshold).</li>
    <li>Memastikan tindakan dimulai sedikit sebelum populasi menembus puncak laju tumbuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju pertumbuhan logistik mencapai puncak tertingginya tepat pada N = K/2, sehingga intervensi lebih efektif dilakukan sebelum titik itu (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik pertumbuhan tercepat: N = K/2 = 1.000 ekor (terjadi sekitar minggu ke-4,4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena populasi sudah mencapai 901,7 ekor pada minggu ke-4, penundaan tindakan selama dua minggu lagi akan mendorong ledakan populasi cepat. Latihan: Pengendalian berbiaya Rp600.000 mencegah kerugian Rp800.000 ketika populasi mencapai 1.000 ekor; tentukan apakah tindakan layak secara ekonomi.</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan ambang membandingkan biaya tindakan dan kerugian, tanpa menyimulasikan jadwal intervensi atau pertumbuhan populasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan dinamika populasi dengan keputusan ekonomi petani.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu populasi mencapai K sebelum melakukan pengendalian.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan jadwal intervensi dini vs lambat</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan waktu intervensi menilai kebutuhan tindakan dan kerusakan tanaman sebelum panen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi selisih biaya dan kerusakan panen antara satu intervensi dini vs intervensi berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasikan pengurangan populasi 60% pada minggu ke-3 vs minggu ke-6.</li>
    <li>Hitung sisa populasi setelah intervensi dan waktu pulihnya.</li>
    <li>Bandingkan total biaya pengendalian sepanjang satu musim tanam.</li>
    <li>Sertakan pertimbangan dampak lingkungan bila memakai bahan kimia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengendalian terpadu menekankan efektivitas biaya dan pengurangan dosis bahan kimia melalui ketepatan waktu (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah intervensi yang memangkas populasi f%, nilai awal baru menjadi N_baru = (1 - f) * N_sebelum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika intervensi dini dilakukan di minggu ke-3 saat populasi masih sedang, satu kali tindakan mampu menahan populasi di bawah ambang hingga panen. Latihan: Intervensi dini pada minggu ketiga menahan populasi di bawah ambang hingga panen, sedangkan penundaan memerlukan dua tindakan; bandingkan jumlah tindakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan berfokus pada waktu dan frekuensi tindakan, bukan pengaruh perubahan cuaca terhadap laju pertumbuhan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan perbandingan skenario lintas waktu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyemprot rutin tanpa memantau apakah populasi masih di bawah ambang ekonomi.</p>

  </details>

  <details>
  <summary><h3>D. Ketidakpastian cuaca dan laju r</h3></summary>

  <p><strong>Catatan:</strong> Kenaikan laju pertumbuhan akibat hujan mengubah lintasan populasi menuju daya dukung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji perubahan trajektori hama ketika musim hujan menaikkan laju r sebesar 20%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung ulang N(4) pada r = 0,6/minggu.</li>
    <li>Bandingkan selisih jumlah hama terhadap kondisi normal.</li>
    <li>Tentukan apakah jadwal pemantauan mingguan perlu dipercepat.</li>
    <li>Catat pengaruh musuh alami terhadap penurunan K.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran parameter r yang tampak kecil berlipat ganda secara eksponensial pada fase awal kurva S (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada r = 0,6/minggu dan t = 4: N(4) = 2.000 / (1 + 9 * exp(-2,4)) = 2.000 / (1 + 9 * 0,09072) = 1.101,0 ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan r sebesar 20% membuat populasi minggu ke-4 melompat sekitar 200 ekor lebih tinggi dan melewati titik tengah K/2 lebih cepat. Latihan: Laju pertumbuhan awal 0,5 per minggu meningkat 20 persen saat musim hujan; hitung laju baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Skenario mengubah laju pertumbuhan saja dan tidak menghitung biaya intervensi atau protokol pengendalian terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang disiplin kepekaan parameter dari Buku 07.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap laju pertumbuhan r selalu konstan di segala musim cuaca.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi pengendalian terpadu</h3></summary>

  <p><strong>Catatan:</strong> Pengendalian terpadu mengaitkan pengamatan berkala dengan keputusan tindakan yang berbasis ambang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun protokol pengamatan dan tindakan sederhana bagi kelompok tani.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lakukan pemantauan sampel setiap minggu di awal musim.</li>
    <li>Tetapkan batas pemicu tindakan yang tegas.</li>
    <li>Utamakan metode ramah lingkungan saat populasi masih rendah.</li>
    <li>Catat hasil pengamatan untuk memperbaiki perkiraan r musim depan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengelolaan hama berbasis model menekan biaya sekaligus menjaga kelestarian ekosistem lahan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Protokol: pantau -> bandingkan terhadap ambang K/2 -> tindak tepat waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan jadwal berbasis data pengamatan menggantikan penyemprotan rutin berlebih. Latihan: Kelompok tani mencatat 900 ekor pada minggu keempat dan ambang tindakan ditetapkan 1.000 ekor; tentukan waktu pengamatan berikutnya dalam protokol mingguan.</p>

  <h4>Batas Cakupan</h4>
  <p>Protokol mencakup pengamatan dan pemicu tindakan, bukan penurunan matematis populasi atau penetapan ambang ekonomi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian kasus sektor tunggal (Bab 2-9) sebelum integrasi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencatatan populasi pasca-tindakan untuk menilai keberhasilan intervensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Memadukan dua model</h2></summary>

<p><strong>Catatan:</strong> Merangkai keluaran dari satu model sebagai masukan model kedua untuk menjawab keputusan operasional yang saling terkait.</p>

  <details>
  <summary><h3>A. Pola rantai model berurutan</h3></summary>

  <p><strong>Catatan:</strong> Frekuensi pemesanan EOQ menjadi masukan jadwal armada dengan satuan waktu yang tetap konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan dua model berbeda secara berurutan (pipeline) tanpa kehilangan konsistensi satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan keluaran model pertama memiliki satuan yang sama dengan masukan model kedua.</li>
    <li>Menandai asumsi baru yang muncul saat dua model dirangkai.</li>
    <li>Menghindari memutus aliran informasi penting antar tahap.</li>
    <li>Menguji keseimbangan hasil di titik sambung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi model berurutan memungkinkan sistem yang kompleks dipecah menjadi modul sederhana yang mudah diaudit (Dym, 2004; Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Model 1 (EOQ apotek) -> frekuensi pesan N -> Model 2 (jadwal truk angkutan mingguan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika EOQ apotek menghasilkan 6,3 pesanan/tahun (tiap 58 hari), hasil itu menjadi masukan frekuensi kirim dalam jadwal armada gudang. Latihan: Apotek memesan 6,3 kali per tahun dengan jarak 58 hari; tentukan frekuensi kirim tahunan yang diteruskan ke jadwal armada.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis hanya menghubungkan keluaran dan masukan berurutan, bukan mengoptimalkan persediaan maupun rute transportasi secara bersamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka latihan penggabungan model pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua model yang memakai satuan waktu harian dan bulanan tanpa konversi.</p>

  </details>

  <details>
  <summary><h3>B. Model persediaan dan transportasi bersama</h3></summary>

  <p><strong>Catatan:</strong> Biaya angkut tetap menambah biaya pesan efektif sehingga ukuran lot EOQ berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menimbang tarik-menarik antara penghematan biaya simpan gudang dan biaya pengiriman truk penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung biaya total gabungan: pesan + simpan + ongkos kirim.</li>
    <li>Mengevaluasi apakah menaikkan ukuran pesan demi truk penuh lebih hemat.</li>
    <li>Memeriksa ruang penyimpanan fisik apotek.</li>
    <li>Memilih ukuran kirim gabungan yang meminimalkan total biaya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optimasi terpadu sering memberi biaya total lebih rendah dibandingkan mengoptimalkan persediaan dan truk secara terpisah (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>TC_gab = (D/Q)*S + (Q/2)*H + (D/Q)*C_truk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ongkos truk tetap Rp400.000 per kirim digabung ke S = Rp150.000, maka S efektif naik menjadi Rp550.000 dan Q* meningkat untuk menekan frekuensi kirim. Latihan: Biaya pesan Rp150.000 dan ongkos truk Rp400.000 per kirim; hitung S efektif dan jelaskan arah perubahan Q*.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap ongkos truk tetap untuk setiap kiriman dan tidak mencakup kendala kapasitas kendaraan atau optimasi rute.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 2 dan Bab 3 dalam satu keputusan bisnis nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya meminimalkan biaya apotek sehingga ongkos armada distribusi melonjak dua kali lipat.</p>

  </details>

  <details>
  <summary><h3>C. Model harga tiket dan antrean penumpang</h3></summary>

  <p><strong>Catatan:</strong> Perubahan tarif memengaruhi permintaan, utilisasi layanan, dan kebutuhan kursi armada secara bersamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan tarif tiket dengan volume penumpang yang memengaruhi kepadatan antrean dan kursi armada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan Q(p) dari model harga sebagai laju kedatangan lambda pada model antrean.</li>
    <li>Periksa utilisasi kursi/loket pada setiap skenario tarif.</li>
    <li>Cari tarif yang menyeimbangkan pendapatan dan waktu tunggu maksimum.</li>
    <li>Uji skenario jam puncak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengaitan permintaan berbasis harga dengan antrean membantu pengelola mengatur kapasitas tanpa kejutan kemacetan (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>lambda(p) = Q(p) / jam_operasi; cek rho = lambda(p) / mu kurang dari 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan tarif dari Rp30.000 ke Rp20.000 menaikkan penumpang 50%, sehingga kapasitas layanan harus diperiksa agar waktu tunggu tidak meledak. Latihan: Tarif turun dari Rp30.000 menjadi Rp20.000 dan penumpang bertambah 50%; tentukan pemeriksaan kapasitas layanan yang perlu dilakukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Model tidak menetapkan tarif optimal atau ukuran armada, yang dibahas terpisah dari hubungan tarif dan antrean.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4 dan Bab 8 secara kuantitatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan promosi tarif murah tanpa memeriksa apakah loket dan armada sanggup melayani lonjakan penumpang.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga perambatan ketidakpastian</h3></summary>

  <p><strong>Catatan:</strong> Ketidakpastian permintaan dapat diperbesar oleh sensitivitas utilisasi dan waktu tunggu pada model lanjutan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari bahwa galat kecil pada model pertama dapat membesar ketika masuk ke model kedua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalankan uji skenario rendah, dasar, dan tinggi dari model pertama.</li>
    <li>Teruskan ketiga skenario tersebut ke model kedua.</li>
    <li>Amati lebar rentang keluaran akhir.</li>
    <li>Tambahkan margin pengaman pada keputusan yang paling peka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis perambatan galat mencegah keyakinan berlebih terhadap keluaran akhir sistem model terpadu (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang akhir = [M2(M1_rendah), M2(M1_tinggi)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika perkiraan permintaan Q(p) meleset +-10%, maka utilisasi loket rho dan waktu tunggu W_q dapat bergeser jauh lebih lebar dari +-10%. Latihan: Jika permintaan diperkirakan 100 orang per jam dengan galat 10%, hitung rentang permintaan dan jelaskan dampaknya pada rho.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan membatasi diri pada perambatan galat antarmodel, bukan estimasi distribusi probabilitas atau analisis sensitivitas lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan disiplin kepekaan Buku 07 ke sistem dua model.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya meneruskan satu angka rata-rata dari model pertama tanpa menguji batas atas-bawahnya.</p>

  </details>

  <details>
  <summary><h3>E. Mendokumentasikan antarmuka antar model</h3></summary>

  <p><strong>Catatan:</strong> Kontrak antarmuka menetapkan format, satuan, waktu kirim, serta penanggung jawab data penghubung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis kontrak input-output singkat di titik sambung agar tim berbeda mudah bekerja sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat nama variabel, satuan, rentang valid, dan pemilik setiap modul.</li>
    <li>Tetapkan jadwal pembaruan data agar model kedua tidak memakai angka basi.</li>
    <li>Sertakan satu contoh uji sambungan lengkap.</li>
    <li>Catat batasan jika salah satu model diganti versi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi antarmuka yang jelas menjaga keandalan sistem pemodelan lintas departemen (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format kontrak: Nama | Satuan | Sumber | Rentang Aman | Frekuensi Pembaruan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim pemasaran mengirim Q(p) per jam dalam format bulat ke tim operasi armada setiap awal pekan. Latihan: Tim pemasaran mengirim ramalan 240 penumpang per jam setiap Senin; rumuskan data yang harus diterima tim operasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian hanya mencakup pertukaran data antartim, bukan desain basis data atau pemilihan model operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bekal koordinasi studi kasus kota kecil di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan dua lembar kerja tanpa dokumentasi satuan yang seragam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum studi kasus</h2></summary>

<p><strong>Catatan:</strong> Mengenali kesalahan klasik yang sering merusak mutu rekomendasi studi kasus lintas bidang.</p>

  <details>
  <summary><h3>A. Salah memilih kelas model untuk masalah</h3></summary>

  <p><strong>Catatan:</strong> Pemilihan kelas model harus mencerminkan variasi waktu dan kedatangan yang memicu antrean.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari penggunaan model statis atau rata-rata untuk sistem yang dipengaruhi antrean atau dinamika waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waspada bila keputusan dipengaruhi variabilitas kedatangan atau akumulasi stok.</li>
    <li>Bandingkan asumsi dasar model dengan ciri nyata masalah.</li>
    <li>Gunakan model sederhana yang tepat sasaran, bukan model rumit yang salah kelas.</li>
    <li>Verifikasi kembali apakah tujuan keputusan sudah terwakili.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan formulasi (memecahkan masalah yang salah) jauh lebih berbahaya daripada kesalahan hitung aritmetika (Dym, 2004; Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: apakah ada stok/tunggu? Gunakan EOQ/antrean. Apakah ada batas sumber daya? Gunakan alokasi/optimasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menilai kecukupan loket klinik hanya dari rata-rata pasien harian mengabaikan lonjakan jam pagi yang memicu antrean panjang. Latihan: Klinik menerima 90 pasien sehari, termasuk 30 pasien pada jam pertama; tentukan apakah rata-rata harian cukup untuk menilai antrean pagi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokusnya mengenali ketidakcocokan kelas model, bukan menghitung parameter antrean atau merancang jadwal klinik.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat keterampilan memilih model pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai regresi linear untuk memodelkan penjadwalan truk berkapasitas.</p>

  </details>

  <details>
  <summary><h3>B. Mengabaikan kendala operasional tersembunyi</h3></summary>

  <p><strong>Catatan:</strong> Kapasitas ruang, jam operasi, dan keselamatan dapat membatasi solusi matematis yang tampak layak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan batasan praktis seperti jam buka, ruang simpan, atau aturan keselamatan yang belum masuk persamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Wawancarai operator lapangan sebelum mengunci daftar kendala.</li>
    <li>Periksa batas gudang, jam kerja kru, dan waktu bongkar muat.</li>
    <li>Uji apakah solusi matematika benar-benar bisa dilaksanakan di dunia nyata.</li>
    <li>Tambahkan kendala baru bila ditemukan hambatan fisik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi optimal matematis menjadi tidak berguna apabila melanggar aturan operasional di lapangan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek: kapasitas fisik, batas waktu, aturan kerja, standar keselamatan, ketersediaan dana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>EOQ merekomendasikan 500 kotak obat tetapi lemari pendingin apotek hanya muat 250 kotak. Latihan: EOQ menyarankan 500 kotak obat, sedangkan lemari pendingin menampung 250; tentukan batas jumlah yang dapat disimpan sekaligus.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh membahas kendala kapasitas penyimpanan, bukan penghitungan ulang EOQ atau penetapan stok pengaman.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kegagalan rekomendasi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim jadwal pengangkutan malam tanpa mengecek larangan truk berat masuk pusat kota.</p>

  </details>

  <details>
  <summary><h3>C. Mengoptimalkan satu bagian dengan merugikan sistem</h3></summary>

  <p><strong>Catatan:</strong> Penghematan satu unit perlu dibandingkan dengan biaya dan dampaknya pada keseluruhan sistem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari sub-optimasi ketika satu unit menghemat biaya namun membebani unit lain lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur dampak biaya dan waktu pada keseluruhan organisasi.</li>
    <li>Periksa efek samping keputusan terhadap pelanggan dan pemasok.</li>
    <li>Gunakan metrik total sistem saat menggabungkan dua unit.</li>
    <li>Diskusikan trade-off secara terbuka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perspektif sistemik mencegah kemenangan lokal yang merugikan kinerja keseluruhan organisasi (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bersih = Manfaat Unit A - Beban Tambahan Unit B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengurangi jumlah dokter paruh waktu menghemat gaji klinik namun membuat antrean meledak sehingga pasien berpindah ke tempat lain. Latihan: Klinik menghemat Rp2.000.000 per bulan dengan mengurangi dokter, tetapi kehilangan pasien senilai Rp3.000.000; hitung dampak bersihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis menyoroti suboptimasi antarunit, bukan menentukan jumlah dokter optimal melalui model antrean.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya integrasi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi kinerja gudang semata dari biaya simpan tanpa menghitung biaya kekurangan stok toko.</p>

  </details>

  <details>
  <summary><h3>D. Menyajikan hasil tanpa baseline dan risiko</h3></summary>

  <p><strong>Catatan:</strong> Hasil optimasi perlu disandingkan dengan kondisi dasar dan risiko agar manfaatnya dapat dinilai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya melaporkan angka optimal sendirian tanpa pembanding maupun batasan ketidakpastian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu tampilkan perbandingan kondisi saat ini (baseline) vs usulan baru.</li>
    <li>Sertakan skenario pesimistis saat parameter kunci berubah.</li>
    <li>Nyatakan asumsi paling rentan secara jujur.</li>
    <li>Sediakan rencana cadangan bila realitas menyimpang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan yang bijak membutuhkan perbandingan manfaat relatif dan kesadaran risiko (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga kolom wajib: Baseline | Usulan Model | Skenario Risiko.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melaporkan jarak rute sampah 57 km tanpa menyebut rute lama 68 km membuat pimpinan tidak melihat penghematan 16,2%. Latihan: Rute baru sepanjang 57 km menggantikan rute lama 68 km; hitung penghematan jarak dalam kilometer dan persentase.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan mencakup pelaporan pembanding dan risiko, bukan pemodelan ulang rute atau pengukuran ketidakpastian statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penyusunan ringkasan eksekutif Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan satu angka tunggal dengan klaim pasti tanpa margin cadangan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa tinjauan studi kasus</h3></summary>

  <p><strong>Catatan:</strong> Audit sebelum presentasi memeriksa kesesuaian tujuan, data, asumsi, hasil, dan batas penerapan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai lima pertanyaan cepat untuk memeriksa kesehatan setiap studi kasus sebelum dipresentasikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Apakah tujuan keputusan dan pemangku kepentingan sudah jelas?</li>
    <li>Apakah kelas model sesuai struktur masalah?</li>
    <li>Apakah seluruh satuan dan kendala fisik sudah diperiksa?</li>
    <li>Apakah hasil sudah dibandingkan terhadap baseline?</li>
    <li>Apakah rekomendasi disertai batas berlaku dan risiko?</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinjauan akhir berbasis daftar periksa memangkas kesalahan berulang pada proyek lintas bidang (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai [SIAP] atau [REVISI] untuk setiap pertanyaan sebelum presentasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 8 kasus di Buku 08 dapat diaudit cepat dengan lima pertanyaan tersebut. Latihan: Delapan kasus Buku 08 akan dipresentasikan; tentukan jumlah kasus yang perlu melewati lima pertanyaan audit sebelum paparan.</p>

  <h4>Batas Cakupan</h4>
  <p>Bagian ini merangkum pemeriksaan mutu studi kasus, bukan menggantikan validasi teknis khusus tiap model.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan kesalahan umum sebelum rangkaian latihan Bab 12-14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempresentasikan hasil hitungan pertama tanpa tinjauan menyeluruh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan memilih model utama</h2></summary>

<p><strong>Catatan:</strong> Melatih ketepatan memilih keluarga model utama dari deskripsi masalah nyata sebelum mulai menghitung.</p>

  <details>
  <summary><h3>A. Latihan kasus layanan dan antrean</h3></summary>

  <p><strong>Catatan:</strong> Rasio kedatangan terhadap pelayanan membantu membedakan antrean acak dari jadwal layanan tetap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan masalah penjadwalan tetap dari masalah antrean acak pada loket publik dan klinik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi apakah kedatangan pelanggan bersifat acak.</li>
    <li>Ukur laju kedatangan dan laju layanan.</li>
    <li>Pilih model antrean M/M/1 atau penjadwalan deterministik.</li>
    <li>Tuliskan satu asumsi utama yang wajib diuji.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan memilih model antrean menghindari perkiraan waktu tunggu yang terlalu optimistis (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kedatangan acak dan ada waktu tunggu -> model antrean; jika jadwal pasti -> analisis kapasitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus antrean loket pajak dengan kedatangan 18 warga/jam dan layanan 20 warga/jam (rho = 0,90) harus dianalisis dengan model antrean, bukan rata-rata tetap. Latihan: Loket menerima 18 warga per jam dan melayani 20 warga per jam; hitung rho dan pilih pendekatan analisis yang sesuai.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan memilih model antrean atau jadwal, bukan menghitung waktu tunggu terperinci maupun merancang jumlah loket.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman dari Bab 1B dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rho = 0,90 aman karena masih di bawah 100% tanpa menghitung waktu tunggu.</p>

  </details>

  <details>
  <summary><h3>B. Latihan kasus stok dan pembelian</h3></summary>

  <p><strong>Catatan:</strong> Pola permintaan menentukan kecocokan EOQ kontinu atau model persediaan satu periode.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan memakai EOQ sederhana vs pemesanan berbasis jadwal tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa kestabilan permintaan dan masa simpan barang.</li>
    <li>Identifikasi biaya pesan tetap dan biaya simpan per unit.</li>
    <li>Pilih EOQ bila permintaan relatif stabil dan barang tahan lama.</li>
    <li>Pertimbangkan stok pengaman bila waktu tunggu tidak pasti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan model persediaan yang sesuai mencegah penumpukan modal maupun kekosongan barang (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Permintaan stabil + biaya pesan tetap -> EOQ; permintaan acak -> EOQ + stok pengaman (ROP).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembelian kertas cetak kantor cocok memakai EOQ; pembelian roti harian memerlukan model persediaan satu periode (newsvendor). Latihan: Kantor memakai 1.200 rim kertas setahun, sedangkan toko membuang roti tak terjual setiap malam; pilih model untuk masing-masing barang.</p>

  <h4>Batas Cakupan</h4>
  <p>Soal membedakan kelas model persediaan, bukan menghitung kuantitas pesan atau ramalan permintaan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang kriteria kasus apotek Bab 3 pada konteks berbeda.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus EOQ tahunan untuk produk makanan segar yang basi dalam dua hari.</p>

  </details>

  <details>
  <summary><h3>C. Latihan kasus alokasi sumber daya</h3></summary>

  <p><strong>Catatan:</strong> Batas minimum dan manfaat relatif membentuk struktur alokasi sumber daya yang dapat dimodelkan secara linear.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali struktur program linear dan alokasi prioritas pada masalah pembagian anggaran atau air.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi sumber daya terbatas yang harus dibagi.</li>
    <li>Tentukan fungsi manfaat linear yang ingin dimaksimalkan.</li>
    <li>Tuliskan minimal dua kendala kapasitas atau kebutuhan minimum.</li>
    <li>Verifikasi apakah tujuan mencakup unsur keadilan minimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model alokasi linear cocok ketika manfaat dan pemakaian sumber daya sebanding dengan jumlah unit (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk umum: Maksimalkan Z = sum(b_i x_i) dengan sum(a_i x_i) &le; B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membagi anggaran beasiswa atau pasokan air irigasi memakai batas minimum per wilayah lalu prioritas manfaat tertinggi. Latihan: Dua wilayah menerima sedikitnya 100 unit air, sedangkan sisa 300 unit dialokasikan ke wilayah dengan manfaat 5 dan 3 poin per unit; tentukan prioritas alokasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan mengenali struktur alokasi, bukan menyelesaikan persoalan dengan banyak kendala atau merancang kebijakan pemerataan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan pola alokasi air Bab 5 ke kasus sumber daya lain.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai optimasi tanpa batas minimum sehingga sebagian wilayah tidak terlayani.</p>

  </details>

  <details>
  <summary><h3>D. Latihan kasus tarif dan pertumbuhan</h3></summary>

  <p><strong>Catatan:</strong> Bentuk hubungan variabel membedakan optimasi tarif kuadratik dari pertumbuhan populasi logistik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan masalah optimasi harga kuadratik dari dinamika pertumbuhan logistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek apakah variabel kunci adalah waktu (pertumbuhan) atau harga (permintaan).</li>
    <li>Gunakan fungsi permintaan linear + laba kuadratik untuk tarif.</li>
    <li>Gunakan kurva logistik untuk populasi atau adopsi produk terbatas.</li>
    <li>Tentukan batas domain yang masuk akal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengenali bentuk hubungan fungsional membantu memilih rumus cepat yang tetap bermakna secara fisik (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Harga-permintaan -> laba kuadratik; populasi terbatas -> kurva logistik S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penetapan harga tiket acara memakai optimasi kuadratik; perkiraan penyebaran hama memakai kurva logistik. Latihan: Tiket acara menghasilkan pendapatan berdasarkan harga dan jumlah pembeli, sedangkan hama tumbuh menuju daya dukung 1.000 ekor; pilih model untuk tiap kasus.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membedakan bentuk model, bukan mengestimasi parameter harga atau laju pertumbuhan hama.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan pola Bab 8 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai garis lurus untuk memproyeksikan populasi hama selama setahun penuh.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan keputusan pemilihan model</h3></summary>

  <p><strong>Catatan:</strong> Alasan pemilihan dan alternatif pembanding memperjelas kecocokan model terhadap struktur masalah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel ringkas alasan pemilihan model utama beserta satu alternatif pembanding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan ciri masalah, model utama, alasan memilih, dan risiko asumsi.</li>
    <li>Tulis satu alasan singkat mengapa model alternatif tidak dipilih.</li>
    <li>Gunakan bahasa jelas agar mudah ditinjau tim.</li>
    <li>Verifikasi bahwa satuan masukan utama sudah tersedia.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi alasan pemilihan model menjaga transparansi analisis sejak langkah pertama (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format tabel: Kasus | Model Terpilih | Alasan Kunci | Asumsi Rentan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemilihan model yang tepat sejak awal menghemat separuh waktu pengerjaan studi kasus. Latihan: Permintaan loket rata-rata 18 orang per jam dengan lonjakan pagi; tentukan model utama dan satu alternatif pembanding beserta alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan membatasi perbandingan pada model utama dan alternatif, bukan menyusun katalog seluruh metode yang tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca ke latihan memadukan dua model di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung tanpa menuliskan alasan pemilihan model.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan memadukan model</h2></summary>

<p><strong>Catatan:</strong> Mempraktikkan perhitungan rangkaian dua model secara langsung dari keluaran pertama hingga rekomendasi gabungan.</p>

  <details>
  <summary><h3>A. Latihan EOQ digabung ongkos kirim</h3></summary>

  <p><strong>Catatan:</strong> Penambahan ongkos kirim pada biaya pesan menaikkan Q* dan mengurangi frekuensi pengiriman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan ukuran pesan optimal saat biaya pengiriman tetap ditambahkan ke biaya pesan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung Q* awal hanya dengan biaya administrasi pesan S = Rp150.000.</li>
    <li>Hitung Q* baru dengan biaya gabungan S_eff = Rp150.000 + Rp400.000 = Rp550.000.</li>
    <li>Bandingkan frekuensi pesan dan total biaya tahunan.</li>
    <li>Periksa kecukupan ruang simpan gudang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyatukan biaya pesan dan kirim dalam parameter S efektif memperlihatkan dampak nyata koordinasi logistik (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Q*_gab = sqrt(2 * 1.200 * 550.000 / 10.000) = sqrt(132.000) = 363,3 unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ukuran pesan optimal naik dari 190 unit menjadi sekitar 363 unit (dibulatkan 360 unit), menurunkan frekuensi kirim dari 6,3 menjadi 3,3 kali/tahun. Latihan: Q* awal 190 unit dan berubah menjadi sekitar 363 unit setelah biaya angkut dimasukkan; hitung frekuensi baru jika permintaan tahunan 1.200 unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap permintaan dan biaya per kiriman tetap, tanpa diskon kuantitas atau batas muatan truk.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji konsep Bab 10B secara numerik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung biaya pesan dan biaya truk secara terpisah lalu mengira keduanya saling bebas.</p>

  </details>

  <details>
  <summary><h3>B. Latihan tarif tiket digabung kapasitas antrean</h3></summary>

  <p><strong>Catatan:</strong> Tarif rendah dapat menaikkan permintaan hingga utilisasi loket mengancam kelancaran layanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah tarif tiket rendah yang menarik banyak penumpang tetap layak bagi kapasitas loket.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung jumlah penumpang harian Q(p) pada p = 20, p = 25, dan p = 30.</li>
    <li>Bagi Q(p) dengan 10 jam operasi untuk mendapat laju kedatangan lambda.</li>
    <li>Hitung utilisasi rho dan waktu tunggu W_q bila laju layanan mu = 65 orang/jam.</li>
    <li>Pilih tarif yang menjaga W_q &le; 10 menit dengan laba tertinggi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan harga dan kualitas layanan tercapai ketika tambahan laba tidak menghancurkan waktu tunggu (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada p=20 -> Q=600 -> lam=60 -> rho=0,923; pada p=25 -> Q=500 -> lam=50 -> rho=0,769; pada p=30 -> Q=400 -> lam=40 -> rho=0,615.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tarif p = 20 memicu antrean padat (rho = 0,923), sedangkan p = 25 dan p = 30 menjaga layanan tetap lancar dan nyaman. Latihan: Pada tarif Rp20, rho mencapai 0,923, sedangkan tarif Rp25 dan Rp30 menjaga layanan lebih lancar; pilih tarif yang memenuhi batas rho 0,85.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan membandingkan kelayakan kapasitas, bukan memaksimalkan laba atau mengestimasi kurva permintaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji integrasi Bab 10C dengan angka nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih tarif p = 20 semata karena penumpang terbanyak tanpa melihat kemacetan loket.</p>

  </details>

  <details>
  <summary><h3>C. Latihan populasi hama digabung jadwal semprot</h3></summary>

  <p><strong>Catatan:</strong> Trajektori logistik membantu menentukan waktu intervensi sebelum populasi hama melewati ambang kritis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan berapa kali intervensi diperlukan sepanjang musim berdasarkan trajektori logistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksikan populasi hama mingguan tanpa tindakan.</li>
    <li>Terapkan pengurangan 60% saat populasi mendekati ambang 1.000 ekor.</li>
    <li>Hitung kembali pertumbuhan dari populasi sisa.</li>
    <li>Catat total biaya intervensi sepanjang musim tanam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan model dinamika populasi dengan aturan keputusan ambang menghasilkan jadwal tindakan yang adaptif (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat N mencapai ~902 ekor (minggu 4), pangkas 60% -> sisa ~361 ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan satu intervensi terarah pada minggu ke-4, laju pertumbuhan tertekan jauh di bawah titik kritis hingga akhir musim. Latihan: Populasi hama diperkirakan mencapai ambang 800 ekor pada minggu keempat; tentukan waktu intervensi yang diuji dalam skenario.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan mengaitkan pertumbuhan dengan jadwal semprot, bukan membahas dosis pestisida atau dampak ekologis.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 9 menjadi aturan operasi musiman.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan penyemprotan berkala kaku tanpa memperhatikan ukuran populasi aktual.</p>

  </details>

  <details>
  <summary><h3>D. Mengecek konsistensi satuan di titik sambung</h3></summary>

  <p><strong>Catatan:</strong> Keseragaman satuan pada titik sambung mencegah kesalahan skala dalam perhitungan model berikutnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kembali bahwa seluruh variabel penghubung pada ketiga latihan telah seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek satuan waktu (jam vs hari vs tahun) pada tiap sambungan.</li>
    <li>Cek satuan jumlah (unit vs dus vs orang).</li>
    <li>Cek satuan uang (ribuan vs satuan penuh).</li>
    <li>Catat satu baris verifikasi di akhir tiap latihan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi titik sambung menghilangkan risiko kesalahan skala faktor 10 atau 1.000 (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh: Q(p) orang/hari dibagi 10 jam/hari = lambda orang/jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengecekan satuan memastikan angka 600 orang/hari tidak salah dimasukkan sebagai 600 orang/jam ke rumus antrean. Latihan: Data kedatangan 600 orang per hari harus dipakai dalam model per jam selama 10 jam operasi; tentukan laju per jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan terbatas pada konversi satuan, bukan validasi data sumber atau pemilihan model antrean.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin verifikasi sebelum masuk soal cerita besar Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyambung angka dari dua tabel berbeda tanpa menulis satuannya.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun kesimpulan gabungan</h3></summary>

  <p><strong>Catatan:</strong> Kesimpulan gabungan menghubungkan pilihan keputusan dengan kinerja layanan dan hasil finansial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum hasil latihan dua model dalam dua kalimat keputusan yang padat dan mudah ditindaklanjuti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nyatakan rekomendasi akhir untuk kedua variabel keputusan sekaligus.</li>
    <li>Sebutkan manfaat gabungan dibandingkan keputusan terpisah.</li>
    <li>Tulis satu risiko utama bila asumsi sambungan bergeser.</li>
    <li>Simpan hasil sebagai templat untuk studi kasus akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpulan terpadu menekankan sinergi keputusan lintas unit kerja (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format: Kombinasi (Keputusan A, Keputusan B) menghasilkan dampak X dengan syarat Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi tarif Rp25.000 dan jam layanan normal menjaga utilisasi di 77% sekaligus menghasilkan laba harian Rp7.500.000. Latihan: Tarif Rp25.000 menghasilkan utilisasi 77% dan laba harian Rp7.500.000; susun keputusan singkat tentang tarif dan kelancaran layanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan tidak mengulang derivasi kedua model atau menyatakan keputusan berlaku di luar asumsi kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca menuju soal cerita terminal barang Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis dua simpulan terpisah yang saling bertentangan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita terminal barang</h2></summary>

<p><strong>Catatan:</strong> Memecahkan soal cerita kompleks tentang pengelolaan terminal barang yang menggabungkan antrean truk, jadwal pengiriman, dan persediaan.</p>

  <details>
  <summary><h3>A. Memahami persoalan terminal barang</h3></summary>

  <p><strong>Catatan:</strong> Terminal barang menggabungkan antrean bongkar muat, jadwal kedatangan, dan kapasitas gudang transit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak masalah kepadatan antrean bongkar muat, jadwal kiriman harian, dan batas ruang gudang transit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat laju kedatangan truk per jam dan kapasitas dermaga bongkar muat.</li>
    <li>Catat volume barang masuk dan keluar per hari.</li>
    <li>Identifikasi biaya tunggu truk (demurrage) dan biaya simpan transit.</li>
    <li>Tetapkan target waktu tunggu maksimum di terminal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terminal barang adalah sistem nyata multi-komponen di mana antrean truk dan aliran persediaan saling memengaruhi langsung (Albright & Fox, 2019; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Data inti: lam = 8 truk/jam, mu = 10 truk/jam (rho = 0,80), biaya tunggu Rp150.000/jam/truk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan rho = 0,80, rata-rata antrean L_q = 3,2 truk dan waktu tunggu W_q = 24 menit per truk. Latihan: Terminal memiliki rho 0,80, L_q 3,2 truk, dan W_q 24 menit; nyatakan indikator kepadatan antrean yang perlu dipantau.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan masalah tidak menghitung biaya tunggu atau perubahan kapasitas alat, yang dibahas pada bagian tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan pola Bab 2, Bab 3, dan Bab 4 dalam satu skenario logistik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kinerja terminal hanya dari volume tonase harian tanpa menghitung waktu antre truk.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung biaya antrean truk harian</h3></summary>

  <p><strong>Catatan:</strong> Biaya tunggu per jam dikalikan total durasi antrean untuk menaksir kerugian harian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi waktu tunggu antrean menjadi biaya kerugian nyata bagi operator armada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalikan jumlah truk per hari dengan rata-rata jam tunggu antre.</li>
    <li>Kalikan total jam tunggu dengan biaya tunggu per jam.</li>
    <li>Bandingkan biaya tunggu terhadap biaya menambah petugas bongkar muat.</li>
    <li>Identifikasi jam sibuk paling padat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah menit antre menjadi rupiah memudahkan pengambilan keputusan investasi dermaga atau shift tambahan (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 80 truk/hari (10 jam operasi), total antre = 80 * (24/60) = 32 jam-truk/hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada biaya tunggu Rp150.000/jam, total kerugian antrean mencapai Rp4.800.000/hari. Latihan: Biaya tunggu Rp150.000 per jam dan total durasi antrean 32 jam sehari; hitung kerugian harian operator.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan tarif tunggu seragam dan tidak memasukkan biaya bahan bakar atau keterlambatan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan metrik teknis antrean ke analisis biaya dampak Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya tunggu sopir dan bahan bakar karena tidak tercatat di pos kas langsung.</p>

  </details>

  <details>
  <summary><h3>C. Mengevaluasi perbaikan laju bongkar muat</h3></summary>

  <p><strong>Catatan:</strong> Kenaikan laju bongkar muat dapat menurunkan waktu tunggu serta kerugian antrean harian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji dampak penambahan alat bantu bongkar muat yang menaikkan mu dari 10 menjadi 12 truk/jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung ulang rho, L_q, dan W_q pada mu = 12.</li>
    <li>Hitung biaya tunggu harian yang baru.</li>
    <li>Bandingkan penghematan biaya tunggu terhadap biaya sewa alat bantu.</li>
    <li>Pastikan ruang gudang transit cukup menampung aliran barang lebih cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan kapasitas bongkar muat sebesar 20% dapat memangkas antrean lebih dari separuhnya (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada lam = 8, mu = 12: rho = 0,667; L_q = 1,33 truk; W_q = 10,0 menit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tunggu turun dari 24 menit menjadi 10 menit, memangkas kerugian tunggu dari Rp4.800.000 menjadi Rp2.000.000/hari (hemat Rp2.800.000/hari). Latihan: Laju pelayanan naik dari 10 menjadi 12 truk per jam, waktu tunggu turun dari 24 menjadi 10 menit, dan biaya tunggu Rp150.000 per jam; hitung penghematan harian untuk 20 truk.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi mengisolasi perubahan laju pelayanan, tanpa memasukkan biaya alat bantu atau variasi kedatangan truk.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai ekonomis pemodelan pada keputusan investasi operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli alat bantu mahal tanpa mengecek apakah gudang belakang siap menampung barang lebih cepat.</p>

  </details>

  <details>
  <summary><h3>D. Menyelaraskan jadwal kedatangan pemasok</h3></summary>

  <p><strong>Catatan:</strong> Penggabungan slot truk dan kapasitas bongkar mengendalikan antrean kedatangan sepanjang hari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan slot janji temu truk agar kedatangan tidak menumpuk di pagi hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan pembagian slot kedatangan rata per jam.</li>
    <li>Sediakan jalur khusus untuk muatan kecil berwaktu bongkar singkat.</li>
    <li>Uji apakah penjadwalan mengurangi kebutuhan lembur.</li>
    <li>Pantau kepatuhan waktu tiba truk setiap pekan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meratakan kurva kedatangan adalah cara hemat biaya untuk menekan lonjakan antrean di jam sibuk (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target: kedatangan puncak tidak melampaui 85% kapasitas bongkar dermaga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengombinasikan slot kedatangan dengan alat bantu bongkar menjaga waktu tunggu stabil di bawah 10 menit sepanjang hari. Latihan: Terminal menerima 24 truk dalam delapan jam; tentukan pembagian slot agar waktu tunggu rata-rata tidak melebihi 10 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap durasi bongkar tetap dan tidak mencakup optimasi rute pemasok atau investasi terminal pada subbab lain.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan sinergi solusi fisik dan prosedural.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah dermaga baru tanpa menata ulang jadwal kedatangan truk.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi terpadu terminal barang</h3></summary>

  <p><strong>Catatan:</strong> Rekomendasi terminal mengaitkan aturan penjadwalan dengan ambang volume pemicu investasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun keputusan investasi dan aturan penjadwalan singkat untuk manajemen terminal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setujui sewa alat bantu bongkar muat jika biaya hariannya di bawah Rp2.800.000.</li>
    <li>Terapkan jadwal slot kedatangan pemasok.</li>
    <li>Pantau W_q aktual dan utilisasi dermaga mingguan.</li>
    <li>Evaluasi ulang bila volume harian naik di atas 95 truk/hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi berbasis angka memberi batas kelayakan biaya yang jelas bagi manajemen (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambang kelayakan investasi: biaya alat harian jauh lebih kecil dari Rp2.800.000/hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Manajemen terminal memperoleh keputusan tegas lengkap dengan batas volume yang memicu perluasan berikutnya. Latihan: Volume terminal 180 truk per hari dan kapasitas sekarang 200; tentukan keputusan penjadwalan serta ambang perluasan yang disarankan.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis mengecualikan penilaian dampak sosial dan hanya merangkum pilihan, bukan menghitung ulang model antrean.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan konteks penilaian dampak menyeluruh di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengusulkan perbaikan tanpa menyebut batas biaya maksimum yang masih menguntungkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir dampak keputusan</h2></summary>

<p><strong>Catatan:</strong> Membandingkan dampak finansial, waktu layanan, risiko, dan keadilan antar alternatif keputusan sebelum memilih opsi terbaik.</p>

  <details>
  <summary><h3>A. Matriks dampak multi-kriteria</h3></summary>

  <p><strong>Catatan:</strong> Matriks multi-kriteria membandingkan alternatif memakai bobot biaya, waktu layanan, risiko, dan kemudahan pelaksanaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan opsi berdasarkan biaya, waktu layanan, risiko, dan kemudahan pelaksanaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih 3 sampai 5 kriteria paling relevan bagi pengambil keputusan.</li>
    <li>Tampilkan angka terukur untuk setiap alternatif opsi.</li>
    <li>Gunakan satuan yang mudah dibandingkan antar baris.</li>
    <li>Tandai opsi yang mendominasi atau gagal pada kriteria wajib.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks multi-kriteria mencegah keputusan terburu-buru yang hanya mengejar satu angka saja (Dym, 2004; Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kolom baku: Opsi | Biaya | Layanan | Risiko Utama | Kemudahan Eksekusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus klinik, menambah jam administrasi mengungguli opsi membangun ruang baru dari sisi biaya maupun kecepatan pelaksanaan. Latihan: Klinik memberi bobot biaya 40, kecepatan 35, risiko 15, dan kemudahan 10; hitung skor dua opsi dengan nilai yang diberikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Bobot dianggap telah disepakati dan tidak diuji sensitivitasnya, berbeda dari analisis skenario pada subbab lain.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis perbandingan pada seluruh studi kasus sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan alternatif secara lisan tanpa menyajikannya dalam tabel sejajar.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung penghematan bersih dan waktu balik modal</h3></summary>

  <p><strong>Catatan:</strong> Penghematan bersih dan waktu balik modal menghubungkan biaya implementasi dengan arus penghematan tahunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai nilai finansial suatu perbaikan model dari penghematan tahunan dikurangi biaya implementasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung manfaat tahunan = penghematan harian x jumlah hari operasi.</li>
    <li>Kurangi biaya perawatan atau sewa alat tahunan.</li>
    <li>Hitung periode balik modal sederhana (payback) untuk investasi awal.</li>
    <li>Periksa sensitivitas terhadap penurunan manfaat 20%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis balik modal sederhana menguji apakah usulan pemodelan layak didanai dalam anggaran tahunan (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Payback = Investasi Awal / Manfaat Bersih Tahunan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penghematan BBM rute sampah 825 liter/tahun atau penghematan tunggu terminal Rp2,8 jt/hari memberi dasar ROI yang sangat kuat. Latihan: Perbaikan rute menghemat 825 liter BBM per tahun senilai Rp13.200 per liter dengan biaya implementasi Rp6 juta; hitung penghematan bersih dan waktu balik modal.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengabaikan nilai waktu uang dan pajak, serta tidak menggantikan evaluasi risiko finansial terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil matematika dengan pertimbangan anggaran.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut penghematan kotor tanpa mengurangkan biaya pelaksanaan perubahan.</p>

  </details>

  <details>
  <summary><h3>C. Dampak tidak langsung dan pihak terdampak</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan pihak terdampak menunjukkan distribusi manfaat dan beban akibat perubahan kebijakan alokasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi siapa yang diuntungkan dan siapa yang menanggung beban tambahan dari suatu kebijakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Petakan dampak ke pelanggan, pekerja, pemasok, dan masyarakat sekitar.</li>
    <li>Periksa potensi penolakan perubahan di lapangan.</li>
    <li>Rancang kompensasi atau transisi bertahap jika ada pihak dirugikan.</li>
    <li>Pastikan dampak lingkungan dan keselamatan ikut ditinjau.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis pemangku kepentingan meningkatkan peluang keberhasilan implementasi rekomendasi di dunia nyata (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek: pelanggan, staf operasional, manajemen, komunitas/lingkungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus air irigasi, batas minimum per blok melindungi petani hilir sehingga kesepakatan lebih mudah diterima semua pihak. Latihan: Kebijakan irigasi mengalihkan 12 persen pasokan ke hulu; tentukan kelompok yang diuntungkan dan usulkan perlindungan terukur bagi petani hilir.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian membatasi diri pada distribusi dampak, bukan optimasi kuantitas air atau perundingan kesepakatan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat keputusan publik pada kasus Bab 4, Bab 5, Bab 8, dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan resistensi staf ketika mengubah jadwal kerja atau rute kendaraan.</p>

  </details>

  <details>
  <summary><h3>D. Analisis skenario terbaik, dasar, dan terburuk</h3></summary>

  <p><strong>Catatan:</strong> Rentang skenario menguji ketahanan keputusan ketika biaya, permintaan, atau kinerja berubah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan rentang dampak yang realistis agar manajemen siap menghadapi ketidakpastian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung hasil keputusan pada kondisi optimis, normal, dan pesimis.</li>
    <li>Periksa apakah opsi terpilih tetap menguntungkan pada skenario pesimis.</li>
    <li>Tandai faktor eksternal mana yang paling menggoyang dampak.</li>
    <li>Siapkan indikator pemicu perubahan rencana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji ketahanan skenario (robustness check) memilih opsi yang tetap baik di berbagai kemungkinan masa depan (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga skenario: Pesimis (-15%), Dasar (0%), Optimis (+15%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika opsi alat bantu terminal tetap hemat Rp1,5 jt/hari pada skenario pesimis, keputusan itu tergolong kokoh (robust). Latihan: Alat terminal menghemat Rp2,4 juta per hari pada kondisi dasar dan Rp1,5 juta pada kondisi pesimis; nilai kelayakannya jika biaya operasi tambahan Rp1 juta per hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Skenario menggunakan asumsi yang ditetapkan, bukan probabilitas statistik atau peramalan permintaan jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi latihan kepekaan dari Buku 07 dalam format keputusan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menampilkan skenario optimis agar proposal terlihat menarik.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan trade-off utama</h3></summary>

  <p><strong>Catatan:</strong> Trade-off merangkum manfaat yang dikorbankan ketika pimpinan memilih satu sasaran kebijakan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan inti pengorbanan yang harus diterima pimpinan saat memilih opsi terbaik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebutkan dalam satu kalimat apa yang didapat dan apa yang dikorbankan.</li>
    <li>Hindari menyembunyikan biaya atau kekurangan opsi rekomendasi.</li>
    <li>Jelaskan mengapa opsi tersebut paling masuk akal saat ini.</li>
    <li>Catat opsi cadangan jika kondisi eksternal berubah tajam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kejujuran atas trade-off membangun kredibilitas analis di mata pengambil keputusan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola kalimat: Memilih opsi X memberi manfaat A dengan pengorbanan B yang masih terkendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menahan tarif tiket di Rp25.000 mengorbankan sedikit laba maksimal namun mempertahankan keterisian dan dukungan publik. Latihan: Tarif Rp25.000 menghasilkan keterisian 90 persen dan laba Rp18 juta, sedangkan tarif Rp30.000 menghasilkan keterisian 72 persen dan laba Rp21 juta; jelaskan pengorbanan tiap pilihan.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian membandingkan sasaran yang bertentangan, tanpa menghitung struktur tarif atau elastisitas permintaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan inti ringkasan eksekutif pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan opsi pilihan bebas kekurangan sama sekali.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menyusun ringkasan untuk pengambil keputusan</h2></summary>

<p><strong>Catatan:</strong> Mengubah analisis teknis yang panjang menjadi ringkasan satu halaman yang jernih, terukur, dan langsung siap diputuskan.</p>

  <details>
  <summary><h3>A. Prinsip piramida terbalik dalam pelaporan</h3></summary>

  <p><strong>Catatan:</strong> Piramida terbalik mendahulukan rekomendasi, angka dampak, lalu alasan pendukung dalam laporan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan rekomendasi utama dan angka dampak langsung di paragraf pertama laporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Awali dengan keputusan yang diusulkan dan manfaat terukurnya.</li>
    <li>Sajikan tiga alasan pendukung utama berbasis angka.</li>
    <li>Letakkan rincian rumus dan tabel panjang di lampiran.</li>
    <li>Gunakan kalimat aktif dan istilah yang dipahami pimpinan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengambil keputusan membutuhkan jawaban inti dalam 30 detik pertama sebelum memeriksa rincian bukti (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan: Rekomendasi Utama -> Dampak Kunci -> Risiko & Pengaman -> Langkah Berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan terminal barang dimulai dengan: 'Sewa alat bongkar muat dan terapkan slot jadwal untuk memangkas waktu tunggu dari 24 menjadi 10 menit.' Latihan: Waktu tunggu terminal turun dari 24 menjadi 10 menit setelah penyewaan alat; tulis kalimat pembuka yang menyebut keputusan dan dampak utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan berfokus pada urutan informasi, bukan validasi hasil model atau penyusunan laporan lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum disiplin komunikasi dari seluruh bab sebelumnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka laporan dengan tiga halaman penurunan rumus sebelum menyebut rekomendasinya.</p>

  </details>

  <details>
  <summary><h3>B. Menyajikan angka dengan skala yang tepat</h3></summary>

  <p><strong>Catatan:</strong> Pembulatan angka operasional mempertahankan makna hasil sekaligus memudahkan pembaca membandingkan skala.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membulatkan angka operasional agar bermakna dan tidak membingungkan pembaca.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bulatkan rupiah ke ribuan atau jutaan terdekat sesuai skala keputusan.</li>
    <li>Sajikan waktu tunggu dalam menit bulat atau satu desimal.</li>
    <li>Tampilkan persentase perubahan agar besar dampak terasa cepat.</li>
    <li>Sertakan satuan di setiap angka.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Presisi berlebihan pada laporan manajemen justru menurunkan kejelasan dan memberi kesan kepastian palsu (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah 'Rp1.897.366,596' menjadi 'sekitar Rp1,90 juta/tahun'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyebut penghematan jarak 16,2% (11 km/hari) jauh lebih mudah diingat daripada angka mentah dengan empat desimal. Latihan: Jarak rute turun 11,37 kilometer per hari dari total awal 70 kilometer; sajikan penghematan dalam kilometer dan persentase yang mudah dibaca.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembulatan mengikuti ketelitian data yang tersedia dan tidak membahas estimasi galat pengukuran.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan prinsip angka signifikan Buku 07 ke laporan bisnis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin seluruh digit keluaran spreadsheet ke dalam paragraf ringkasan.</p>

  </details>

  <details>
  <summary><h3>C. Menyatakan batas berlaku dan risiko secara ringkas</h3></summary>

  <p><strong>Catatan:</strong> Pernyataan batas berlaku mencantumkan asumsi permintaan, waktu tunggu, dan pemicu peninjauan ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyisipkan satu blok pendek yang memuat asumsi kunci dan kapan model wajib ditinjau ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebutkan rentang volume, tarif, atau musim yang tercakup.</li>
    <li>Tuliskan satu atau dua risiko terbesar bila asumsi berubah.</li>
    <li>Cantumkan pemicu evaluasi ulang yang terukur.</li>
    <li>Hindari bahasa menyalahkan atau terlalu teknis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan yang menyertakan batas aman membantu pimpinan memantau keberhasilan pelaksanaan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format: Berlaku untuk [rentang]; tinjau ulang jika [pemicu angka].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kebijakan stok apotek (Q=200, ROP=35) berlaku selama permintaan sekitar 100 unit/bulan dan waktu tunggu &le; 7 hari. Latihan: Apotek menetapkan Q=200 dan ROP=35 untuk permintaan 100 unit per bulan dengan waktu tunggu tujuh hari; rumuskan batas berlakunya dalam satu kalimat.</p>

  <h4>Batas Cakupan</h4>
  <p>Model menganggap parameter permintaan dan waktu tunggu stabil, tanpa membahas stok pengaman atau optimasi EOQ.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan tata kelola model Buku 07 dengan komunikasi eksekutif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan catatan batas berlaku demi membuat presentasi terlihat meyakinkan.</p>

  </details>

  <details>
  <summary><h3>D. Menutup dengan rencana tindak lanjut konkret</h3></summary>

  <p><strong>Catatan:</strong> Rencana tindak lanjut menetapkan penanggung jawab, jadwal awal, dan indikator keberhasilan terukur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan siapa mengerjakan apa, kapan dimulai, dan indikator keberhasilan pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecah pelaksanaan menjadi langkah 30 hari pertama.</li>
    <li>Tetapkan satu penanggung jawab untuk tiap tindakan.</li>
    <li>Tentukan metrik pantau mingguan atau bulanan.</li>
    <li>Sediakan jadwal tinjauan hasil awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi terbaik tidak menghasilkan nilai bila tidak diterjemahkan menjadi langkah aksi terjadwal (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel aksi: Langkah | Penanggung Jawab | Target Waktu | Indikator Sukses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji coba jadwal slot kedatangan terminal dilakukan pada 10 pemasok terbesar selama 4 minggu pertama. Latihan: Terminal akan menguji slot pada 10 pemasok selama empat minggu; tetapkan penanggung jawab dan indikator awal berupa perubahan waktu tunggu.</p>

  <h4>Batas Cakupan</h4>
  <p>Rencana dibatasi pada pelaksanaan uji coba, bukan pengadaan alat atau evaluasi investasi jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan eksekusi nyata dari studi kasus.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan dengan kalimat kabur seperti 'disarankan untuk ditindaklanjuti'.</p>

  </details>

  <details>
  <summary><h3>E. Templat ringkasan satu halaman</h3></summary>

  <p><strong>Catatan:</strong> Ringkasan satu halaman menata keputusan, bukti, asumsi, risiko, dan tindak lanjut secara ringkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan struktur baku lima kotak yang siap digunakan ulang untuk berbagai proyek pemodelan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kotak 1: Masalah & Tujuan Keputusan.</li>
    <li>Kotak 2: Rekomendasi Utama & Angka Kunci.</li>
    <li>Kotak 3: Perbandingan Baseline vs Usulan.</li>
    <li>Kotak 4: Risiko, Asumsi & Batas Berlaku.</li>
    <li>Kotak 5: Rencana Aksi & Pemantauan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Templat baku mempercepat penyusunan laporan yang konsisten lintas tim dan bidang (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi panjang total satu halaman atau sekitar 300-400 kata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh kasus dari Bab 2 hingga Bab 18 dapat dirangkum rapi dengan lima kotak ini. Latihan: Gunakan kasus apotek dengan Q=200, ROP=35, dan waktu tunggu tujuh hari untuk mengisi lima bagian ringkasan satu halaman.</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur hanya menjadi panduan penyajian lintas proyek, bukan formulir wajib atau pengganti analisis tiap bidang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi format penutup pada kajian kota kecil Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun laporan lima halaman ketika semua fakta inti muat dalam satu halaman.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan kasus lintas bidang</h2></summary>

<p><strong>Catatan:</strong> Menyintesis pola persamaan, perbedaan, dan keterhubungan di seluruh delapan kasus lintas bidang dalam Buku 08.</p>

  <details>
  <summary><h3>A. Membandingkan delapan keluarga kasus</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan keluarga kasus menyingkap pola keputusan serupa di sektor dengan kendala berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat benang merah antara angkutan, apotek, klinik, irigasi, sampah, mesin, tiket, dan hama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompokkan kasus berdasarkan tipe keputusan: alokasi, waktu tunggu, ukuran batch, tarif, atau dinamika.</li>
    <li>Catat metrik utama yang dipakai di tiap kasus.</li>
    <li>Identifikasi asumsi paling umum yang sering muncul berulang.</li>
    <li>Tunjukkan bagaimana prinsip satuan dan baseline berlaku di semuanya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sintesis lintas bidang memperlihatkan bahwa sedikit kerangka matematis dapat menyelesaikan banyak masalah berbeda (Giordano et al., 2014; Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga pola besar: keseimbangan biaya (EOQ, mesin), kapasitas & antrean (klinik, terminal, tiket), dan alokasi/rute (angkutan, air, sampah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meski konteksnya berbeda jauh, apotek dan perawatan mesin sama-sama menyeimbangkan biaya preventif terhadap risiko kekurangan/kerusakan. Latihan: Apotek mengeluarkan Rp4 juta untuk mencegah kekosongan stok, sedangkan perawatan mesin mengeluarkan Rp6 juta untuk mencegah kerusakan; identifikasi kesamaan pertimbangan keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan menyoroti pola konseptual dan tidak menyamakan satuan, parameter, atau mekanisme kausal antarmodel.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi kajian kota terpadu di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan setiap bidang sebagai pulau terpisah tanpa melihat kesamaan strukturnya.</p>

  </details>

  <details>
  <summary><h3>B. Mengidentifikasi ketergantungan antar sistem</h3></summary>

  <p><strong>Catatan:</strong> Pemetaan ketergantungan menelusuri bagaimana perubahan satu layanan memengaruhi sasaran sektor lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan bagaimana perubahan di satu sektor memicu efek domino di sektor lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Amati hubungan antara jadwal angkutan, stok gudang, dan antrean terminal.</li>
    <li>Amati hubungan antara tarif angkutan umum dan kepadatan jalan.</li>
    <li>Amati hubungan antara pertumbuhan penduduk dan beban sampah serta klinik.</li>
    <li>Tandai titik sambung paling sensitif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berpikir sistemik membantu analis mengantisipasi dampak sekunder sebelum kebijakan dijalankan (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh rantai efek: tarif bus naik -> penumpang turun -> kendaraan pribadi naik -> waktu tempuh truk sampah melambat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan hubungan sederhana mencegah kebijakan satu dinas bertabrakan dengan target dinas lain. Latihan: Pengalihan 20 persen anggaran sampah menunda perbaikan klinik; gambarkan rantai dampak dan tunjukkan sasaran layanan yang terpengaruh.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan mencatat hubungan yang relevan tanpa mengestimasi efek kausal atau menggabungkan model sektor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung peta sistem kota kecil Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun solusi terisolasi untuk satu layanan publik tanpa meninjau dampaknya ke layanan tetangga.</p>

  </details>

  <details>
  <summary><h3>C. Menyelaraskan metrik keberhasilan lintas sektor</h3></summary>

  <p><strong>Catatan:</strong> Metrik lintas sektor menyeimbangkan biaya, kecepatan, risiko, dan pemerataan dalam evaluasi bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan indikator biaya, kecepatan, risiko, dan pemerataan agar seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susun satu skor biaya atau waktu untuk efisiensi.</li>
    <li>Sertakan satu batas layanan minimum untuk keadilan.</li>
    <li>Pantau satu indikator ketahanan untuk kondisi krisis.</li>
    <li>Hindari mengejar satu angka ekstrem.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan metrik menjaga keputusan terpadu tetap adil, efisien, dan berkelanjutan (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga sumbu evaluasi: Efisiensi | Kualitas Layanan | Ketahanan Risiko.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kota yang baik tidak hanya meminimalkan biaya sampah, tetapi juga menjaga waktu tunggu klinik dan ketersediaan air irigasi. Latihan: Nilai kebijakan kota yang menghemat Rp10 juta, mempercepat layanan 12 menit, tetapi menurunkan pemerataan air; tentukan indikator yang perlu dibandingkan sebelum keputusan.</p>

  <h4>Batas Cakupan</h4>
  <p>Indikator diselaraskan pada tingkat evaluasi, tanpa mengubah definisi teknis metrik masing-masing sektor.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas matriks dampak Bab 15 ke skala sistem.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan kota hanya dari satu pos penghematan anggaran.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun urutan prioritas perbaikan</h3></summary>

  <p><strong>Catatan:</strong> Urutan prioritas menggabungkan besarnya dampak dengan kemudahan pelaksanaan perbaikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan masalah mana yang harus dikerjakan terlebih dahulu berdasarkan dampak dan kemudahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan proyek dari rasio manfaat terhadap biaya terbesar.</li>
    <li>Utamakan perbaikan yang cepat diterapkan dan berisiko rendah.</li>
    <li>Tandai proyek yang bergantung pada data baru.</li>
    <li>Susun peta jalan bertahap kuartal demi kuartal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penentuan prioritas memastikan sumber daya terbatas menghasilkan perbaikan tercepat dan terbesar (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skor sederhana: Dampak Tinggi + Usaha Rendah = Prioritas 1 (Quick Win).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penataan ulang rute sampah (hemat 16,2% BBM tanpa beli truk baru) adalah quick win prioritas pertama dibanding membangun fasilitas baru. Latihan: Penataan rute menghemat 16,2 persen BBM tanpa truk baru, sementara fasilitas baru menambah kapasitas 30 persen; tentukan pekerjaan awal berdasarkan dampak dan kemudahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeringkatan memakai kriteria yang tersedia dan tidak memasukkan analisis biaya-manfaat terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat bantu manajemen proyek pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan seluruh proyek pemodelan sekaligus dalam satu bulan.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa sebelum kajian kota kecil</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan kesiapan memastikan alat analisis dan format pelaporan tersedia sebelum kajian kota.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh alat, metrik, dan templat pelaporan siap digunakan pada kajian puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguasai pemilihan model utama dari deskripsi masalah.</li>
    <li>Mampu merangkai minimal dua model yang saling terhubung.</li>
    <li>Mampu membandingkan baseline vs usulan serta skenario risiko.</li>
    <li>Mampu merangkum rekomendasi dalam satu halaman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan metodologis membuat kajian kasus terpadu berjalan rapi dan terukur (Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek akhir: siap pakai untuk memetakan tiga layanan kota secara bersamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima kompetensi tersebut langsung dipakai penuh pada Bab 18. Latihan: Sebelum kajian kota kecil dimulai, tersedia data rute, antrean klinik, dan pasokan air; tentukan bahan kerja yang masih perlu disiapkan untuk analisis terpadu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dibatasi pada kesiapan proses kajian, bukan penilaian hasil atau pengulangan materi Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup tahap sintesis dan membuka Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Masuk ke kasus kota tanpa kerangka pembanding dan prioritas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pemodelan kota kecil</h2></summary>

<p><strong>Catatan:</strong> Menutup Buku 08 dan Kelompok 01 dengan kajian kasus terpadu yang memodelkan layanan air, klinik, sampah, dan angkutan di sebuah kota kecil.</p>

  <details>
  <summary><h3>A. Profil kota kecil dan tiga masalah utama</h3></summary>

  <p><strong>Catatan:</strong> Profil kota menghubungkan batas anggaran tahunan dengan kebutuhan layanan yang paling mendesak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan keterbatasan anggaran tahunan dan tiga layanan prioritas kota kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat jumlah penduduk, beban puncak klinik, volume sampah harian, dan jatah air irigasi.</li>
    <li>Mengidentifikasi anggaran perbaikan terbatas untuk satu tahun berjalan.</li>
    <li>Menetapkan sasaran layanan minimum untuk tiap sektor.</li>
    <li>Merumuskan pertanyaan keputusan terpadu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kajian kasus kota kecil merangkum seluruh keterampilan Kelompok 01 (Fondasi dan Kerangka Pemodelan) dari perumusan hingga rekomendasi (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga sub-masalah: (1) rute sampah 27 ton/hari, (2) antrean klinik rawat jalan rho = 0,80, (3) alokasi air irigasi 800 ribu m^3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemerintah kota memiliki anggaran terbatas sehingga harus memadukan quick win efisiensi dengan penambahan kapasitas tepat sasaran. Latihan: Kota memiliki anggaran Rp2 miliar dan tiga masalah, yaitu biaya sampah, antrean klinik, dan kekurangan air; susun profil masalah serta kebutuhan prioritasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Profil menetapkan konteks dan kendala awal, tanpa merancang solusi sektoral yang dibahas pada subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 4, Bab 5, dan Bab 6 ke dalam satu narasi kota.</p>

  <h4>Kesalahan umum</h4>
  <p>Membahas tiga dinas tanpa menetapkan batas anggaran bersama.</p>

  </details>

  <details>
  <summary><h3>B. Solusi terpadu sektor sampah dan transportasi</h3></summary>

  <p><strong>Catatan:</strong> Perbaikan rute 2-opt mengurangi biaya angkutan sampah untuk mendukung kebutuhan layanan lain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan perbaikan rute 2-opt untuk menghemat biaya operasional yang dapat dialihkan ke layanan lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukur penghematan jarak dari 68 km menjadi 57 km/hari.</li>
    <li>Hitung penghematan BBM 825 liter/tahun.</li>
    <li>Pastikan kapasitas cadangan truk tetap &ge; 15% untuk hari libur.</li>
    <li>Alokasikan penghematan anggaran untuk mendukung layanan prioritas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Quick win efisiensi operasional menciptakan ruang anggaran tanpa menaikkan pajak warga (Albright & Fox, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan rute = 11 km/hari (16,2%) x 300 hari = 3.300 km/tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penghematan ini langsung mendanai perbaikan alur pendaftaran klinik. Latihan: Rute awal menghabiskan 500 liter BBM per minggu dan 2-opt menurunkannya 16,2 persen; hitung penghematan mingguan yang dapat dialihkan ke klinik.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mencakup rute dan pengalihan penghematan saja, bukan optimasi armada atau antrean klinik.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterhubungan anggaran antar dinas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan BBM tanpa menyambungkannya ke prioritas belanja kota.</p>

  </details>

  <details>
  <summary><h3>C. Solusi layanan klinik dan ketahanan air</h3></summary>

  <p><strong>Catatan:</strong> Perancangan layanan klinik dan alokasi air menyeimbangkan mutu minimum pada kondisi normal maupun kemarau.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan waktu tunggu pasien dengan keadilan alokasi air saat skenario normal dan kemarau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Percepat proses administrasi klinik agar laju layanan mu naik dari 15 ke 16 pasien/jam.</li>
    <li>Pantau penurunan W_q dari 16,0 menit menjadi 11,3 menit.</li>
    <li>Pertahankan jatah minimum 150 ribu m^3 per blok tani dan aliran ekologis 200 ribu m^3.</li>
    <li>Terbitkan jadwal rotasi air saat pasokan turun 25%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan multi-sektor menyeimbangkan kualitas layanan publik dengan ketahanan lingkungan (Meerschaert, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil klinik: rho turun dari 0,80 ke 0,75; W_q turun 29,4%. Hasil air: batas minimum terlindungi di skenario kemarau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kedua layanan memenuhi target mutu dasar dengan biaya tambahan yang sangat rendah. Latihan: Waktu tunggu klinik harus di bawah 30 menit dan setiap blok menerima sedikitnya 40 meter kubik air saat kemarau; periksa apakah alokasi 28 menit dan 42 meter kubik memenuhi kedua target.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian menguji pemenuhan sasaran dasar, bukan menentukan kapasitas klinik atau menyelesaikan sengketa hak air.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan analisis antrean dan alokasi berkeadilan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menangani klinik dengan menambah biaya besar tanpa memeriksa perbaikan administrasi sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Mengukur dampak gabungan dan risiko kota</h3></summary>

  <p><strong>Catatan:</strong> Matriks dampak gabungan merangkum perubahan biaya, waktu tunggu, dan keamanan air beserta risiko.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh hasil sektor dalam satu matriks dampak serta uji skenario pesimistis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan baseline kota vs paket solusi terpadu.</li>
    <li>Uji skenario kemarau dan lonjakan kunjungan klinik secara serentak.</li>
    <li>Periksa ketahanan anggaran terhadap variasi harga BBM.</li>
    <li>Tetapkan indikator peringatan dini untuk setiap dinas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi risiko terpadu memastikan paket kebijakan kota tetap kokoh saat menghadapi guncangan musiman (Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Paket prioritas: (1) Rute 2-opt, (2) Perbaikan alur klinik, (3) Jadwal air berkeadilan + cadangan kemarau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh tiga indikator utama (biaya sampah, waktu tunggu klinik, keamanan air) membaik secara bersamaan dibanding kondisi awal. Latihan: Paket kota menurunkan biaya sampah 12 persen, waktu tunggu klinik 8 menit, tetapi mengurangi cadangan air 5 persen; nilai arah dampak gabungan dan soroti risiko utamanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks membandingkan hasil terhadap kondisi awal, tanpa menggantikan model rinci atau menetapkan bobot tunggal lintas sektor.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung metodologi Bab 15 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim kota siap menghadapi krisis tanpa menguji skenario kemarau dan lonjakan layanan.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan eksekutif dan penutup Kelompok 01</h3></summary>

  <p><strong>Catatan:</strong> Ringkasan eksekutif menyampaikan keputusan kota, bukti dampak, serta cara pemantauan warga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan satu halaman untuk pimpinan kota dan menutup Buku 08 sebagai akhir Kelompok 01.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sajikan rekomendasi tiga langkah prioritas beserta angka dampak utamanya.</li>
    <li>Cantumkan jadwal pelaksanaan kuartal pertama dan pemilik tugas.</li>
    <li>Sertakan batas berlaku serta jadwal tinjauan semesteran.</li>
    <li>Tegaskan kesiapan melangkah ke Kelompok 02 (Model Pertumbuhan, Populasi, dan Perubahan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutup Buku 08 menyempurnakan fondasi pemodelan matematika: dari perumusan, klasifikasi, validasi (Buku 07), hingga aplikasi terpadu lintas bidang (Giordano et al., 2014; Dym, 2004).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Peta lanjut: setelah menguasai kerangka umum (Buku 01-08), pembaca siap mendalami model dinamika dan pertumbuhan di Buku 09.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kota kecil memperoleh paket rencana kerja berbasis data yang hemat biaya, adil, dan mudah dipantau warga. Latihan: Kota menghemat 12 persen biaya sampah, memangkas antrean klinik delapan menit, dan menjaga pasokan air; rumuskan ringkasan satu halaman dengan keputusan serta indikator pemantauan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup merangkum temuan Buku 08 dan tidak membuka analisis pertumbuhan yang menjadi fokus Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup menuju Kelompok 02 (Buku 09).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup kajian kasus kota tanpa rencana evaluasi semesteran yang jelas.</p>

  </details>

  <details>
  <summary><h3>F. Jembatan menuju Kelompok 02</h3></summary>

  <p><strong>Catatan:</strong> Jembatan konseptual menghubungkan pemodelan lintas bidang dengan dinamika pertumbuhan dan perubahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana fondasi pemodelan lintas bidang di Buku 08 berlanjut ke model pertumbuhan dan perubahan di Buku 09.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merangkum tiga keterampilan inti yang dikuasai di Kelompok 01.</li>
    <li>Mengidentifikasi contoh masalah dinamis yang melampaui model statis.</li>
    <li>Memetakan kebutuhan data deret waktu untuk pemodelan pertumbuhan.</li>
    <li>Menutup daftar pustaka dan evaluasi mandiri Kelompok 01.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok 02 memperdalam dinamika perubahan terhadap waktu setelah seluruh kerangka dasar dan aplikasi lintas bidang tuntas di Kelompok 01 (Dym, 2004; Giordano et al., 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur kurikulum: Fondasi & Validasi (Buku 01-07) -> Kasus Lintas Bidang (Buku 08) -> Model Pertumbuhan & Perubahan (Buku 09 dst.).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data mingguan hama pada Bab 9 menjadi jembatan langsung menuju persamaan beda dan pertumbuhan eksponensial-logistik di Buku 09. Latihan: Jumlah hama tercatat 40, 52, dan 68 pada tiga pekan berturut-turut; tentukan pola perubahan yang layak dikaji lebih lanjut di Buku 09.</p>

  <h4>Batas Cakupan</h4>
  <p>Uraian hanya mengarahkan kajian lanjutan, tanpa menurunkan persamaan beda atau model pertumbuhan eksponensial-logistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Kelompok 01 dan membuka Kelompok 02.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada studi kasus kota tanpa memetakan pengembangan model dinamis berikutnya.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Albright, B., &amp; Fox, W. P. (2019). <em>Mathematical Modeling with Excel</em> (2nd ed.). CRC Press. ISBN 978-1-138-59707-5.</li>
  <li>Dym, C. L. (2004). <em>Principles of Mathematical Modeling</em> (2nd ed.). Academic Press / Elsevier. ISBN 978-0-12-226551-8.</li>
  <li>Giordano, F. R., Fox, W. P., &amp; Horton, S. B. (2014). <em>A First Course in Mathematical Modeling</em> (5th ed.). Cengage Learning / Brooks Cole. ISBN 978-1-285-05090-4.</li>
  <li>Meerschaert, M. M. (2013). <em>Mathematical Modeling</em> (4th ed.). Academic Press / Elsevier. ISBN 978-0-12-386912-8.</li>
</ul>
