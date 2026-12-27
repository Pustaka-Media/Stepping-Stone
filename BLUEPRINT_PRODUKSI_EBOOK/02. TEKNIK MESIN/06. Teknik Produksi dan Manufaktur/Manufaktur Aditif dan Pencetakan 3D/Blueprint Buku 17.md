<h1>Blueprint Buku 17: Mendesain untuk AM: DFAM dan Topologi</h1>

<ul>
<li><strong>Bidang:</strong> 02. TEKNIK MESIN</li>
<li><strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur</li>
<li><strong>Rumpun:</strong> Manufaktur Aditif dan Pencetakan 3D</li>
<li><strong>Nomor Buku:</strong> 17</li>
<li><strong>Judul Kerja:</strong> <em>Mendesain untuk AM: DFAM dan Topologi</em></li>
<li><strong>Target Pembaca:</strong> Insinyur desain mekanikal, praktisi <em>DFAM</em>, analis struktur pemula, dan pengelola proyek pengembangan produk</li>
<li><strong>Versi &amp; Status:</strong> Edisi Produksi 1.0 (18 Bab, 91 Subbab) — Siap diaudit</li>
</ul>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Design for additive manufacturing (DFAM): part consolidation, fungsional grading, lattice structure; topology optimization pengantar; aturan orientasi dan support minimization; perubahan pola pikir desain (dari subtraktif ke aditif); contoh re-desain bracket dan ducting. TIDAK membahas metodologi perancangan produk penuh (milik rumpun Metodologi Perancangan Produk di Konstruksi dan Perancangan Mekanikal), tidak membahas analisis tegangan detail (milik rumpun Kekuatan Material dan Teori Kegagalan di Konstruksi dan Perancangan Mekanikal), dan tidak membahas simulasi proses AM penuh (milik rumpun Simulasi Proses AM).</p>

<details>
<summary><h2>Bab 1: Pergeseran Paradigma Desain: Dari Subtraktif ke Aditif</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan perubahan pola pikir rekayasa dari batasan pemesinan konvensional menuju kebebasan geometri terarah pada DfAM.</p>

  <details>
  <summary><h3>A. Definisi dan Lingkup DFAM Menurut ISO/ASTM 52910</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan Design for Additive Manufacturing (DFAM) sebagai kerangka lintas proses untuk memaksimalkan nilai tambah AM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan desain oportunistik dan restriktif dalam kerangka ISO/ASTM 52910:2018.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO/ASTM 52910:2018 menyediakan panduan lintas proses, bukan resep parameter satu mesin</li>
    <li>DFAM oportunistik: memanfaatkan konsolidasi, kisi ringan, dan saluran konformal</li>
    <li>DFAM restriktif: mematuhi batas tebal dinding, overhang, penyangga, dan toleransi</li>
    <li>Rujukan spesifik proses logam mengacu ke ISO/ASTM 52911-1:2019</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Design for Additive Manufacturing (DFAM) adalah metodologi desain yang mengintegrasikan keunggulan dan kendala manufaktur aditif sejak tahap konsep.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan evaluasi awal: (1) identifikasi fungsi utama; (2) cek apakah AM memberi nilai lebih; (3) terapkan aturan oportunistik; (4) verifikasi kendala restriktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: desain ulang braket logam memangkas massa 40% (oportunistik) sekaligus membatasi overhang &gt;= 45° dari horizontal (restriktif). Latihan: standar mana yang memberi panduan desain umum lintas seluruh proses AM? (Kunci: ISO/ASTM 52910:2018). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi perancangan produk menyeluruh (rumpun Metodologi Perancangan Produk).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan seluruh aturan desain pada Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyalin model CAD untuk CNC ke mesin cetak 3D tanpa evaluasi ulang geometri.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan Kendala Desain Subtraktif, Formatif, dan Aditif</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan sumber biaya utama antara pemesinan CNC, pengecoran/injeksi, dan manufaktur aditif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dampak kompleksitas bentuk terhadap biaya produksi per unit antar-ketiga paradigma manufaktur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Subtraktif (CNC): kompleksitas fitur dan waktu buang material menaikkan biaya secara tajam</li>
    <li>Formatif (injeksi/cor): kompleksitas dibatasi garis pisah cetakan (parting line) dan sudut tarik</li>
    <li>Aditif (AM): kompleksitas nyaris gratis, tetapi volume material dan tinggi Z mengendalikan biaya</li>
    <li>Penggunaan hibrida (AM + CNC akhir) lazim untuk permukaan datum presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buy-to-fly ratio BTF = massa bahan baku awal / massa komponen akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan bahan = M_akhir × (BTF_CNC - BTF_AM).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen dirgantara M_akhir = 2,0 kg dari BTF_CNC = 10 turun ke BTF_AM = 1,5 menghemat 17,0 kg bahan baku. Latihan: hitung penghematan massa jika M_akhir = 5 kg dengan BTF turun dari 8 ke 2. (Kunci: 30 kg). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan perhitungan pemotongan G-code CNC maupun desain runner cetakan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis ekonomi desain ulang pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan sudut tajam akses alat potong atau draft angle cetakan yang tidak dibutuhkan AM.</p>

  </details>

  <details>
  <summary><h3>C. Kapan Mendesain Ulang untuk AM Layak Secara Bisnis</h3></summary>

  <p><strong>Catatan:</strong> Menyaring kandidat komponen menggunakan metrik massa, waktu rakit, dan performa fungsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan daftar saring nilai tambah AM sebelum memulai optimasi topologi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat kuat: komponen rakitan banyak bagian, bobot kritis, aliran fluida kompleks, atau waktu tunggu panjang</li>
    <li>Kandidat lemah: pelat datar sederhana bervolume sangat tinggi atau poros silinder murni</li>
    <li>Pertimbangkan biaya pasca-proses dan inspeksi saat menghitung kelayakan</li>
    <li>Libatkan insinyur manufaktur sejak fase sketsa awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kelayakan AM S_am (1–5) berdasarkan bobot pengurangan bobot, konsolidasi, dan performa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan proyek yang memenuhi minimal 2 pemicu nilai tambah AM sekaligus bebas kendala ukuran mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumah katup berisi 6 bagian rakitan dan saluran berliku dinilai sangat layak (skor 4,6/5), sedangkan pelat persegi 2 mm sederhana dinilai tidak layak (1,2/5). Latihan: sebutkan 2 ciri komponen yang kurang menguntungkan jika dipindah ke AM. (Kunci: geometri datar sederhana dan volume produksi massal sangat tinggi). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ROI pabrik skala besar mengacu pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang awal sebelum masuk ke studi kasus bracket Bab 14 dan ducting Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih AM semata karena tren teknologi tanpa kasus bisnis terukur.</p>

  </details>

  <details>
  <summary><h3>D. Format Pertukaran Data Desain: STL, AMF, dan 3MF</h3></summary>

  <p><strong>Catatan:</strong> Memilih format berkas digital yang tepat agar geometri, warna, dan unit tertransfer utuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keterbatasan STL terhadap keunggulan format modern AMF dan 3MF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>STL hanya menyimpan segitiga jaring permukaan tanpa unit, warna, atau struktur multi-material</li>
    <li>AMF (ISO/ASTM 52915) berbasis XML mendukung warna, material, dan permukaan melengkung</li>
    <li>3MF menjadi standar modern industri yang ringkas, watertight, dan menyimpan metadata lengkap</li>
    <li>Resolusi ekspor chord height mengendalikan kehalusan kurva</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi deviasi chord height delta_c (mm) saat mengonversi CAD ke mesh segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis ekspor mesh: tetapkan delta_c &lt;= 0,01–0,02 mm agar lengkungan mulus tanpa membuat ukuran berkas membengkak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengekspor silinder berdiameter 50 mm dengan delta_c = 0,2 mm menghasilkan segi-poligon terlihat kasar; memperketat delta_c ke 0,01 mm menghasilkan permukaan halus. Latihan: standar ISO/ASTM mana yang mengatur format berkas AMF? (Kunci: ISO/ASTM 52915). (Sumber: edufacturing.com (2026), 3D Printing &amp; Additive Manufacturing Standards (ISO/ASTM 52900/52910/52915)).</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur skema XML internal 3MF tidak dibahas baris demi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat persiapan berkas sebelum pencetakan pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim berkas STL tanpa mencantumkan satuan milimeter sehingga skala tercetak berubah 25,4 kali.</p>

  </details>

  <details>
  <summary><h3>E. Batas Cakupan Buku 17 dan Antarmuka Lintas Rumpun</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan wilayah kajian DFAM dan topologi terhadap analisis tegangan lanjut dan simulasi proses.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan batasan materi Buku 17 agar tetap fokus pada konsep desain dan topologi pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan inti: DFAM, konsolidasi bagian, grading fungsional, lattice, topologi pengantar, orientasi, minimasi support, bracket, dan ducting</li>
    <li>Rujukan keluar: metodologi perancangan produk penuh (Metodologi Perancangan Produk)</li>
    <li>Rujukan keluar: analisis tegangan analitik/teori kegagalan detail (Kekuatan Material dan Teori Kegagalan)</li>
    <li>Rujukan keluar: simulasi termomekanik proses AM penuh (Simulasi Proses AM)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks antarmuka desain-analisis memastikan keluaran CAD siap diuji oleh insinyur struktur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi 3 syarat rilis desain: memenuhi kaidah DFAM, mencantumkan arah beban/datum, dan tidak melampaui batas ruang lingkup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 17 menentukan jalur beban utama dan bentuk awal bracket hasil topologi, sedangkan verifikasi tegangan lelah detail diserahkan ke rumpun Kekuatan Material. Latihan: sebutkan pemilik bahasan untuk simulasi distorsi termal skala penuh. (Kunci: rumpun Simulasi Proses AM). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan batas cakupan tingkat buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 2 hingga Bab 18 agar konsisten dengan seluruh seri Teknik Mesin.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil visual perangkat lunak topologi sudah final tanpa verifikasi kekuatan dari analis struktur.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Peta Strategi DFAM Oportunistik dan Restriktif</h2></summary>

<p><strong>Catatan:</strong> Merangkum aturan fitur minimum lintas proses (konservatif, tipikal, agresif) untuk mencegah kegagalan cetak pertama.</p>

  <details>
  <summary><h3>A. Jendela Aturan Fitur: Konservatif, Tipikal, dan Agresif</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan tiga tingkat risiko fitur agar desain selaras dengan kapabilitas vendor atau mesin internal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jendela desain fitur minimum berdasarkan pengalaman operator dan kendali proses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jendela agresif: hanya aman bila parameter, material, dan mesin dikontrol penuh internal</li>
    <li>Jendela tipikal: angka standar yang umum dikutip biro jasa profesional</li>
    <li>Jendela konservatif: aman untuk mesin kelas awal, operator baru, atau cetak pertama</li>
    <li>Gunakan jendela konservatif untuk fitur keselamatan kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan dinding minimum t_min (mm), diameter lubang minimum d_min (mm), dan jarak bebas c_min (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan verifikasi: cek t_aktual &gt;= t_min pada jendela yang disepakati dengan pemasok sebelum mengunci CAD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah dinding L-PBF logam memiliki t_min konservatif 1,0 mm, tipikal 0,6 mm, dan agresif 0,4 mm. Untuk batch perdana di vendor baru, pilih t_aktual &gt;= 1,0 mm. Latihan: jendela mana yang paling tepat untuk cetak pertama pada mesin baru? (Kunci: konservatif). (Sumber: additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai eksak bervariasi tipis antar-merek mesin sesuai panduan OEM.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi aturan ketebalan dinding Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai batas agresif brosur pemasok sebagai ukuran standar seluruh fitur komponen.</p>

  </details>

  <details>
  <summary><h3>B. Kompleksitas Geometri sebagai Pengungkit Nilai Tambah</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi fitur bernilai tinggi yang hanya masuk akal diproduksi lewat manufaktur aditif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah suatu fitur kompleks memberi peningkatan kinerja terukur dibanding bentuk sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran pendingin konformal mengikuti kontur permukaan panas</li>
    <li>Kisi ringan (lattice) menurunkan massa dengan tetap menjaga kekakuan lentur</li>
    <li>Konsolidasi multi-bagian menghapus sambungan baut dan potensi bocor</li>
    <li>Kustomisasi massa mengikuti ergonomi individu tanpa ubah cetakan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio nilai kinerja terhadap tambahan biaya desain Delta_P / Delta_C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan fitur kompleks hanya jika peningkatan kinerja terukur (penurunan suhu, massa, atau rugi tekan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penukar kalor dengan kisi gyroid menaikkan luas perpindahan panas per volume 2,5× dibanding pipa lurus. Latihan: sebutkan contoh fitur bernilai tinggi AM yang tidak mungkin dibor lurus CNC. (Kunci: saluran pendingin konformal melengkung). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan perpindahan panas CFD terperinci berada di rumpun termal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke desain saluran Bab 15 dan kisi Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan lekukan rumit estetis semata yang mempersulit pembersihan serbuk dan inspeksi.</p>

  </details>

  <details>
  <summary><h3>C. Desain Datum, Toleransi, dan Alokasi Pasca-Pemesinan</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan permukaan referensi fungsional sejak awal agar inspeksi dan CNC akhir mudah dilakukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran stok kelonggaran pemesinan (machining allowance) pada bidang kontak presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tentukan datum primer, sekunder, dan tersier yang rata dan mudah dijepit ragum</li>
    <li>Tambahkan stok machining 0,5–2,0 mm khusus pada dudukan bearing dan ulir ketat</li>
    <li>Hindari membuat seluruh permukaan harus dimesin agar keunggulan biaya AM tidak hilang</li>
    <li>Tandai dengan jelas batas area as-built versus area finished</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelonggaran pemesinan per sisi a_m (mm); dimensi cetak d_cetak = d_akhir + 2 × a_m (luar) atau d_akhir - 2 × a_m (lubang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan a_m lebih besar dari deviasi bentuk maksimum (warpage) ditambah kekasaran permukaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lubang dudukan bearing akhir d_akhir = 30,00 mm diberi a_m = 1,0 mm → d_cetak = 28,00 mm. Latihan: hitung dimensi luar bos cetak bila dimensi akhir 40,00 mm dengan a_m = 1,5 mm. (Kunci: 43,00 mm). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan pahat potong CNC tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada contoh desain bracket Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan telinga jepit (datum pad) sehingga komponen organik tak bisa dipegang di mesin CNC.</p>

  </details>

  <details>
  <summary><h3>D. Pertimbangan Akses Inspeksi dan Pembersihan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan komponen hasil optimasi masih dapat dibersihkan dari serbuk/support dan diukur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai aksesibilitas ruang internal untuk alat pembersih dan probe pengukuran CMM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sediakan lubang pembuang serbuk pada rongga dalam PBF/SLS/MJF</li>
    <li>Beri jalur pandang atau akses alat potong untuk melepas penyangga logam</li>
    <li>Sisakan ruang bagi ujung probe CMM atau kalibrasi pemindai optik</li>
    <li>Hindari kantong buntu dalam yang memerangkap cairan pasca-proses</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio panjang terhadap diameter saluran buang L_ch / d_esc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan L_ch / d_esc &lt;= 10 pada saluran lurus dan hindari sudut patah tajam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rongga panjang 50 mm membutuhkan lubang buang minimum berdiameter 5 mm di kedua ujung agar serbuk tuntas keluar. Latihan: mengapa rongga tertutup penuh wajib diberi lubang buang pada PBF logam? (Kunci: agar serbuk sisa tidak terperangkap di dalam komponen). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik NDT lanjutan CT/UT dibahas mendalam pada Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain langsung ke gerbang kontrol mutu Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang penyangga tipis di dalam kotak setengah tertutup yang mustahil dijangkau tang.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Awal DFAM Sebelum Iterasi CAD</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan kendala material, ukuran ruang bangun, dan beban ke satu lembar ringkas pra-desain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit kelengkapan input desain sebelum memulai optimasi topologi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi batas kotak bangun (X, Y, Z) mesin target</li>
    <li>Catat sifat mekanik anisotropik dan suhu layanan maksimum</li>
    <li>Tentukan daftar beban statis, dinamis, serta titik tumpuan</li>
    <li>Konfirmasi jendela aturan desain (konservatif/tipikal/agresif)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Input desain lengkap (Design Input Freeze) sebelum pemodelan detail dimulai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memulai optimasi topologi bila besaran atau arah gaya tumpuan belum jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum merancang ulang bracket pompa, tim mengunci beban 5 kN vertikal, ukuran ruang 200 × 200 mm, dan material AlSi10Mg. Latihan: sebutkan 3 data utama yang wajib ada sebelum menjalankan optimasi topologi. (Kunci: ruang desain, kasus beban/tumpuan, dan batas material). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan dokumen spesifikasi produk (PRD) komersial penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk langsung menuju konsolidasi bagian Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah batas kasus beban di tengah jalan setelah geometri topologi hampir selesai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Konsolidasi Komponen (Part Consolidation)</h2></summary>

<p><strong>Catatan:</strong> Mengubah rakitan banyak bagian menjadi komponen terpadu untuk memangkas baut, gasket, waktu rakit, dan risiko kebocoran.</p>

  <details>
  <summary><h3>A. Aturan Saring Tiga Pertanyaan untuk Penggabungan Bagian</h3></summary>

  <p><strong>Catatan:</strong> Menilai secara sistematis apakah dua komponen layak digabung menjadi satu cetak tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria gerak relatif, beda material, dan kebutuhan perawatan untuk menyeleksi rakitan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan 1: apakah kedua bagian bergerak relatif satu terhadap yang lain?</li>
    <li>Pertanyaan 2: apakah keduanya wajib memakai bahan berbeda?</li>
    <li>Pertanyaan 3: apakah salah satu harus dibongkar rutin untuk perawatan?</li>
    <li>Jika seluruh jawaban TIDAK, keduanya layak dikonsolidasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks konsolidasi C_idx = (n_awal - n_akhir) / n_awal × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan penyatuan pada sambungan kaku yang rentan bocor atau memerlukan jig las mahal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manifold 12 bagian (pipa, flens, baut, gasket) disatukan menjadi 1 bagian AM sehingga C_idx = 91,7%. Latihan: hitung C_idx bila rakitan 8 bagian disederhanakan menjadi 2 bagian. (Kunci: 75%). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail perakitan pabrik Lean berada pada cabang teknik industri.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan pada studi kasus ducting Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan bagian aus cepat ke bodi utama mahal sehingga biaya perawatan melambung.</p>

  </details>

  <details>
  <summary><h3>B. Penghapusan Sambungan Las, Baut, dan Gasket</h3></summary>

  <p><strong>Catatan:</strong> Memetakan manfaat keandalan mekanik dan penurunan biaya tidak langsung akibat pengurangan sambungan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penghematan total biaya rakitan dan pengurangan massa pengikat logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap sambungan baut atau las menambah waktu kerja dan potensi titik kegagalan</li>
    <li>Penghapusan flens dan gasket memangkas massa mati di ujung sambungan</li>
    <li>Pengurangan nomor suku cadang (SKU) menyederhanakan stok gudang</li>
    <li>Waspadai ukuran komponen gabungan agar tetap muat di mesin cetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan massa pengikat Delta_M_fast dan biaya rakit Delta_C_assy per unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya cetak bagian terpadu terhadap (biaya bagian lama + pengikat + waktu rakit + uji bocor).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghilangkan 16 baut M6 dan 2 gasket pada manifold menghemat 0,45 kg bobot dan USD 18 waktu perakitan per unit. Latihan: sebutkan dua keuntungan teknis menghapus sambungan gasket pada saluran fluida. (Kunci: menghilangkan potensi bocor dan memangkas berat flens). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis keandalan statistik sambungan baut dibahas pada elemen mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis bisnis pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas kapasitas ruang mesin saat menggabungkan terlalu banyak subkomponen.</p>

  </details>

  <details>
  <summary><h3>C. Batas Konsolidasi: Servisabilitas dan Risiko Scrap</h3></summary>

  <p><strong>Catatan:</strong> Menyeimbangkan keuntungan penyatuan bagian terhadap dampak biaya bila satu fitur cacat saat cetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai risiko kegagalan cetak tunggal (single point of scrap) pada komponen terkonsolidasi besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika satu fitur kecil gagal di komponen besar bernilai tinggi, seluruh bagian harus dibuang</li>
    <li>Pertahankan desain modular pada sensor, filter, seal, dan elektronik</li>
    <li>Gunakan sambungan sederhana (baut/klip) bila suku cadang perlu diganti berkala</li>
    <li>Evaluasi dampak waktu tunggu pengiriman ulang bila terjadi scrap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspektasi risiko scrap R_scrap = P_fail × C_unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila R_scrap terlalu tinggi, pecah komponen menjadi dua submodul sederhana yang mudah disambung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggabungkan pipa panjang 600 mm utuh berisiko scrap USD 2.500; memecahnya menjadi 2 modul 300 mm menurunkan eksposur risiko scrap separuhnya. Latihan: kapan desain modular tetap lebih unggul dari konsolidasi penuh? (Kunci: saat ada komponen aus cepat atau risiko scrap satu bagian terlalu mahal). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen asuransi risiko pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsolidasi ke kontrol mutu Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengejar rekor jumlah penggabungan komponen tanpa mempertimbangkan kemudahan perbaikan lapangan.</p>

  </details>

  <details>
  <summary><h3>D. Alur Kerja Desain Ulang Rakitan ke Komponen Terpadu</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan langkah terstruktur dari pembongkaran BOM lama hingga verifikasi model tunggal baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan desain ulang berbasis BOM untuk mengidentifikasi sambungan yang dapat dihapus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: bongkar Bill of Materials (BOM) dan kelompokkan bagian stasioner</li>
    <li>Langkah 2: jalankan saringan tiga pertanyaan pada setiap pasangan sambungan</li>
    <li>Langkah 3: petakan kembali jalur beban/aliran fluida tanpa flens perantara</li>
    <li>Langkah 4: jalankan pengecekan DFAM restriktif dan toleransi cetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bill of Materials (BOM) komparatif sebelum dan sesudah konsolidasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung metrik keberhasilan ganda: penurunan jumlah part (%) dan perubahan biaya total (%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim menganalisis BOM penyalur udara (14 item → 3 item), mempertahankan 1 segel karet dan 1 klem servis. Latihan: langkah pertama sebelum menghapus baut pada BOM adalah? (Kunci: mengelompokkan bagian yang stasioner dan memakai material sama). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak manajemen PLM.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi studi kasus ducting Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus baut pada sambungan antarmuka yang masih perlu dibuka rutin saat inspeksi.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Dampak Pengurangan SKU dan Rantai Pasok</h3></summary>

  <p><strong>Catatan:</strong> Mengukur nilai strategis pengurangan jumlah pemasok, alat ukur, dan penyimpanan inventori.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penyederhanaan manajemen stok dari konsolidasi komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu berkas CAD digital menggantikan puluhan cetakan atau gambar kerja subkomponen</li>
    <li>Memangkas waktu koordinasi pengadaan dan risiko keterlambatan satu pemasok kecil</li>
    <li>Memungkinkan produksi sesuai permintaan (on-demand) suku cadang langka</li>
    <li>Perlu tetap mencatat ketertelusuran versi file digital</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total penghematan rantai pasok tahunan = penghematan simpan + penghematan administrasi PO.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi apakah satu pemasok AM mampu memenuhi jadwal serta standar mutu yang setara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengurangan 10 suku cadang menjadi 1 komponen menurunkan biaya pengelolaan gudang dan pemesanan berulang secara nyata. Latihan: sebutkan satu manfaat rantai pasok dari mengganti 10 item stok menjadi 1 berkas cetak digital. (Kunci: memangkas stok penyangga dan risiko keterlambatan salah satu item). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi negosiasi kontrak pengadaan global berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi bisnis Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan revisi file CAD yang berbeda antara tim desain dan vendor cetak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Dasar-Dasar Optimasi Topologi</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan konsep distribusi material berbasis kekakuan maksimum, fraksi volume, dan kendala beban tanpa menuntut penurunan matematis tingkat lanjut.</p>

  <details>
  <summary><h3>A. Pengertian Ruang Desain (Design Space) dan Area Non-Desain</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan volume yang boleh dioptimalkan dari area dudukan baut, pin, dan ruang bebas perakitan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan design space dan non-design space secara tepat sebelum menjalankan solver topologi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Design space: volume maksimum tempat algoritma boleh menambah atau menghapus material</li>
    <li>Non-design space (preserve region): permukaan datum, lubang baut, dan bidang beban yang wajib dipertahankan</li>
    <li>Obstacle/keep-out region: ruang kosong untuk kabel, kunci pas, atau bagian bergerak</li>
    <li>Ketepatan batas ruang menentukan realistis tidaknya bentuk organik hasil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume awal ruang desain V_0 (cm^3) dan volume target V_target (cm^3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi volume f_v = V_target / V_0 (lazim 0,20–0,50 pada iterasi pertama).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah blok ruang desain V_0 = 600 cm^3 diberi target pengurangan massa 60% → f_v = 0,40 (V_target = 240 cm^3). Latihan: jika ruang desain 500 cm^3 dan target f_v = 0,30, hitung V_target. (Kunci: 150 cm^3). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan persamaan elemen hingga lanjutan berada pada rumpun FEA/Mekanika Komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama studi kasus bracket Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan area lubang baut sebagai non-design space sehingga solver menghapus dinding baut.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi Objektif: Memaksimalkan Kekakuan (Minimasi Compliance)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja algoritma SIMP dalam menyisakan material tepat di jalur gaya utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami hubungan antara kekakuan struktur, energi regangan (compliance), dan target massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimasi compliance setara dengan memaksimalkan kekakuan struktur pada volume tetap</li>
    <li>Metode SIMP (Solid Isotropic Material with Penalization) memberi densitas pseudo 0–1 pada tiap elemen</li>
    <li>Penghapusan elemen bertegangan rendah menyisakan rusuk alami pengantar gaya</li>
    <li>Hasil sangat peka terhadap jumlah kasus beban (load cases)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Compliance C = F^T × u (J); densitas relatif elemen rho_e ∈ [0,1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh skenario beban nyata (tarik, tekan, torsi, impak) dimasukkan sebagai load cases terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memasukkan hanya beban vertikal pada bracket membuat struktur terlalu tipis terhadap beban samping; menambahkan kasus beban lateral mempertebal cabang diagonal. Latihan: meminimalkan compliance pada volume tetap setara dengan memaksimalkan sifat apa? (Kunci: kekakuan struktur / stiffness). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma optimasi level-set dan ESO tingkat riset tidak diturunkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi kendala tegangan Bab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan optimasi dengan hanya satu arah beban padahal komponen asli memikul beban multi-sumbu.</p>

  </details>

  <details>
  <summary><h3>C. Kendala Tegangan, Frekuensi Alami, dan Perpindahan</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan batas rekayasa nyata agar hasil optimasi tidak patah atau beresonansi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kombinasi kendala displacement, tegangan von Mises, dan frekuensi alami pada solver.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala displacement mencegah defleksi berlebihan yang mengganggu fungsi rakit</li>
    <li>Kendala tegangan membatasi nilai maksimum di bawah kekuatan luluh / faktor aman</li>
    <li>Kendala frekuensi alami menggeser resonansi menjauhi frekuensi operasi mesin</li>
    <li>Kendala terlalu ketat dapat memicu solver gagal konvergen atau massa tetap berat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas tegangan izin sigma_izin = sigma_y / n_s; batas defleksi delta_max (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek kembali puncak tegangan pada sudut tajam hasil mesh menggunakan FEA terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bracket aluminium (sigma_y = 240 MPa) dengan faktor aman n_s = 2,0 memakai batas sigma_izin = 120 MPa. Latihan: hitung sigma_izin jika faktor aman dinaikkan menjadi 2,5. (Kunci: 96 MPa). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori kegagalan multi-aksial fatik detail merujuk ke rumpun Kekuatan Material dan Teori Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke interpretasi geometri Bab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghiraukan beban tekuk (buckling) pada cabang hasil topologi yang ramping panjang.</p>

  </details>

  <details>
  <summary><h3>D. Kendala Manufaktur dalam Optimasi Topologi</h3></summary>

  <p><strong>Catatan:</strong> Mengunci simetri, ukuran fitur minimum, dan sudut overhang langsung di dalam perangkat lunak solver.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan filter ukuran anggota minimum dan batas overhang agar keluaran langsung ramah cetak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimum member size mencegah terbentuknya benang tipis tak tercetak</li>
    <li>Maximum member size memaksa terbentuknya struktur rangka kaku dibanding gumpalan tebal</li>
    <li>Filter overhang membatasi sudut tumbuh struktur agar meminimalkan support</li>
    <li>Kendala simetri merapikan geometri dan mempermudah penjepitan inspeksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter batang minimum d_min (mm) dan sudut overhang kritis theta_c (derajat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Atur d_min &gt;= 2–3 × tebal dinding minimum proses target agar hasil mulus dan kuat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk L-PBF logam dengan tebal dinding minimum 1,0 mm, tetapkan filter minimum member size = 3,0 mm agar solver tidak menghasilkan jarum rapuh. Latihan: mengapa filter maximum member size berguna pada PBF logam? (Kunci: mencegah gumpalan tebal penumpuk tegangan sisa termal). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaturan parameter penalization kode solver komersial tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Meringankan langkah penghalusan CAD pada subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan solver bekerja bebas tanpa filter ukuran minimum sehingga muncul fitur setipis rambut.</p>

  </details>

  <details>
  <summary><h3>E. Interpretasi dan Rekonstruksi CAD dari Hasil Topologi</h3></summary>

  <p><strong>Catatan:</strong> Mengubah mesh organik kasar hasil solver menjadi model B-Rep/CAD halus siap produksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan langkah pemulusan geometri (smoothing) dan penambahan fillet struktural.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesh mentah hasil topologi berbentuk tangga kasar (voxel) yang memicu konsentrasi tegangan</li>
    <li>Bangun ulang sebagai model parametrik B-Rep atau SubD yang bersih dan mudah direvisi</li>
    <li>Tambahkan fillet halus pada seluruh persimpangan cabang</li>
    <li>Lakukan uji ulang FEA final pada model CAD halus sebelum cetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model CAD solid halus (STEP/IGES) sebagai dokumen resmi produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kerja: (1) ekspor iso-surface mentah; (2) trace ulang sebagai CAD halus; (3) tambah datum &amp; fillet; (4) validasi FEA ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil optimasi bracket mentah memiliki sudut bergerigi; setelah dibangun ulang menjadi batang mulus berfillet R4 mm, tegangan puncak turun 22%. Latihan: mengapa hasil mesh voxel topologi tidak disarankan langsung dikirim ke mesin cetak tanpa smoothing? (Kunci: permukaan bergerigi menjadi titik awal retak lelah dan konsentrasi tegangan). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pemodelan NURBS tingkat lanjut tidak dijabarkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung menuju studi kasus bracket Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji ulang FEA setelah memodifikasi bentuk cabang hasil solver.</p>

  </details>

  <details>
  <summary><h3>F. Validasi Sensitivitas Ukuran Mesh dan Konvergensi Solver</h3></summary>

  <p><strong>Catatan:</strong> Memastikan bentuk topologi stabil dan bukan sekadar artefak ukuran elemen kasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan hasil dua tingkat kerapatan mesh sebelum memilih bentuk akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mesh terlalu kasar kehilangan jalur gaya tipis dan menghasilkan bentuk kaku palsu</li>
    <li>Lakukan uji pembandingan ukuran elemen (misal 4 mm vs 2 mm)</li>
    <li>Cek kestabilan nilai compliance total (perubahan &lt;5%)</li>
    <li>Hentikan iterasi solver saat perubahan densitas elemen sudah konvergen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran elemen mesh h_e (mm) dan persentase perubahan compliance delta_C (%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria konvergensi praktis: |C_halus - C_kasar| / C_halus &lt; 5%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji mesh h_e = 4 mm memberi C = 1,42 J, sedangkan h_e = 2 mm memberi C = 1,38 J (selisih 2,9% &lt; 5%, bentuk stabil). Latihan: hitung selisih persen jika hasil kasar 1,60 J dan halus 1,40 J. (Kunci: 14,3%, perlu diperhalus lagi). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Matematika stabilitas elemen hingga tingkat riset tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: ISO/ASTM 52910:2018). Menutup Bab 4 sebelum memasuki desain generatif Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan hanya satu kali simulasi mesh sangat kasar lalu langsung mencetak komponen mahal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pengantar Desain Generatif dan Multi-Skenario</h2></summary>

<p><strong>Catatan:</strong> Membedakan optimasi topologi satu-hasil dari eksplorasi banyak alternatif desain berbasis kendala manufaktur.</p>

  <details>
  <summary><h3>A. Perbedaan Optimasi Topologi vs Desain Generatif</h3></summary>

  <p><strong>Catatan:</strong> Memilih metode komputasional yang tepat sesuai tahap eksplorasi konsep produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan jumlah keluaran, kebutuhan model awal, dan kendala proses antara kedua pendekatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimasi topologi: berangkat dari satu ruang desain dan menghasilkan satu bentuk optimal kekakuan</li>
    <li>Desain generatif: mengeksplorasi puluhan hingga ratusan opsi berdasarkan target massa, biaya, dan pilihan proses</li>
    <li>Memungkinkan pembandingan otomatis antara opsi AM, CNC 5-sumbu, dan cor</li>
    <li>Keputusan akhir tetap diambil insinyur dengan mempertimbangkan ketersediaan mesin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang alternatif Pareto (massa vs faktor aman vs estimasi biaya).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan topologi bila bentuk dasar dan proses sudah pasti; gunakan generatif bila ingin menjelajah banyak ide baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim ingin mencari solusi bracket ringan sekaligus membandingkan apakah cetak 3D atau CNC 3-sumbu lebih ekonomis melalui 40 variasi otomatis. Latihan: pendekatan mana yang menghasilkan banyak opsi bentuk sekaligus untuk dibandingkan? (Kunci: desain generatif). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kecerdasan buatan internal perangkat lunak komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4 dengan perspektif eksplorasi konsep.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh opsi generatif langsung siap cetak tanpa pemeriksaan akses alat.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan Kriteria Evaluasi Trade-Off (Kurva Pareto)</h3></summary>

  <p><strong>Catatan:</strong> Memilih satu pemenang objektif dari puluhan alternatif hasil simulasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca grafik trade-off massa terhadap kekakuan atau biaya untuk menentukan desain terbaik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada satu desain yang sekaligus paling ringan, paling kaku, dan paling murah</li>
    <li>Titik Pareto adalah desain di mana satu metrik tak dapat diperbaiki tanpa mengorbankan metrik lain</li>
    <li>Berikan bobot evaluasi sesuai prioritas produk (dirgantara → massa; industri umum → biaya)</li>
    <li>Singkirkan desain yang melanggar batas defleksi atau K3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor total S = sum(w_i × s_i) untuk peringkat alternatif pada batas Pareto.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih alternatif Pareto yang memberi penurunan massa terbesar per tambahan biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Opsi A (0,8 kg, USD 120) vs Opsi B (0,85 kg, USD 55); untuk mesin darat umum Opsi B lebih rasional karena hemat USD 65 dengan tambahan massa hanya 50 gram. Latihan: sebutkan arti dari solusi pada garis batas Pareto. (Kunci: tak ada metrik yang bisa diperbaiki tanpa mengorbankan metrik lain). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi multi-objektif stokastik lanjutan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain komputasi ke analisis biaya Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Otomatis memilih desain paling ringan tanpa memperhatikan lonjakan biaya cetak dan support.</p>

  </details>

  <details>
  <summary><h3>C. Filter Kemampuan Manufaktur dan Akses Perakitan</h3></summary>

  <p><strong>Catatan:</strong> Menyaring alternatif generatif agar benar-benar bisa dirakit dengan perkakas standar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan ada ruang kunci pas dan jalur pemasukan baut pada model hasil eksplorasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahkan keep-out volume silinder sepanjang jalur masuk baut dan kepala kunci pas</li>
    <li>Hindari cabang organik yang menutup akses selang atau kabel sekitar</li>
    <li>Periksa apakah komponen muat dalam orientasi cetak optimal</li>
    <li>Uji virtual tabrakan (clash detection) di dalam model rakitan penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keep-out cylinder untuk akses alat (diameter &gt;= ukuran soket kunci + kelonggaran).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan pengecekan tabrakan sebelum masuk ke proses validasi struktur akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baut M8 membutuhkan keep-out silinder minimal berdiameter 18 mm agar kunci soket dapat masuk lurus mengencangkan mur. Latihan: mengapa keep-out region harus dibuat sepanjang jalur masuk baut? (Kunci: mencegah cabang organik menghalangi pemasangan baut dengan alat). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi ergonomi tangan manusia rinci dirujuk ke K3/Ergonomi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengamankan kemampuan rakit sebelum studi kasus Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghasilkan bracket indah yang lubang bautnya terhalang oleh rusuk organik sendiri.</p>

  </details>

  <details>
  <summary><h3>D. Validasi Kekuatan Independen Pasca-Eksplorasi</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi hasil komputasional menggunakan perangkat analisis independen sebelum rilis cetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah ketergantungan buta pada skor bawaan satu perangkat lunak eksplorasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kembali model CAD halus dengan kondisi batas dan kontak baut realistis</li>
    <li>Periksa tegangan geser, tumpu, dan potensi buckling cabang tipis</li>
    <li>Pastikan hasil memenuhi faktor aman kode desain industri terkait</li>
    <li>Dokumentasikan laporan ringkas verifikasi struktur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor keamanan aktual n_s = sigma_y / sigma_vm,max.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat rilis: n_s aktual &gt;= n_s target di seluruh zona beban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: desain generatif lolos di solver kasar namun uji ulang dengan kontak baut mengungkap tegangan tumpu lokal melebihi batas sehingga dinding bos dipertebal 1,5 mm. Latihan: mengapa uji ulang dengan FEA halus wajib dilakukan? (Kunci: memastikan tak ada konsentrasi tegangan lokal atau buckling yang terlewat solver kasar). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kegagalan lanjut berada di rumpun Kekuatan Material dan Teori Kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain generatif ke kontrol mutu Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim file langsung ke printer hanya bermodal warna hijau pada layar generasi konsep.</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi Rasional Desain untuk Audit Tim</h3></summary>

  <p><strong>Catatan:</strong> Mencatat alasan pemilihan satu bentuk di antara puluhan alternatif agar mudah ditinjau ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan perbandingan opsi desain bagi manajer teknik dan pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan tangkapan layar 3 alternatif teratas beserta tabel massa, tegangan, dan biaya</li>
    <li>Catat seluruh asumsi beban, tumpuan, dan sifat material</li>
    <li>Simpan revisi berkas CAD beserta riwayat perubahan parameter</li>
    <li>Memudahkan tim produksi saat ada revisi generasi berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lembar rasional desain (Design Justification Sheet).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Minimal memuat: beban, batas ruang, 3 opsi pembanding, pemenang, dan alasan teknis-ekonomi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek bracket merekam Opsi A, B, dan C sehingga saat beban naik 15% setahun kemudian, tim tinggal mengulang dari baseline terdokumentasi. Latihan: sebutkan 3 data minimal dalam lembar rasional desain. (Kunci: asumsi beban, perbandingan opsi, dan alasan pemilihan pemenang). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan dokumen kepatuhan sertifikasi dirgantara.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok optimasi bentuk menuju struktur kisi (lattice) Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh opsi pembanding dan catatan beban setelah file CAD final dikirim.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Struktur Kisi (Lattice Structure) dan Pengurangan Bobot</h2></summary>

<p><strong>Catatan:</strong> Mengulas jenis sel satuan kisi, densitas relatif, penyerapan energi, serta kendala pembersihan serbuk internal.</p>

  <details>
  <summary><h3>A. Jenis Sel Satuan: Strut-Based vs TPMS (Gyroid/Schwarz)</h3></summary>

  <p><strong>Catatan:</strong> Memilih topologi kisi yang paling sesuai untuk kekuatan, peredaman energi, atau penukar kalor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan karakteristik struktural kisi berbasis batang (BCC/FCC/Octet) dari TPMS (Gyroid).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strut-based (BCC, Octet-truss): simpul pertemuan batang dapat memicu konsentrasi tegangan bila tanpa fillet</li>
    <li>TPMS (Gyroid, Diamond, Schwarz-P): permukaan menerus mulus, sangat ideal untuk penukar kalor dan self-supporting</li>
    <li>Gyroid membagi dua ruang aliran fluida terpisah tanpa saling bocor</li>
    <li>Pemilihan jenis sel bergantung pada beban tekan, geser, atau fungsi termal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi padat relatif rho_rel = rho_lattice / rho_solid (lazim 0,10–0,40).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kekuatan kisi umumnya mengikuti hukum skala pangkat Gibson-Ashby: E_lat / E_s ≈ C × rho_rel^n (n ≈ 1 untuk stretch-dominated, n ≈ 2 untuk bending-dominated).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rho_rel = 0,25, kisi stretch-dominated (n=1, C=0,5) memberi rasio kekakuan 0,125, jauh di atas bending-dominated (n=2, C=1) yaitu 0,0625. Latihan: jenis kisi TPMS apa yang populer membagi dua jalur fluida pada penukar kalor? (Kunci: Gyroid). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan rumus mekanika seluler penuh merujuk pada literatur bahan seluler.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas strategi pengurangan bobot Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih kisi BCC ber-strut tipis untuk menahan beban tekan kaku tanpa memeriksa sifat bending-dominated.</p>

  </details>

  <details>
  <summary><h3>B. Ketebalan Strut Minimum dan Ukuran Sel Aman</h3></summary>

  <p><strong>Catatan:</strong> Menghindari keruntuhan kisi saat pencetakan atau kegagalan pembersihan serbuk terperangkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas ukuran sel satuan dan diameter batang minimum sesuai proses cetak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada PBF logam, diameter strut minimum lazim 0,4–0,8 mm (konservatif &gt;= 0,8 mm)</li>
    <li>Ukuran sel terlalu rapat menjebak serbuk logam/polimer di tengah komponen</li>
    <li>Rasio bukaan pori terhadap ukuran partikel serbuk harus sangat besar</li>
    <li>Uji cetak kupon kisi kecil sebelum menerapkannya ke komponen penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sel L_cell (mm); diameter strut d_str (mm); jarak bukaan pori minimum p_open (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan p_open &gt;= 2–3 mm pada PBF/MJF agar serbuk dapat keluar dengan bantuan getaran/udara tekan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sel kubik L_cell = 6 mm dengan d_str = 1,0 mm memberi bukaan pori sekitar 5 mm (aman untuk pengeluaran serbuk). Latihan: mengapa bukaan pori kecil &lt;1 mm berbahaya pada kisi logam internal? (Kunci: serbuk tersangkut dan sulit dikeluarkan sehingga bobot tetap berat dan berisiko kontaminasi). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kisi skala nano-mikro dua foton.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: ISO/ASTM 52911-1:2019). Menghubungkan geometri kisi ke aturan lubang buang Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat ukuran sel super halus demi tampilan visual hingga mesin gagal menyambung strut tipis.</p>

  </details>

  <details>
  <summary><h3>C. Kisi Bergradien (Graded Lattice) untuk Optimasi Beban Lokal</h3></summary>

  <p><strong>Catatan:</strong> Memvariasikan ketebalan strut mengikuti peta tegangan lokal agar massa tidak terbuang di zona bebas beban.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang variasi densitas relatif kisi secara bertahap dari area berbeban tinggi ke rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Area dekat dudukan baut diberi rho_rel tinggi (misal 0,40–0,50)</li>
    <li>Area tengah bertegangan rendah diturunkan ke rho_rel 0,15–0,25</li>
    <li>Transisi gradien halus mencegah konsentrasi tegangan tajam</li>
    <li>Memaksimalkan rasio kekuatan terhadap berat dibanding kisi seragam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi densitas lokal rho_rel(x,y,z) yang diturunkan dari peta tegangan FEA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skalakan diameter strut d_str secara proporsional terhadap sqrt(sigma_lokal) sambil menjaga batas d_str &gt;= d_min.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelindung lutut/bantalan memakai kisi TPU bergradien lunak di titik tengah dan lebih padat di tepi penyangga. Latihan: apa keuntungan utama kisi bergradien dibanding kisi seragam? (Kunci: menempatkan massa hanya di area tegangan tinggi sehingga lebih ringan pada kekuatan setara). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrograman implisit fungsi matematika kisi tingkat lanjut tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke bahasan functional grading Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menciptakan lompatan ketebalan mendadak antar-zona kisi yang memicu retak saat pendinginan.</p>

  </details>

  <details>
  <summary><h3>D. Kisi Penyerap Energi dan Aplikasi Peredam Getaran</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan keruntuhan bertahap (plateau stress) struktur seluler untuk meredam impak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung energi yang diserap kisi per satuan volume hingga batas densifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tegangan-regangan kisi memiliki tiga tahap: elastis, plateau datar, dan densifikasi</li>
    <li>Energi impak diserap terutama pada zona plateau datar yang panjang</li>
    <li>Penerapan umum: helm pelindung, bumper drone, dan bantalan peralatan</li>
    <li>Dapat disesuaikan kekakuannya lewat pilihan material (TPU vs Ti)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan plateau sigma_pl (MPa); regangan densifikasi epsilon_d; energi serap W = integral sigma d(epsilon) ≈ sigma_pl × epsilon_d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pendekatan W ≈ sigma_pl × epsilon_d untuk estimasi awal ketebalan bantalan impak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan TPU memiliki sigma_pl = 0,8 MPa dan epsilon_d = 0,55 → W ≈ 0,44 MJ/m^3 (0,44 J/cm^3). Latihan: hitung volume bantalan minimum untuk menyerap 22 J energi impak. (Kunci: 50 cm^3). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji impak kecepatan tinggi dinamis memerlukan validasi eksperimen.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penerapan kisi non-struktural pada produk konsumen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain bantalan terlalu kaku sehingga gaya puncak benturan tidak terserap dan langsung diteruskan ke objek yang dilindungi.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Pembersihan dan Penutupan Kulit Kisi (Skin)</h3></summary>

  <p><strong>Catatan:</strong> Memilih apakah kisi dibiarkan terbuka atau dilapisi kulit tipis (shell) berlubang drainase.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan posisi lubang akses pembersihan pada komponen berkulit tipis dengan inti kisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kulit luar tipis (1–2 mm) melindungi kisi dari benturan lokal dan kotoran</li>
    <li>Wajib tambahkan lubang drainase/buang serbuk pada sisi bawah komponen berkulit</li>
    <li>Kisi terbuka lebih mudah dibersihkan dan lebih ringan</li>
    <li>Perhatikan kesulitan inspeksi NDT internal pada inti kisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan kulit luar t_skin (mm) dan rasio luas lubang buang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk struktur inti kisi tertutup, tempatkan minimal dua lubang buang berdiameter &gt;= 3–5 mm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: impelor ringan berkulit luar 1,5 mm dengan inti gyroid dilengkapi lubang buang di bagian hub bawah yang nanti ditutup sumbat las. Latihan: mengapa kulit luar tipis tanpa lubang buang gagal dalam produksi PBF? (Kunci: serbuk logam tidak dapat keluar dari dalam komponen). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode inspeksi porositas detail kulit dibahas pada Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju konsep grading fungsional Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan struktur kisi tipis terbuka di area yang rawan tersangkut kabel atau serpihan pabrik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Grading Fungsional (Functional Grading)</h2></summary>

<p><strong>Catatan:</strong> Mengulas variasi sifat geometris, porositas, maupun material secara bertahap untuk menjawab kebutuhan gradien termal dan mekanik.</p>

  <details>
  <summary><h3>A. Konsep Functional Grading: Geometri vs Material</h3></summary>

  <p><strong>Catatan:</strong> Membedakan grading berbasis bentuk/porositas (satu bahan) dari grading komposisi multi-bahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jenis grading fungsional yang sesuai dengan kapabilitas proses AM target.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Grading geometri: mengubah ketebalan dinding, kekakuan kisi, atau ukuran pori dalam satu material</li>
    <li>Grading material (FGM): mengubah rasio dua paduan (misal DED dual-hopper) atau resin (PolyJet)</li>
    <li>Mengurangi konsentrasi tegangan pada perbatasan zona lunak dan keras</li>
    <li>Aplikasi: implan tulang, nosel roket, dan bantalan tahan aus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gradien sifat lokal dP/dx sebagai fungsi koordinat ruang x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih grading geometri terlebih dahulu karena dapat dijalankan di hampir semua mesin PBF/MJF satu bahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spacer ortopedi titanium memakai inti berpori (menyamai kekakuan tulang) dan tepi padat (menahan beban baut) dari satu paduan Ti-6Al-4V. Latihan: sebutkan perbedaan utama antara grading geometri dan FGM material. (Kunci: grading geometri memakai satu bahan dengan variasi bentuk/porositas, sedangkan FGM mengubah komposisi dua bahan). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Proses deposisi dual-hopper DED rinci dibahas pada Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke desain kisi bergradien Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Meminta gradien komposisi paduan logam dari mesin PBF satu ranjang serbuk standar.</p>

  </details>

  <details>
  <summary><h3>B. Grading Kekakuan untuk Menekan Konsentrasi Tegangan</h3></summary>

  <p><strong>Catatan:</strong> Menghindari retak kupas pada antarmuka kaku-lunak dengan transisi modulus bertahap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penyusutan lompatan regangan menggunakan zona transisi bergradien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sambungan tajam antara dua material berbeda modulus memicu puncak tegangan geser</li>
    <li>Transisi linier atau sigmoid sepanjang L_tr membagi regangan secara merata</li>
    <li>Berguna pada dudukan elastomer-kaku (PolyJet) dan antarmuka inti-kulit</li>
    <li>Jaga rasio langkah antar-zona agar tidak memicu cacat antar-lapisan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang zona transisi L_tr (mm); perbedaan modulus elastis Delta_E (GPa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan panjang transisi minimal L_tr &gt;= 3 × tebal zona elastomer tipis agar beban terdistribusi halus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tombol karet Shore A 50 pada bodi kaku diberi 3 zona transisi (A 65 → A 80 → kaku) sepanjang 4 mm. Latihan: apa dampak positif utama zona transisi bertahap pada sambungan multi-material? (Kunci: menekan konsentrasi tegangan kupas di tepi sambungan). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan retak elastisitas bimaterial lanjutan berada di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang desain antarmuka komponen fungsional Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan lapisan tipis material lunak langsung di atas permukaan kaku licin tanpa transisi.</p>

  </details>

  <details>
  <summary><h3>C. Grading Termal dan Permeabilitas Aliran</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan kepadatan saluran atau porositas mengikuti profil suhu komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang variasi bukaan aliran guna meratakan suhu di seluruh permukaan penukar kalor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Area dekat sumber panas diberi kerapatan sirip/kisi lebih tinggi</li>
    <li>Area jauh dari panas dibuat lebih terbuka untuk menekan pressure drop</li>
    <li>Membantu mengendalikan pemuaian termal tak seragam</li>
    <li>Cocok diterapkan pada manifold pendingin dan nosel gas panas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan sirip lokal rho_fin (sirip/cm^2) dan penurunan tekanan total delta_P (kPa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi perubahan suhu dan pressure drop menggunakan simulasi CFD sebelum cetak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat pendingin baterai memiliki kisi lebih rapat di dekat terminal berarus tinggi dan lebih renggang di tepi luar agar suhu seragam. Latihan: mengapa kerapatan kisi dibuat lebih rendah di zona dingin? (Kunci: mengurangi rugi tekan aliran tanpa mengorbankan pendinginan). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan perpindahan panas konveksi rinci dibahas pada rumpun termal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke studi kasus ducting Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kisi sangat rapat merata di seluruh saluran hingga pompa tak kuat mendorong fluida.</p>

  </details>

  <details>
  <summary><h3>D. Kendala Pemodelan CAD untuk Geometri Bergradien</h3></summary>

  <p><strong>Catatan:</strong> Memilih pendekatan pemodelan implisit dibanding B-Rep konvensional untuk data kisi skala besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kapan B-Rep klasik melambat dan harus beralih ke pemodelan implisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ribuan fitur kisi bergradien membuat file CAD B-Rep sangat berat dan rawan gagal boolean</li>
    <li>Pemodelan implisit (signed distance field) merepresentasikan geometri sebagai persamaan ringkas</li>
    <li>Memudahkan perubahan parameter gradien secara instan tanpa bangun ulang pohon fitur</li>
    <li>Ekspor akhir tetap berupa mesh halus atau irisan slice langsung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Signed Distance Field (SDF) adalah representasi volumetrik matematika permukaan nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemodelan implisit bila jumlah sel kisi melebihi ratusan buah dalam satu komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penukar kalor gyroid bergradien gagal dibuat di CAD B-Rep biasa, namun selesai dalam beberapa detik memakai pemodelan implisit. Latihan: mengapa file B-Rep klasik mudah macet saat menangani ribuan sel kisi bergradien? (Kunci: jumlah permukaan dan operasi boolean membesar ekstrem). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma marching cubes internal perangkat lunak tidak dijabarkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan ke format data Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa perangkat lunak CAD mekanikal biasa memproses 10.000 potongan boolean kisi sekaligus.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Eksperimental Komponen Bergradien</h3></summary>

  <p><strong>Catatan:</strong> Memastikan properti desain bergradien tercapai nyata dan bukan hanya di layar komputer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rencana uji kupon gradien untuk memverifikasi ikatan antar-zona.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Potong dan uji mikroskop optik pada zona transisi untuk memastikan bebas retak</li>
    <li>Lakukan uji CT scan bila porositas bergradien bersifat kritis (seperti implan)</li>
    <li>Verifikasi kekerasan mikro sepanjang sumbu perubahan</li>
    <li>Catat hasil ke perpustakaan desain perusahaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Profil kekerasan atau porositas terukur terhadap posisi jarak x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva aktual terhadap target desain; toleransi deviasi lazim disesuaikan per proses.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji CT scan pada komponen berpori gradien memastikan porositas bergerak mulus dari 10% di tepi ke 50% di tengah tanpa retak. Latihan: metode uji tak rusak mana yang paling cocok memverifikasi variasi porositas internal komponen bergradien? (Kunci: X-Ray CT scan). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur lengkap CT scan dan kriteria penerimaan dibahas pada Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok grading fungsional menuju orientasi cetak Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan komponen bergradien lulus tanpa menguji keutuhan zona perbatasan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Aturan Orientasi Cetak (Build Orientation)</h2></summary>

<p><strong>Catatan:</strong> Menentukan sudut penempatan terbaik untuk menyeimbangkan sifat mekanik anisotropik, waktu cetak, biaya support, dan kekasaran.</p>

  <details>
  <summary><h3>A. Pengaruh Orientasi terhadap Kekuatan Anisotropik</h3></summary>

  <p><strong>Catatan:</strong> Memastikan beban tarik utama tidak bekerja tegak lurus terhadap batas antar-lapisan cetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih orientasi komponen agar arah serat/lapisan mendukung kekuatan tarik dan lelah maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas antar-lapisan (sumbu Z) umumnya lebih rentan terhadap beban tarik dan kelelahan</li>
    <li>Letakkan sumbu beban tarik utama sejajar bidang datar X-Y</li>
    <li>Pada PBF logam dan FDM, perbedaan kekuatan XY vs Z bisa sangat signifikan</li>
    <li>Perhitungkan pula arah aliran udara/serbuk penyapu (recoater blade)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor arah bangun Z dan sudut orientasi beban theta terhadap bidang XY.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah utama: minimalkan komponen tegangan tarik normal terhadap bidang lapisan (sigma_z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klip penahan pegas dicetak tidur agar serat lapisan mengikuti arah lengkung tarik, bukan bertumpuk vertikal yang mudah patah. Latihan: sumbu mana yang umumnya paling lemah pada komponen cetak 3D terhadap beban tarik? (Kunci: sumbu vertikal Z / arah antar-lapisan). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran uji tarik XY vs Z standar dibahas di Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke minimasi support Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak bracket pemikul beban tarik panjang secara berdiri vertikal demi menghemat luas pelat dasar.</p>

  </details>

  <details>
  <summary><h3>B. Minimasi Tinggi Bangun Z dan Waktu Produksi</h3></summary>

  <p><strong>Catatan:</strong> Mengatur posisi datar untuk memangkas jumlah lapisan serta waktu siklus mesin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengurangan jumlah lapisan ketika komponen diputar dari posisi berdiri ke tidur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya waktu cetak pada sebagian besar proses sangat sensitif terhadap tinggi maksimum Z</li>
    <li>Satu komponen tinggi dapat memperlambat seluruh batch berisi komponen pendek</li>
    <li>Perhitungkan trade-off luas pelat: tidur memangkas waktu Z tetapi memakai luas lantai lebih besar</li>
    <li>Susun komponen miring optimal bila butuh kompromi antara tinggi dan support</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lapisan N_L = ceil(H_Z / t_L) dengan t_L tebal lapisan (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persentase hemat lapisan = (H_berdiri - H_tidur) / H_berdiri × 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat 120 × 40 × 15 mm dengan t_L = 0,05 mm butuh 2.400 lapisan jika berdiri vs 300 lapisan jika tidur (hemat 87,5% lapisan). Latihan: hitung N_L pada sisi miring dengan H_Z = 60 mm dan t_L = 0,05 mm. (Kunci: 1.200 lapisan). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Model tarif jam mesin spesifik proses dibahas pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang efisiensi biaya pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelipkan komponen kecil berdiri vertikal sehingga menggandakan durasi cetak satu build plate.</p>

  </details>

  <details>
  <summary><h3>C. Orientasi terhadap Kekasaran Permukaan dan Efek Tangga</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kemiringan landai yang merusak kekasaran permukaan pada fitur aerodinamis atau sealing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan pengaruh sudut permukaan terhadap tinggi puncak efek tangga (cusp height).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek tangga (stair stepping) paling parah pada lereng landai 5°–30° dari horizontal</li>
    <li>Permukaan datar horizontal atau dinding tegak vertikal memberi kontur paling konsisten</li>
    <li>Permukaan menghadap ke bawah (downskin) cenderung lebih kasar karena kontak support dan panas</li>
    <li>Orientasikan permukaan fungsional menghadap ke atas (upskin)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi cusp teoritis c_h = t_L × cos(alpha), dengan alpha sudut permukaan dari horizontal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila alpha mendekati 0° (sangat landai), efek tangga memanjang; putar fitur kritis mendekati vertikal atau datar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan miring 20° dari horizontal pada t_L = 0,05 mm memiliki c_h = 0,05 × cos(20°) = 0,047 mm (steps lebar dan kasar). Latihan: pada sudut berapa terhadap horizontal efek tangga vertikal hilang paling bersih pada dinding lurus? (Kunci: 90 derajat / vertikal). (Sumber: additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaruh parameter daya laser downskin detail dibahas di Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi rancangan toleransi permukaan Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan permukaan dudukan segel fluida menghadap ke bawah (downskin) tertopang support padat.</p>

  </details>

  <details>
  <summary><h3>D. Orientasi Lubang dan Saluran Terhadap Kebulatan</h3></summary>

  <p><strong>Catatan:</strong> Memosisikan sumbu lubang kritis sejajar sumbu Z agar bentuk lingkaran presisi dan bebas penyangga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kapan lubang horizontal perlu diubah menjadi profil tetesan air (teardrop) atau belah ketupat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang vertikal (lingkaran di bidang XY) selalu paling bulat dan akurat</li>
    <li>Lubang horizontal besar (&gt;6–8 mm logam / &gt;10 mm polimer) rawan melorot di bagian puncak</li>
    <li>Ubah profil atas lubang horizontal menjadi bentuk teardrop atau diamond agar self-supporting</li>
    <li>Sisakan stok untuk reaming bila lubang horizontal wajib bulat sempurna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter lubang d_h (mm); sudut puncak atap teardrop theta_roof (&gt;= 45° dari horizontal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika lubang horizontal d_h &gt; batas tanpa support, ubah atap lengkung menjadi atap segitiga 45° (teardrop).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran oli horizontal diameter 12 mm pada PBF logam diubah bagian atasnya menjadi atap segitiga 45° sehingga tercetak mulus tanpa support internal. Latihan: posisi sumbu lubang mana yang menghasilkan kebulatan terbaik tanpa penyangga? (Kunci: sumbu vertikal / sejajar Z). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Toleransi penyempitan lubang spesifik MJF dibahas pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan pada desain saluran ducting Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak lubang pipa horizontal diameter 25 mm bundar penuh lalu terisi support logam yang mustahil dilepas.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Skor Orientasi Multi-Kriteria</h3></summary>

  <p><strong>Catatan:</strong> Menyeimbangkan keempat kriteria (kekuatan, tinggi Z, support, kualitas permukaan) secara objektif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pembobotan sederhana untuk memilih satu dari tiga kandidat orientasi cetak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat tipikal: 0° tidur, 45° miring, dan 90° berdiri</li>
    <li>Beri bobot sesuai prioritas komponen (misal Support 35%, Kekuatan 30%, Waktu Z 20%, Permukaan 15%)</li>
    <li>Hindari tabrakan arah recoater blade terhadap dinding lebar tipis</li>
    <li>Dokumentasikan orientasi terpilih pada gambar teknik dan paket produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor orientasi S_o = sum(w_i × s_i) skala 1–5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih orientasi dengan S_o tertinggi yang lolos aturan kendala mutlak ruang mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rotasi miring 45° sering menang pada bracket logam karena menyeimbangkan pengurangan luas downskin dan pencegahan gaya kejut recoater. Latihan: mengapa komponen berdinding datar sangat tipis sebaiknya diputar sedikit (~10–20°) terhadap arah recoater blade? (Kunci: menghindari benturan garis lurus penuh yang dapat merobohkan dinding). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma optimasi orientasi otomatis vendor tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju strategi minimasi support Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih orientasi hanya karena tampak rapi sejajar sumbu tanpa memeriksa luas support dan arah beban.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Minimasi Penyangga (Support Minimization)</h2></summary>

<p><strong>Catatan:</strong> Menekan volume penyangga, waktu pelepasan, serta limbah material melalui aturan sudut self-supporting, chamfer, dan jembatan.</p>

  <details>
  <summary><h3>A. Aturan Sudut Overhang Kritis per Keluarga Proses</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan sudut self-supporting untuk menghilangkan penyangga pada area miring.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sudut overhang aman antara PBF logam, FDM, dan proses tanpa penyangga (SLS/MJF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PBF logam (L-PBF): umumnya aman di &gt;= 45° dari horizontal (beberapa panduan konservatif 45°–50°)</li>
    <li>FDM/SLA: tipikal 45° dari horizontal sebelum mulai butuh penyangga</li>
    <li>SLS dan MJF (polimer serbuk): bebas support (self-supporting oleh serbuk sekitar)</li>
    <li>Pada logam, penyangga juga berfungsi sebagai penghantar panas (heat sink) untuk mencegah lengkung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut overhang theta diukur dari bidang horizontal datar mesin cetak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah aman: pastikan permukaan menghadap bawah memiliki theta &gt;= theta_kritis agar tak butuh support.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah flens menonjol 90° horizontal pada bracket L-PBF diubah menjadi miring bertopang 45° sehingga tercetak mulus tanpa penyangga logam. Latihan: sebutkan fungsi ganda penyangga pada PBF logam selain menahan gravitasi. (Kunci: menghantarkan panas ke pelat dasar untuk menekan distorsi termal). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan parameter laser blok support spesifik mesin Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan hasil orientasi dari Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada penyangga yang diperlukan pada PBF logam hanya karena dikelilingi serbuk.</p>

  </details>

  <details>
  <summary><h3>B. Mengganti Fillet Bawah dengan Chamfer 45°</h3></summary>

  <p><strong>Catatan:</strong> Menghilangkan wilayah overhang landai yang memicu kebutuhan support serta permukaan kasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih profil chamfer atau kombinasi fillet-chamfer untuk tepi bawah komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fillet cekung di sisi bawah memiliki daerah dekat 0°–30° yang selalu butuh support</li>
    <li>Mengganti fillet bawah dengan chamfer lurus 45° membuat fitur sepenuhnya self-supporting</li>
    <li>Bila konsentrasi tegangan kritis, pakai chamfer 45° lalu fillet kecil di sudut atas</li>
    <li>Meringkas waktu post-processing pelepasan gerinda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut chamfer c_ang (&gt;= 45° dari horizontal) dan lebar kaki chamfer c_w (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan chamfer 45° pada seluruh tepi dasar dan bahu yang menghadap ke bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bos baut silinder yang menempel pada dinding tegak diberi penyangga miring 45° (gusset/chamfer) alih-alih melayang siku 90°. Latihan: mengapa fillet besar di sisi bawah (downskin) sering memicu cacat kasar pada L-PBF? (Kunci: bagian bawah fillet memiliki sudut sangat landai &lt;30° yang gagal tertopang lapisan sebelumnya). (Sumber: additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910); ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis tegangan fatigue fillet vs chamfer merujuk ke rumpun Kekuatan Material.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: additive.tools (2026)). Menjadi teknik praktis utama pada redesain bracket Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai fillet bawah melengkung penuh pada semua sisi demi tampilan halus.</p>

  </details>

  <details>
  <summary><h3>C. Desain Jembatan (Bridging) dan Rusuk Self-Supporting</h3></summary>

  <p><strong>Catatan:</strong> Menentukan bentang jembatan horizontal maksimum sebelum diperlukan penyangga tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang atap melengkung/lancip agar bentang lebar dapat dicetak bebas penyangga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada L-PBF logam, bentang jembatan datar tanpa support biasanya terbatas sangat pendek (&lt;1–2 mm)</li>
    <li>Pada FDM, jembatan pendek (5–15 mm) kadang berhasil tergantung pendinginan kipas</li>
    <li>Ubah bentang datar panjang menjadi lengkungan kubah (arch) atau atap lancip 45°</li>
    <li>Tambahkan rusuk penyangga permanen di bawah permukaan bila fungsi mengizinkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang bentang jembatan bebas L_br (mm) dan rasio tinggi-ke-bentang arch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti semua langit-langit datar melayang &gt;2 mm (logam) dengan profil lengkung/segitiga 45°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak pengarah udara logam memiliki atap dalam lebar 20 mm yang diubah menjadi profil lancip 45° (tinggi puncak 10 mm) sehingga bebas penyangga internal. Latihan: berapa batas konservatif jembatan datar tanpa support pada L-PBF logam? (Kunci: sekitar 1–2 mm). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus lengkung balok struktural teknik sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan bentuk saluran internal Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak atap datar logam selebar 20 mm tanpa penyangga hingga melengkung dan menabrak recoater.</p>

  </details>

  <details>
  <summary><h3>D. Jenis Penyangga Logam dan Akses Pelepasan</h3></summary>

  <p><strong>Catatan:</strong> Memilih tipe support blok, tree/cone, atau padat serta menjamin alat potong bisa menjangkaunya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan celah dan ruang alat agar penyangga mudah dipotong tanpa merusak permukaan produk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Block/lattice support: tipis dan rapuh agar mudah dipatahkan dengan tang/pahat</li>
    <li>Solid support: menahan distorsi besar pada komponen tebal tetapi hanya bisa dilepas dengan wire EDM/CNC</li>
    <li>Tree support: meminimalkan titik kontak dan pemakaian material</li>
    <li>Pastikan setiap support memiliki garis akses lurus untuk alat potong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas area kontak support A_sup (cm^2) dan estimasi waktu lepas t_rem (jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Minimalkan support pada permukaan estetik atau fitur yang tak terjangkau tangan/CNC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen turbin memakai support tipis di zona samping terjangkau dan menyisakan kaki 4 mm untuk dipotong wire EDM dari pelat dasar. Latihan: kapan support padat (solid) lebih disarankan dibanding tipis di L-PBF? (Kunci: saat dibutuhkan penahan tegangan termal sangat besar agar komponen tak lepas dari pelat). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaturan offset gigi (teeth geometry) support mesin berada pada Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi pos biaya post-processing Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh support di dalam lekuk U dalam sempit tanpa jalur masuk alat gerinda/tang.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung Penghematan Volume Support dan Waktu Post-Processing</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi dampak finansial pengurangan support dari iterasi DFAM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selisih biaya bahan dan jam tenaga kerja pasca-cetak antara desain awal dan desain bebas support.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya support tidak hanya bahan terbuang, tetapi juga waktu cetak dan upah lepas/gerinda</li>
    <li>Pada logam, penghilangan support bisa memakan 20–40% dari total biaya produksi</li>
    <li>Catat volume support sebelum dan sesudah modifikasi chamfer/orientasi</li>
    <li>Gunakan angka tersebut sebagai KPI review desain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan total Delta_C_sup = (V_s0 - V_s1) × c_mat + (t_r0 - t_r1) × c_labor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung persentase reduksi volume support: R_sup = (V_s0 - V_s1) / V_s0 × 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modifikasi chamfer dan orientasi menurunkan support dari 80 cm^3 menjadi 20 cm^3 (R_sup = 75%) dan memangkas waktu lepas dari 3 jam ke 0,5 jam. Latihan: jika biaya tenaga kerja USD 40/jam dan bahan USD 0,80/cm^3, hitung penghematan total. (Kunci: 60×0,80 + 2,5×40 = USD 148). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya operasional tungku stress relief.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok orientasi/support menuju aturan fitur dasar Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur keberhasilan DFAM hanya dari bobot komponen akhir tanpa memantau volume support yang dibuang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Aturan Fitur Geometri Dasar: Dinding, Pin, Lubang, dan Celah</h2></summary>

<p><strong>Catatan:</strong> Menyediakan acuan angka awal untuk ketebalan dinding, rusuk, pin tegak, lubang, dan celah gerak komponen AM.</p>

  <details>
  <summary><h3>A. Ketebalan Dinding Minimum dan Rasio Aspek</h3></summary>

  <p><strong>Catatan:</strong> Mencegah dinding roboh, berlubang, atau melengkung akibat rasio tinggi-ke-tebal berlebihan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tebal dinding aman untuk komponen L-PBF logam, MJF/SLS polimer, dan FDM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PBF logam: umumnya minimal 0,4–0,8 mm (konservatif &gt;= 1,0 mm)</li>
    <li>SLS/MJF PA12: minimal 0,5–0,8 mm (beban fungsional &gt;= 1,2–1,5 mm)</li>
    <li>Dinding terlalu tinggi dan tipis berisiko bergetar saat disapu recoater blade</li>
    <li>Tambahkan rusuk pengaku untuk panel datar luas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal dinding t_w (mm); tinggi dinding bebas H_w (mm); rasio aspek H_w / t_w.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas aman rasio dinding berdiri bebas umumnya H_w / t_w &lt;= 20–30 tergantung kekakuan bahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dinding pengaku PA12 setinggi H_w = 40 mm dengan t_w = 1,0 mm memiliki rasio 40 (rawan melengkung). Naikkan tebal menjadi 2,0 mm (rasio 20) atau pasang rusuk diagonal. Latihan: hitung rasio aspek untuk dinding t_w = 1,5 mm dan H_w = 30 mm. (Kunci: 20). (Sumber: additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910); ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas ketebalan dinding mikro fotopolimer PolyJet dibahas di Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai jendela konservatif/tipikal dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain sirip pendingin logam setebal 0,25 mm setinggi 40 mm pada cetak perdana.</p>

  </details>

  <details>
  <summary><h3>B. Diameter Pin, Tiang, dan Emboss Minimum</h3></summary>

  <p><strong>Catatan:</strong> Memastikan fitur menonjol kecil tercetak utuh dan terbaca jelas setelah pasca-proses.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ukuran minimum huruf timbul/tenggelam dan pin silinder agar tidak patah saat pembersihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pin tipis (&lt;1 mm logam atau &lt;2 mm polimer) rawan patah saat depowdering atau blasting</li>
    <li>Huruf emboss/deboss: tinggi minimal 4–5 mm, kedalaman 0,5 mm agar tetap terbaca pasca-blasting</li>
    <li>Pilih deboss (tenggelam) untuk nomor seri agar tidak mudah aus tergesek</li>
    <li>Tambahkan fillet pangkal pin untuk mengurangi risiko patah geser</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter pin d_p (mm) dan kedalaman huruf d_emb (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tinggi pin H_p &lt;= 5 × d_p agar tidak goyah ketika lapisan berikutnya diletakkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penandaan nomor revisi pada housing dicetak deboss sedalam 0,6 mm dan tinggi huruf 5 mm sehingga tetap tajam setelah bead blasting. Latihan: mengapa teks deboss lebih tahan aus daripada emboss? (Kunci: permukaannya terlindung di bawah bidang luar sehingga tidak langsung tergesek). (Sumber: additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pencetakan warna teks resolusi mikro dibahas pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung ketertelusuran identitas lot fisik pada Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat logo dengan ketebalan garis 0,15 mm yang hilang tak tercetak di ranjang serbuk.</p>

  </details>

  <details>
  <summary><h3>C. Desain Lubang, Bos Baut, dan Ulir Mekanik</h3></summary>

  <p><strong>Catatan:</strong> Menjaga keakuratan posisi lubang dan mencegah keretakan saat pengencangan baut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memutuskan kapan lubang dicetak langsung versus dibor pasca-cetak serta kapan memakai sisipan ulir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang kecil (&lt;1–2 mm) rentan tertutup serbuk atau thermal bleed</li>
    <li>Tambahkan allowance radial jika lubang harus di-reaming mencapai toleransi ketat</li>
    <li>Untuk ulir beban tinggi pada polimer, gunakan heat-set insert kuningan</li>
    <li>Pada logam, selalu tap/bor ulang ulir penting pasca-cetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter nominal d_nom (mm) dan kelonggaran radial a_r (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan bos baut: diameter luar bos D_bos &gt;= 2 × d_nom untuk menahan tegangan tumpu kepala baut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lubang baut M6 (d_nom = 6 mm) pada bracket logam diberi D_bos minimal 12 mm dan tepi ke sisi luar &gt;= 1,5 × d_nom. Latihan: tentukan diameter luar bos minimum untuk baut M8. (Kunci: 16 mm). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel offset diameter CAD spesifik MJF ada pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan langsung pada dudukan baut bracket Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak ulir halus M3 langsung pada PBF logam dan memaksa baut masuk tanpa tap ulang.</p>

  </details>

  <details>
  <summary><h3>D. Celah Gerak (Clearance) untuk Perakitan Print-in-Place</h3></summary>

  <p><strong>Catatan:</strong> Merancang sambungan engsel atau rantai bergerak langsung dari printer tanpa menyatu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan celah minimum antar-bagian bergerak sesuai kekasaran dan akurasi proses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SLS/MJF polimer: celah gerak minimal 0,3–0,5 mm</li>
    <li>FDM: celah minimal 0,4–0,6 mm tergantung kalibrasi ekstruder</li>
    <li>PBF logam: umumnya &gt;= 0,5–0,8 mm (jarang disarankan print-in-place karena sulit melepas support)</li>
    <li>Berikan jalur terbuka agar serbuk sisa dapat keluar dari engsel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah nominal radial c_g (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan c_g &gt;= 2 × toleransi umum proses agar kedua bagian tidak saling menempel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: engsel pelindung PA12 memakai pin d = 5 mm di dalam lubang d = 5,8 mm (celah radial c_g = 0,4 mm) sehingga berputar mulus pasca-blasting. Latihan: celah radial berapa yang umum disarankan untuk komponen bergerak print-in-place SLS/MJF? (Kunci: 0,3–0,5 mm). (Sumber: additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Celah gerak mikro resin PolyJet dibahas pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prinsip konsolidasi Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai celah 0,1 mm pada ranjang serbuk sehingga pin dan selongsong menyatu permanen.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Audit Fitur Dasar DFAM</h3></summary>

  <p><strong>Catatan:</strong> Menyusun gerbang pemeriksaan cepat sebelum model diserahkan untuk simulasi cetak atau penawaran vendor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kepatuhan lima fitur dasar (dinding, pin, lubang, chamfer, celah) pada gambar kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Periksa ketebalan dinding terendah di seluruh model (section view)</li>
    <li>Cek keberadaan huruf terlalu kecil atau sudut lancip mudah rompal</li>
    <li>Pastikan seluruh lubang baut punya jarak tepi cukup dan stok finishing jelas</li>
    <li>Verifikasi setiap celah gerak dapat dibersihkan dari serbuk/support</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kepatuhan fitur dasar = (butir lulus / 5) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan mengirim file penawaran sebelum skor mencapai 100% atau deviasi diberi catatan eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tinjauan cepat menemukan dinding penahan klip hanya 0,4 mm (batas 1,0 mm) sehingga langsung ditebalkan sebelum cetak pertama. Latihan: metode tampilan CAD apa yang paling efektif memeriksa dinding tipis tersembunyi? (Kunci: potongan penampang / cross-section view). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pemeriksaan interferensi rakitan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju kendali distorsi termal Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan model 3D utuh ke vendor tanpa mengecek penampang dinding dalam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Desain Mengendalikan Distorsi Termal dan Tegangan Sisa</h2></summary>

<p><strong>Catatan:</strong> Mengurangi risiko lengkung, retak, dan tabrakan recoater pada proses berbasis panas melalui keseragaman massa dan penempatan rusuk.</p>

  <details>
  <summary><h3>A. Pencegahan Penumpukan Massa Tebal (Thermal Mass)</h3></summary>

  <p><strong>Catatan:</strong> Menghindari zona logam/polimer padat tebal yang mendingin lambat dan menarik dinding sekitar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan shelling dan fillet peralihan agar laju pendinginan penampang lebih seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian masif tebal menyimpan panas lebih lama dan memicu penyusutan tak merata</li>
    <li>Lakukan pengosongan inti (shelling) dengan kisi pengaku internal atau struktur tulang rusuk</li>
    <li>Jaga rasio ketebalan dinding maksimum terhadap minimum &lt;= 3:1</li>
    <li>Meringankan bobot sekaligus menurunkan waktu cetak dan biaya bahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio keseragaman ketebalan R_t = t_max / t_min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika R_t &gt; 3 pada PBF logam atau polimer termal, wajib sisipkan transisi bertahap atau shelling.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dudukan silinder tebal 24 mm yang terhubung ke pelat 4 mm (R_t = 6) di-shell menjadi dinding 6 mm (R_t = 1,5) sehingga risiko lengkung turun drastis. Latihan: hitung R_t jika dinding 18 mm bertemu pelat 3 mm. (Kunci: 6,0). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi transien tegangan sisa elemen hingga penuh berada di rumpun Simulasi Proses AM.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep shelling Bab 6 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan blok padat tebal langsung ke sayap tipis tanpa fillet atau shelling.</p>

  </details>

  <details>
  <summary><h3>B. Menghindari Lompatan Luas Penampang Antar-Lapisan</h3></summary>

  <p><strong>Catatan:</strong> Mencegah garis cacat horizontal dan penyusutan mendadak akibat perubahan drastis area leleh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik lompatan luas penampang (cross-section jump) menggunakan grafik area lapisan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan luas lapisan mendadak memicu kejutan termal dan pergeseran dimensi</li>
    <li>Terjadi saat pelat datar horizontal tebal dicetak langsung di atas kaki sempit</li>
    <li>Mitigasi: putar komponen miring atau buat transisi bertahap menggunakan chamfer</li>
    <li>Pantau grafik area per lapisan di perangkat lunak slicer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio lompatan area R_A = A_k+1 / A_k antara lapisan berurutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Targetkan R_A sedekat mungkin ke 1,0–1,5; perbaiki orientasi bila muncul lonjakan &gt;2–3 kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meja datar dicetak tidur pada kaki kecil memicu lonjakan area 5 kali lipat tepat di bawah pelat; memiringkannya 35° meratakan profil area. Latihan: alat bantu visual slicer apa yang cepat mendeteksi risiko garis cacat horizontal? (Kunci: grafik luas penampang per lapisan / layer area plot). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan strategi pemindaian laser pulau (island scan) Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung prinsip orientasi Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan drastis area lapisan pada bagian atas T-beam logam.</p>

  </details>

  <details>
  <summary><h3>C. Desain Penjangkaran ke Pelat Dasar (Build Plate Anchoring)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah sudut komponen logam terangkat dan merobek penyangga akibat momen lentur termal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan penjangkaran kaku dan sudut bundar di permukaan kontak pertama terhadap pelat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut tajam 90° di dasar memusatkan tegangan tarik sisa yang memicu delaminasi</li>
    <li>Tambahkan fillet lebar atau blok pengorbanan sementara di sudut terluar</li>
    <li>Pastikan jarak offset potong (3–5 mm) tersedia untuk wire EDM/bandsaw</li>
    <li>Susun rusuk kaku pengikat sementara pada cabang tipis yang mudah bergeser</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi kaki potong h_cut (mm) dan panjang bentang dasar L_b (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan h_cut &gt;= 3–5 mm di bawah permukaan datum bawah apabila dilepas memakai gergaji pita.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bracket titanium panjang 150 mm diberi blok penyangga solid tipis di kedua ujung agar tak melengkung ke atas saat dicetak. Latihan: mengapa sudut lancip di tepi dasar mudah terkelupas pada L-PBF logam? (Kunci: konsentrasi tegangan sisa termal paling tinggi di sudut tajam). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan material pelat dasar dan pemanasan awal dibahas di Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelepasan substrat yang dibahas di Buku 14–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan komponen tanpa offset potong sehingga mata bandsaw memakan area fungsional bawah.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Miringkan Komponen terhadap Arah Recoater</h3></summary>

  <p><strong>Catatan:</strong> Mencegah gaya sapuan pisau recoater merobohkan dinding tipis atau tersangkut di tepi melengkung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sudut putar bidang datar (yaw angle) komponen terhadap gerakan recoater blade.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dinding datar panjang sejajar recoater menerima benturan serentak di seluruh lebarnya</li>
    <li>Putar komponen 10°–25° di bidang XY agar pisau menyapu secara bertahap dari satu sudut</li>
    <li>Posisikan fitur tinggi kuat di sisi depan untuk melindungi fitur tipis di belakang</li>
    <li>Hindari membuat garis tepi lurus penuh tegak lurus arah gerakan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut yaw psi (derajat) terhadap sumbu sapuan recoater.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah standar: jaga psi antara 10° dan 25° untuk dinding datar panjang atau rusuk tipis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rangka sirip radiator diputar psi = 15° di atas pelat sehingga pisau recoater melintas mulus tanpa getaran. Latihan: mengapa putaran 0°/90° murni berisiko pada pelat logam tinggi tipis? (Kunci: seluruh lebar tepi menerima gaya kejut recoater bersamaan). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Jenis pisau recoater (karet vs karbida) dibahas pada Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan penataan pelat bangun pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan puluhan bilah tipis sejajar garis lurus tepat melintasi pisau recoater.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Distorsi Melalui Prototipe Skala dan Kompensasi</h3></summary>

  <p><strong>Catatan:</strong> Mengantisipasi deformasi elastis sisa pada geometri panjang melalui uji cetak awal atau kompensasi balik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran CAD terkompensasi (pre-deformation) sederhana berdasarkan hasil ukur deviasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cetak kupon atau prototipe pertama untuk mengukur arah serta besar pelengkungan nyata</li>
    <li>Terapkan deformasi berlawanan arah sebesar 80–100% dari deviasi terukur</li>
    <li>Lakukan perlakuan stress relief sebelum pemotongan pelat dasar pada logam</li>
    <li>Verifikasi ulang bentuk pasca-kompensasi sebelum produksi batch</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deviasi lokal terukur e_m (mm); faktor kompensasi alpha_c (0,8–1,0); koreksi CAD = -alpha_c × e_m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan iterasi kompensasi bila seluruh fitur kritis berada di dalam separuh pita toleransi gambar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ujung lengan bracket sepanjang 120 mm melengkung naik e_m = +0,80 mm; pada model CAD putaran kedua ujung diturunkan -0,85 × 0,80 = -0,68 mm. Latihan: hitung koreksi bila e_m = -0,50 mm dan alpha_c = 0,80. (Kunci: +0,40 mm). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Kompensasi berbasis solver termomekanik otomatis berada di rumpun Simulasi Proses AM.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju aturan khusus proses Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan kompensasi balik sebelum menjalankan stress relief yang sama pada kedua putaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Adaptasi DFAM untuk Berbagai Kategori Proses AM</h2></summary>

<p><strong>Catatan:</strong> Merangkum perbedaan utama aturan desain antara PBF logam, PBF polimer (SLS/MJF), FDM, SLA/DLP, dan DED.</p>

  <details>
  <summary><h3>A. Ringkasan Aturan DFAM L-PBF Logam (ISO/ASTM 52911-1)</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan kendala utama logam laser: support termal, lubang buang, dan stress relief.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi 4 aturan paling kritis saat mendesain komponen L-PBF logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut overhang aman &gt;= 45° dari horizontal untuk meminimalkan support</li>
    <li>Sediakan lubang buang serbuk dan hindari rongga tertutup rapat</li>
    <li>Sertakan allowance pemesinan CNC untuk permukaan kontak/ulir presisi</li>
    <li>Sisakan ruang akses untuk pemotongan pelat dasar dan pelepasan support</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Referensi utama: ISO/ASTM 52911-1:2019 (khusus laser PBF logam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tinjau bersama aturan distorsi termal Bab 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: impelor pompa logam dirancang dengan sudu &gt;= 45°, lubang buang bawah, dan tambahan 1 mm stok bubut di leher poros. Latihan: standar mana yang khusus mengatur desain L-PBF logam? (Kunci: ISO/ASTM 52911-1:2019). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter proses laser VED detail dibahas pada Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan DFAM umum ke Buku 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan desain bebas penyangga polimer SLS langsung ke komponen L-PBF logam.</p>

  </details>

  <details>
  <summary><h3>B. Ringkasan Aturan DFAM PBF Polimer (SLS &amp; MJF)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan kebebasan penuh tanpa support sambil mengendalikan penyusutan termal dan pembersihan serbuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan keunggulan bebas support polimer untuk konsolidasi bagian kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bebas penyangga memungkinkan penggabungan bagian rumit dan penumpukan 3D penuh</li>
    <li>Tetap patuhi batas dinding minimum &gt;= 0,5–0,8 mm dan shelling bagian tebal 2–3 mm</li>
    <li>Lubang dan saluran dalam minimal &gt;= 1,5 mm agar serbuk mudah dikeluarkan</li>
    <li>Beri celah &gt;= 0,3 mm untuk bagian bergerak print-in-place</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Referensi umum: ISO/ASTM 52911-2:2019 dan panduan penyedia MJF/SLS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kompensasi offset lubang CAD untuk menekan penyempitan akibat penyusutan termal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rantai fleksibel PA12 dicetak melingkar penuh dalam satu kotak bangun tanpa satu pun support. Latihan: mengapa komponen SLS/MJF dapat ditumpuk penuh secara 3D di dalam build box? (Kunci: serbuk yang tidak meleleh menopang penuh lapisan di atasnya). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian teknis agen fusing/detailing MJF dibahas penuh pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan DFAM umum ke Buku 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain blok nilon padat setebal 20 mm tanpa shelling.</p>

  </details>

  <details>
  <summary><h3>C. Ringkasan Aturan DFAM Material Extrusion (FDM/FFF)</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan desain dengan lebar jalur nosel, batas jembatan pendek, dan kelemahan kuat tarik sumbu Z.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tebal dinding minimum kelipatan lebar ekstrusi nosel dan batas sudut overhang FDM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebal dinding ideal adalah kelipatan genap lebar garis nosel (misal 2–4 × 0,4 mm)</li>
    <li>Kekuatan antar-lapisan sumbu Z jauh lebih rendah dibanding arah filamen XY</li>
    <li>Jembatan horizontal pendek dapat dicetak namun overhang curam (&gt;45°) butuh support</li>
    <li>Gunakan lubang teardrop dan chamfer bawah 45° untuk menekan bekas support kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter nosel standar d_n (lazim 0,4 mm) dan lebar ekstrusi w_ext (~1,05–1,2 × d_n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan t_w &gt;= 2 × w_ext untuk dinding struktural ringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bracket plastik FDM memakai tebal dinding 1,6 mm (4 lintasan nosel 0,4 mm) dan dicetak tidur agar beban tarik sejajar garis filamen. Latihan: berapa tebal dinding kelipatan 4 lintasan untuk lebar garis 0,4 mm? (Kunci: 1,6 mm). (Sumber: additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas setelan suhu ekstruder atau merek printer desktop.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding mudah saat membuat prototipe murah sebelum cetak logam.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain dinding 1,0 mm untuk nosel 0,6 mm sehingga lapisan dalam terputus-putus.</p>

  </details>

  <details>
  <summary><h3>D. Ringkasan Aturan DFAM Vat Photopolymerization (SLA/DLP)</h3></summary>

  <p><strong>Catatan:</strong> Menjaga kualitas detail halus sekaligus mencegah efek vakum (suction cup) dan jebakan resin cair.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang lubang pelepas tekanan dan posisi miring untuk mencegah gagal cetak SLA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mampu mencetak detail sangat halus dan permukaan mulus</li>
    <li>Komponen berongga menghadap pelat memicu efek suction cup yang merusak film FEP atau memutus support</li>
    <li>Wajib tambahkan lubang ventilasi/drainase &gt;= 2–3 mm di sisi dekat platform</li>
    <li>Miringkan komponen datar 15°–30° untuk mengurangi luas penampang tarik per lapisan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek suction cup terjadi saat rongga tertutup menarik resin melawan arah angkat platform.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek setiap irisan slicer guna memastikan tidak ada pulau melayang (island) tanpa support.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: casing jam tangan SLA dimiringkan 25° dan diberi 2 lubang drainase 2,5 mm di bagian belakang agar tidak robek saat diangkat dari tangki resin. Latihan: apa tujuan utama lubang drainase dekat platform pada cetak SLA berongga? (Kunci: memutus efek vakum suction cup dan mengalirkan resin sisa). (Sumber: additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia fotoresin tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum perbandingan lintas proses AM.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak cangkir menghadap ke bawah rapat di atas platform SLA tanpa lubang ventilasi.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Aturan DFAM DED (Laser &amp; WAAM)</h3></summary>

  <p><strong>Catatan:</strong> Menekankan near-net-shape, sudut overhang terbatas, dan alokasi penuh pemesinan CNC akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan aturan DFAM komponen DED besar dari aturan PBF mikro.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dinding WAAM tebal (2–8 mm) dan kasar sehingga selalu butuh stok machining CNC akhir</li>
    <li>Lubang kecil (&lt;15 mm) ditutup rapat lalu dibor setelah selesai</li>
    <li>Batas sudut overhang aman tanpa meja putar 5-sumbu sekitar 25°–35° dari vertikal</li>
    <li>Rancang jari-jari dalam besar agar pisau milling pasca-cetak dapat masuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rincian standar desain DED mengacu pada ASTM F3413-19e1 (Buku 15).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan dua file CAD berbeda: model near-net-shape untuk deposisi dan model akhir untuk CNC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: flens besar WAAM diberi allowance 2 mm per sisi untuk diratakan bubut akhir. Latihan: bagaimana penanganan terbaik untuk lubang baut M8 pada komponen WAAM? (Kunci: tidak dicetak/ditutup penuh lalu dibor pasca-cetak). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan laju kawat dan dilusi DED penuh ada pada Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan DFAM umum ke Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin desain kisi mikro 0,8 mm ke proses WAAM berkolam leleh lebar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Desain Saluran Internal, Pendingin Konformal, dan Fluida</h2></summary>

<p><strong>Catatan:</strong> Merancang geometri aliran melengkung bebas support, penampang self-supporting, serta permukaan dalam mudah dibersihkan.</p>

  <details>
  <summary><h3>A. Penampang Saluran Self-Supporting (Teardrop, Diamond, Hex)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah profil bulat menjadi bentuk atap lancip agar saluran horizontal bebas penyangga dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih profil penampang saluran yang tepat untuk meminimalkan kehilangan tekanan dan support.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran bulat horizontal besar rawan melorot di puncak tanpa penyangga</li>
    <li>Profil teardrop mempertahankan kelancaran dasar bulat dengan atap lancip 45°</li>
    <li>Profil diamond cocok untuk saluran kecil berorientasi fleksibel</li>
    <li>Jaga kesetaraan luas penampang agar kecepatan aliran tetap konsisten</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter hidrolik D_h = (4 × A) / P_kel (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengubah bulat menjadi teardrop, sesuaikan ukuran sehingga D_h mendekati nilai nominal desain fluida.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran oli diameter 10 mm diubah menjadi teardrop dengan atap 45° sehingga tercetak utuh bebas penyangga pada PBF logam. Latihan: profil saluran mana yang memadukan dasar bulat mulus dan atap 45° bebas support? (Kunci: teardrop). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis turbulensi detail berada pada rumpun Mekanika Fluida.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada studi kasus ducting Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat saluran horizontal bundar diameter 20 mm di logam lalu penuh penyangga internal.</p>

  </details>

  <details>
  <summary><h3>B. Minimasi Rugi Tekan Melalui Lengkungan Mulus (Smooth Sweeps)</h3></summary>

  <p><strong>Catatan:</strong> Menggantikan siku bor 90° tajam dengan jalur lengkung kontinu untuk efisiensi hidrolik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami penurunan koefisien rugi belokan (minor loss) dari geometri lengkung cetak 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengeboran CNC memaksa belokan tajam 90° yang memicu separasi aliran dan kavitasi</li>
    <li>AM memungkinkan rasio jari-jari belokan R/D &gt;= 1,5–2,0 tanpa biaya tambahan</li>
    <li>Menghemat daya pompa dan menurunkan kebisingan getaran fluida</li>
    <li>Bantu pembersihan serbuk sisa agar tak tersangkut di sudut mati</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi tekan minor delta_P = K_L × (rho × v^2 / 2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>K_L belokan mulus jauh lebih kecil dibanding siku tajam 90° sehingga menurunkan beban pompa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manifold hidrolik yang diubah ke jalur lengkung R = 2D memangkas penurunan tekanan sebesar 35% pada debit sama. Latihan: sebutkan manfaat ganda belokan mulus selain menurunkan pressure drop. (Kunci: mengurangi kavitasi/separasi aliran dan mempermudah pengeluaran serbuk). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran kekasaran dalam saluran memakai CT scan dibahas di Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti perbaikan kinerja ducting Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menyalin jalur pipa bor bersiku 90° tajam ke dalam file cetak 3D.</p>

  </details>

  <details>
  <summary><h3>C. Desain Saluran Pendingin Konformal pada Cetakan</h3></summary>

  <p><strong>Catatan:</strong> Mengikuti kontur permukaan rongga panas untuk menyerap kalor merata dan memangkas waktu siklus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jarak konstan saluran pendingin ke dinding rongga tanpa merusak kekuatan tekan cetakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran konformal mengikuti lekuk 3D rongga, bukan sekadar garis bor lurus</li>
    <li>Menjaga jarak seragam terhadap permukaan panas menurunkan hotspot dan warpage produk injeksi</li>
    <li>Berikan jarak aman dinding saluran ke permukaan rongga minimal &gt;= 1,5–2,0 × diameter saluran</li>
    <li>Rancang minimal dua akses luar untuk pembersihan serbuk dan sambungan selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter saluran d_cool (mm) dan jarak pusat saluran ke rongga L_offset (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan jarak L_offset &gt;= 1,5 × d_cool agar dinding cetakan kuat menahan tekanan injeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inti cetakan injeksi dengan saluran konformal d_cool = 4 mm menempatkan dinding aman &gt;= 6 mm dari permukaan rongga, memangkas waktu pendinginan 30%. Latihan: hitung L_offset minimum untuk d_cool = 5 mm dengan aturan 1,5×. (Kunci: 7,5 mm). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi tata letak pendinginan cetakan lanjut merujuk pada rumpun perancangan mold.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai tambah tinggi AM dibanding CNC.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan saluran pendingin terlalu dekat ke dinding rongga hingga retak saat tekanan injeksi.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Kantong Mati dan Strategi Pembersihan Serbuk</h3></summary>

  <p><strong>Catatan:</strong> Memastikan tidak ada serbuk sinter atau cairan sisa yang terjebak di percabangan dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menempatkan port bilas tambahan pada manifold bercabang rumit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap cabang buntu atau kantong rendah dapat memerangkap serbuk logam/polimer</li>
    <li>Buat jalur menerus lurus atau pasang lubang akses bilas berulir (service port)</li>
    <li>Gunakan bola baja/getaran terkendali atau udara tekan dari kedua ujung</li>
    <li>Lakukan inspeksi boroskop atau X-ray pada saluran kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksesibilitas jalur aliran bersih dari titik masuk hingga titik keluar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup port bilas servis menggunakan sumbat ulir NPT/BSP setelah pembersihan lulus inspeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manifold pendingin bercabang tiga diberi port bilas lurus di ujung tikungan agar udara tekan membersihkan seluruh jalur lalu ditutup sumbat baja. Latihan: bagaimana cara membersihkan saluran dalam bercabang rumit yang memiliki sudut mati? (Kunci: tambahkan lubang akses bilas sementara yang ditutup sumbat pasca-bersih). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik NDT pemetaan sumbatan saluran dibahas pada Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas fungsi sebelum pengujian aliran.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan saluran pendingin internal tanpa verifikasi aliran sehingga tersumbat serbuk saat uji jalan.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Kekasaran Permukaan Internal terhadap Aliran</h3></summary>

  <p><strong>Catatan:</strong> Mengantisipasi lonjakan gesekan dinding akibat permukaan as-built yang lebih kasar dari pipa bor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih proses penghalusan dalam (AFM/electropolishing) bila rugi tekan sangat sensitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Permukaan as-built PBF logam memiliki Ra 6–15 µm (lebih kasar dibanding bor halus Ra 1–2 µm)</li>
    <li>Kekasaran berlebih menaikkan faktor gesekan Darcy dan memicu penumpukan kotoran</li>
    <li>Opsi finishing internal: Abrasive Flow Machining (AFM), chemical/electro-polishing, atau vapor smoothing</li>
    <li>Perhitungkan pengurangan tebal dinding akibat proses poles dalam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekasaran relatif epsilon/D pada diagram Moody.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan margin pressure drop desain atau anggarkan finishing internal bila diameter saluran kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran udara berkecepatan tinggi dihaluskan dari Ra 10 µm menjadi Ra 2 µm menggunakan abrasive flow agar rugi tekan turun signifikan. Latihan: sebutkan salah satu teknik penghalusan permukaan khusus untuk saluran internal berliku. (Kunci: Abrasive Flow Machining / AFM atau electropolishing). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan diagram Moody lengkap merujuk pada rumpun Mekanika Fluida.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 menuju studi kasus bracket Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai asumsi pipa halus sempurna (epsilon = 0) saat menghitung pressure drop saluran logam as-built.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Redesain 1: Bracket Struktural</h2></summary>

<p><strong>Catatan:</strong> Mendemonstrasikan langkah demi langkah desain ulang bracket logam dari blok CNC menjadi komponen ringan hasil optimasi topologi.</p>

  <details>
  <summary><h3>A. Pemetaan Beban, Tumpuan, dan Baseline Bracket Lama</h3></summary>

  <p><strong>Catatan:</strong> Mendokumentasikan massa, dimensi, faktor aman, dan biaya awal bracket konvensional sebelum dioptimasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun model baseline yang jelas untuk mengukur keberhasilan redesain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi 4 lubang baut tumpuan tetap dan 1 lubang pin beban utama</li>
    <li>Catat seluruh arah kasus beban (tarik vertikal, tekan, dan beban geser samping)</li>
    <li>Ukur massa baseline (misal 1,20 kg aluminium billet) dan rasio BTF</li>
    <li>Tetapkan target desain ulang: turun massa &gt;= 35%, faktor aman &gt;= 2,0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baseline massa M_0 = 1,20 kg; target M_1 &lt;= 0,78 kg; batas tegangan sigma_izin = sigma_y / 2,0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh kasus beban harus dimasukkan ke dalam model baseline agar perbandingan adil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bracket CNC baseline bermassa 1,20 kg dengan BTF = 6,5 menghabiskan 7,8 kg billet per unit dan menanggung beban 5 kN vertikal serta 2 kN lateral. Latihan: hitung target massa maksimum jika target reduksi ditetapkan 40%. (Kunci: 0,72 kg). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji beban laboratorium fisik penuh (Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tahap input freeze dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai redesain tanpa data baseline sehingga klaim penghematan massa tak bisa dibuktikan.</p>

  </details>

  <details>
  <summary><h3>B. Penentuan Design Space, Preserve, dan Obstacle Region</h3></summary>

  <p><strong>Catatan:</strong> Mengisolasi lubang baut/pin dan area kunci pas sebelum menjalankan optimasi topologi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun tiga volume geometri utama pada model optimasi bracket.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Preserve region: cincin tebal 4 mm di sekitar 4 lubang baut dan lubang pin utama</li>
    <li>Obstacle region: silinder ruang masuk baut/kunci soket dan bidang pelat pemasangan</li>
    <li>Design space: blok amplop maksimum penghubung antar-preserve region</li>
    <li>Tetapkan filter simetri dan diameter batang minimum 4 mm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga tipe volume: Design Space, Preserve (Non-Design), dan Obstacle (Keep-Out).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh preserve region terhubung mulus ke design space melalui kontak bonded.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: empat bos baut diberi preserve ring setebal 4 mm dengan silinder obstacle d = 18 mm di atasnya agar bebas kunci soket M8. Latihan: mengapa bidang pemasangan bawah juga harus diberi obstacle region? (Kunci: mencegah algoritma menumbuhkan material ke dalam pelat dasar). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah pemodelan CAD spesifik satu merek perangkat lunak tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4.A dan Bab 5.C secara nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus preserve region hingga ukuran lubang baut tergerus oleh solver.</p>

  </details>

  <details>
  <summary><h3>C. Menjalankan Optimasi Topologi dan Interpretasi Hasil</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi keluaran bentuk organik pada tiga target fraksi volume berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kandidat fraksi volume yang menyeimbangkan penurunan bobot dan kemudahan cetak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji variasi fraksi volume f_v: 0,25, 0,35, dan 0,45</li>
    <li>Amati pembentukan struktur rangka segitiga (truss alami) penghubung pin ke tumpuan</li>
    <li>Singkirkan cabang menggantung terlalu tipis yang gagal memenuhi aturan d_min</li>
    <li>Pilih kandidat terbaik dengan margin faktor aman di atas 2,0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengurangan bobot = (M_0 - M_opt) / M_0 × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika salah satu kasus beban memicu defleksi berlebih, naikkan target f_v sedikit (misal 0,25 → 0,35).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil f_v = 0,35 menghasilkan bracket bermassa 0,68 kg (hemat 43,3% dari 1,20 kg) dengan defleksi puncak 0,18 mm (&lt; batas 0,25 mm). Latihan: hitung persen penurunan massa dari 1,20 kg menjadi 0,68 kg. (Kunci: 43,3%). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori algoritma SIMP dirujuk singkat ke Bab 4.B.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: ISO/ASTM 52910:2018). Menghubungkan teori topologi Bab 4 ke geometri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih fraksi volume terlalu ekstrem (0,10) sehingga cabang putus atau terlalu rapuh dicetak.</p>

  </details>

  <details>
  <summary><h3>D. Smoothing CAD, Chamfer 45°, dan Pemilihan Orientasi</h3></summary>

  <p><strong>Catatan:</strong> Mentransformasi mesh kasar menjadi bentuk halus ramah cetak L-PBF tanpa support berlebih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoptimalkan orientasi dan mengganti overhang landai bracket dengan rusuk miring 45°.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bangun ulang mesh menjadi CAD B-Rep halus dengan fillet persimpangan R &gt;= 3 mm</li>
    <li>Tambahkan chamfer 45° pada permukaan bawah bos lubang pin</li>
    <li>Tambahkan allowance CNC 1,0 mm pada lubang pin dan bidang alas datum</li>
    <li>Putar bracket miring 35°–45° di ruang bangun untuk meminimalkan luas downskin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stok machining a_m = 1,0 mm pada permukaan fungsional datum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan volume support pada tiga kandidat orientasi (0°, 45°, 90°) sebelum menetapkan final.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memiringkan bracket 45° dan menambahkan chamfer bawah memangkas volume support dari 52 cm^3 menjadi 14 cm^3 (turun 73%). Latihan: hitung persentase penghematan support tersebut. (Kunci: 73,1%). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrograman support mesin L-PBF spesifik berada pada Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 dan Bab 9 secara terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan lubang pin presisi as-built tanpa tambahan stok allowance untuk reaming.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Akhir FEA dan Perbandingan Hasil Redesain</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan performa massa, tegangan puncak, support, dan biaya antara desain awal dan akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel evaluasi akhir sebelum bracket diserahkan ke tahap cetak produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji ulang FEA statis dan beban samping pada model CAD halus final</li>
    <li>Pastikan faktor aman n_s &gt;= 2,0 di seluruh titik tumpu baut</li>
    <li>Verifikasi pengurangan massa, jumlah support, dan estimasi biaya total</li>
    <li>Arsipkan paket berkas STEP, gambar 2D GD&amp;T, dan laporan FEA</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan verifikasi desain (Design Verification Report).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Komponen siap rilis cetak bila seluruh target kinerja dan batas DFAM terpenuhi 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bracket akhir mencatat massa 0,71 kg (turun 40,8%), n_s = 2,25, dan bebas retak pada uji beban prototipe. Latihan: sebutkan 3 dokumen wajib yang diserahkan ke tim produksi bersama file cetak. (Kunci: file CAD akhir/near-net-shape, gambar 2D dengan datum/allowance, dan laporan verifikasi FEA). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur uji tarik/NDT batch produksi dijelaskan di Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan alur redesain struktural menuju kasus fluida Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim file STL tanpa gambar 2D penanda datum dan batas finishing CNC.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi Kasus Redesain 2: Ducting dan Manifold Aliran</h2></summary>

<p><strong>Catatan:</strong> Mendemonstrasikan konsolidasi rakitan, perbaikan profil aliran, dan penghapusan support pada saluran fluida udara/cair.</p>

  <details>
  <summary><h3>A. Audit Rakitan Ducting Lama (BOM &amp; Rugi Tekan)</h3></summary>

  <p><strong>Catatan:</strong> Memetakan jumlah bagian, potensi kebocoran sambungan, dan rugi tekan tinggi pada saluran konvensional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi area perbaikan utama pada sistem saluran bercabang multi-bagian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran lama terdiri dari pipa lurus, siku las 90°, flens baut, dan gasket karet</li>
    <li>Titik bocor paling sering muncul di sambungan gasket dan lasan tipis</li>
    <li>Siku tajam memicu turbulensi dan penurunan tekanan tinggi</li>
    <li>Catat debit target dan batas penurunan tekanan maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah komponen awal n_0; rugi tekan awal delta_P_0 (kPa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan saringan tiga pertanyaan Bab 3 untuk menetapkan bagian mana yang wajib tetap modular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rakitan ducting terdiri dari 9 bagian (pipa, 2 siku las, 2 flens, gasket, baut) dengan rugi tekan 4,8 kPa dan waktu rakit 25 menit. Latihan: sebutkan 2 pemicu utama mengapa ducting cocok didesain ulang untuk AM. (Kunci: konsolidasi menghilangkan bocor/rakit dan belokan mulus menurunkan rugi tekan). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan kipas atau pompa penggerak utama.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode audit BOM Bab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan akses servis sensor suhu yang terpasang pada badan ducting.</p>

  </details>

  <details>
  <summary><h3>B. Perancangan Jalur Lengkung Halus dan Transisi Penampang</h3></summary>

  <p><strong>Catatan:</strong> Mengubah sambungan pipa siku menjadi kurva kontinu berjari-jari besar dengan transisi luas mulus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meminimalkan perubahan kecepatan mendadak dan rugi gesek sepanjang ducting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah transisi bulat-ke-persegi secara bertahap (lofting halus) tanpa lonjakan luas</li>
    <li>Pertahankan jari-jari lengkung tengah &gt;= 1,5 × diameter saluran</li>
    <li>Hilangkan flens perantara dan ganti dengan dinding terpadu seragam 1,5–2,0 mm</li>
    <li>Tambahkan rusuk pengaku tipis luar untuk menahan getaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio luas masuk-keluar A_out / A_in dan jari-jari belokan R_bend / D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tebal dinding luar mencukupi tekanan kerja dalam (cek tegangan cincin sigma = P × r / t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran udara berjari-jari R_bend = 1,8D dengan transisi lofting mulus menurunkan rugi tekan dari 4,8 kPa menjadi 2,9 kPa (turun 39,6%). Latihan: hitung tegangan cincin dinding pada tekanan P = 0,2 MPa, r = 25 mm, t = 2 mm. (Kunci: 2,5 MPa). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi aliran kompresibel supersonik berada di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 13.B pada geometri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecilkan penampang saluran di tikungan demi ruang tanpa mengecek lonjakan kecepatan aliran.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Profil Teardrop dan Orientasi Bebas Support Dalam</h3></summary>

  <p><strong>Catatan:</strong> Menghindari penyangga terperangkap di dalam ducting dengan memodifikasi atap penampang dan orientasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh dinding dalam ducting memenuhi syarat self-supporting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah penampang cabang horizontal menjadi profil teardrop 45° atau diamond</li>
    <li>Orientasikan ducting vertikal bila memungkinkan sehingga seluruh lingkaran bebas support</li>
    <li>Periksa penampang irisan slicer untuk mendeteksi overhang tersembunyi</li>
    <li>Hilangkan flens luar yang melayang tanpa gusset miring 45°</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut atap dalam &gt;= 45° dari bidang horizontal cetak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sudut cabang &lt;45°, belokkan jalur atau ubah profil puncak menjadi segitiga lancip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran bercabang Y didesain vertikal dengan sudut cabang 50° dari horizontal sehingga 100% bebas penyangga internal. Latihan: mengapa mencetak ducting berdiri vertikal sering menjadi solusi terbaik? (Kunci: dinding saluran melingkar menjadi tegak lurus bidang XY sehingga bebas support internal). (Sumber: ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan khusus celah gerak MJF dirujuk ke Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 8, Bab 9, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak ducting besar tidur datar sehingga bagian dalam penuh support tipis yang mustahil dilepas.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Pembersihan Serbuk dan Penyatuan Flens Ujung</h3></summary>

  <p><strong>Catatan:</strong> Menjamin hasil cetak mudah dibersihkan dari serbuk dan mudah dibautkan ke rakitan pabrik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan akses pembersihan dan datum dudukan baut di kedua ujung saluran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung terbuka ducting menjadi jalur utama penyedotan dan blasting serbuk dalam</li>
    <li>Tambahkan chamfer 45° atau gusset penopang di bawah flens ujung baut</li>
    <li>Sediakan stok machining 0,8 mm pada bidang muka flens yang bertemu gasket</li>
    <li>Tandai arah aliran fluida (panah emboss) langsung di dinding luar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran ketebalan flens t_fl (mm) dan kedalaman alur gasket.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ruang kunci pas tersedia penuh di sekitar lubang baut flens.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ducting baru terdiri dari 1 badan cetak tunggal (MJF PA12 untuk suhu rendah atau L-PBF AlSi10Mg untuk suhu tinggi) dengan panah arah aliran emboss 5 mm. Latihan: mengapa bidang muka flens sambungan gasket tetap diberi stok machining tipis pada logam? (Kunci: menjamin kerataan bidang segel bebas bocor). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan jenis karet gasket berada di luar lingkup bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke uji watertightness dan kebocoran Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan ruang bebas kepala kunci pas saat menempelkan baut terlalu dekat ke dinding saluran.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Hasil Redesain: Bobot, Waktu Rakit, dan Performa</h3></summary>

  <p><strong>Catatan:</strong> Mengkuantifikasi manfaat keseluruhan ducting terpadu dibanding rakitan konvensional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan sebelum-dan-sesudah untuk persetujuan manajemen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan jumlah part (9 → 1), waktu rakit (25 menit → 3 menit), dan rugi tekan (-40%)</li>
    <li>Catat pengurangan bobot dan penghapusan risiko kebocoran las</li>
    <li>Hitung titik impas volume jika dibandingkan dengan biaya cetakan injeksi/cor</li>
    <li>Uji prototipe pada aliran nyata sebelum produksi seri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase pengurangan part = (9-1)/9 × 100% = 88,9%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan penghematan operasional (energi pompa turun) ke perhitungan TCO jangka panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski harga cetak satuan sedikit di atas pipa las sederhana, penghematan rakit, nihil bocor, dan penurunan rugi tekan 40% melunasi selisih dalam 6 bulan operasi. Latihan: hitung persen penghematan waktu rakit dari 25 menit menjadi 3 menit. (Kunci: 88%). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen logistik pabrik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup dua studi kasus redesain menuju ekonomi desain Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan redesain ducting hanya dari harga beli barang tanpa menghitung nilai penurunan pressure drop.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Ekonomi Desain dan Keberlanjutan DFAM</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan keputusan geometri (tinggi Z, volume, support, konsolidasi) terhadap biaya produksi dan jejak limbah material.</p>

  <details>
  <summary><h3>A. Penggerak Biaya Utama yang Dikendalikan Desainer</h3></summary>

  <p><strong>Catatan:</strong> Memetakan bagaimana perubahan kecil di CAD langsung menaikkan atau menurunkan harga cetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurutkan tuas biaya desain utama pada proses PBF, MJF, dan FDM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume komponen dan jumlah support menentukan pemakaian bahan</li>
    <li>Tinggi maksimum Z dan kepadatan kemas ranjang menentukan beban jam mesin</li>
    <li>Jumlah permukaan yang wajib dimesin akhir (CNC) mendorong biaya post-processing</li>
    <li>Kompleksitas inspeksi (CT scan wajib vs kaliper) menambah biaya mutu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya unit C_tot = C_bahan + C_mesin + C_post + C_qc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan 80/20 desain: sekitar 70–80% biaya manufaktur terkunci pada tahap keputusan geometri CAD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memangkas tinggi Z bracket 30% dan menghilangkan 70% support menurunkan harga kuotasi vendor dari USD 320 menjadi USD 195 per unit. Latihan: sebutkan 3 keputusan CAD yang paling kuat menekan biaya AM. (Kunci: pengurangan volume/shelling, penurunan tinggi Z, dan penghapusan support/CNC tak perlu). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail akuntansi depresiasi mesin per proses dibahas di Buku 15 dan 16.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkuantifikasi pilihan orientasi Bab 8 dan support Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengejar pengurangan bobot 5 gram tambahan dengan mengorbankan 2 jam tambahan lepas support.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Nilai Daur Ulang Serbuk dan Limbah (Sustainability)</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan aspek keberlanjutan ISO/ASTM 52910 menjadi penghematan material nyata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan limbah material (waste fraction) antara permesinan blok padat dan AM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>ISO/ASTM 52910 menekankan evaluasi daur ulang serbuk, siklus hidup, dan trade-off biaya</li>
    <li>AM meminimalkan serbuk terbuang karena bagian besar dapat diayak dan dicampur ulang</li>
    <li>Minimasi support menurunkan volume limbah padat yang tak dapat didaur ulang</li>
    <li>Pengurangan bobot komponen bergerak (dirgantara/otomotif) menghemat bahan bakar sepanjang umur pakai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi pemanfaatan bahan U_mat = massa komponen / massa bahan baku habis pakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penghematan emisi kasar sebanding dengan pengurangan massa bahan baku dan bobot terbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: beralih dari blok CNC (BTF 8, limbah 87,5%) ke PBF logam (BTF 1,3, limbah 23%) memangkas konsumsi logam mentah &gt;83%. Latihan: hitung efisiensi pemanfaatan bahan U_mat bila BTF = 1,25. (Kunci: 80%). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis Life Cycle Assessment (LCA) ISO 14040 penuh berada pada bidang 09 Ilmu Lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain ringan Bab 4 ke dampak lingkungan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung AM selalu hijau tanpa memperhitungkan konsumsi listrik laser dan gas argon.</p>

  </details>

  <details>
  <summary><h3>C. Desain untuk Kebutuhan Volume: Prototipe vs Seri</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan tingkat kerumitan DFAM terhadap jumlah unit yang akan diproduksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan investasi waktu optimasi topologi layak dibanding desain cepat standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk 1–2 unit prototipe: utamakan kecepatan gambar dibanding optimasi berhari-hari</li>
    <li>Untuk seri 100–5.000 unit: waktu rekayasa DFAM terbayar lunas oleh efisiensi bahan dan jam mesin</li>
    <li>Desain seri wajib memperhitungkan packing density di kotak bangun</li>
    <li>Pastikan kemudahan inspeksi berulang (go/no-go gauge)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengembalian waktu rekayasa = penghematan per unit × volume N - biaya jam rekayasa NRE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan optimasi mendalam hanya bila proyeksi N cukup besar atau nilai penurunan bobot sangat tinggi (dirgantara).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghemat USD 15/unit melalui DFAM pada produksi 500 unit memberi USD 7.500 (jauh menutup biaya 20 jam rekayasa USD 1.500). Latihan: berapa volume impas N_BE pada contoh tersebut? (Kunci: 100 unit). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema subsidi riset pemerintah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan pemilihan tahap produk Buku 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan 40 jam optimasi topologi demi mencetak satu buah jig sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Jebakan Toleransi Berlebih (Over-Engineering)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah biaya CNC melonjak akibat mencantumkan toleransi ketat pada permukaan non-fungsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilah permukaan yang wajib presisi dari permukaan bebas yang boleh dibiarkan as-built.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi ketat (±0,05 mm) pada seluruh badan memaksa finishing CNC mahal di tiap sisi</li>
    <li>Beri toleransi ketat hanya pada datum, dudukan bearing, dan bidang segel</li>
    <li>Gunakan toleransi umum sesuai standar AM untuk dinding luar bebas</li>
    <li>Tinjau ulang gambar bersama biro jasa (DFM feedback) sebelum produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah fitur presisi n_crit sebagai pendorong utama biaya pemesinan akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan pada setiap simbol toleransi ketat: apakah perakitan benar-benar gagal bila dilonggarkan?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melonggarkan toleransi dinding luar bracket dari ±0,05 mm menjadi ±0,30 mm menghapus kebutuhan milling 3 sisi dan memangkas biaya USD 90/unit. Latihan: di permukaan mana saja toleransi ketat wajib dipertahankan? (Kunci: datum pemasangan, dudukan bearing/pin, dan bidang segel/gasket). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar GD&amp;T simbol lengkap dibahas pada cabang gambar teknik/metrologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Bab 2.C pada skala ekonomi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan toleransi ±0,02 mm seragam di seluruh permukaan model hasil cetak 3D.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Kasus Bisnis untuk Rapat Persetujuan Manajemen</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan dampak teknis dan finansial redesain DFAM secara ringkas dan berbasis angka.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur presentasi satu halaman yang membandingkan desain lama versus DFAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tampilkan perbandingan sejajar: bobot, jumlah part, waktu tunggu, biaya per unit, dan risiko</li>
    <li>Sertakan nilai manfaat tak langsung seperti penurunan rugi tekan atau kecepatan ke pasar</li>
    <li>Cantumkan rencana validasi prototipe pertama dan mitigasi kegagalan</li>
    <li>Mintakan persetujuan anggaran NRE serta kupon uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima metrik eksekutif: Bobot, Jumlah Part, Lead Time, Biaya/Unit, dan ROI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup proposal dengan keputusan jelas (Go / Revisi / Tahan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proposal bracket menampilkan pengurangan bobot 41%, penurunan biaya 22% di volume 300 unit, dan payback 14 bulan. Latihan: sebutkan 5 metrik utama yang sebaiknya ada pada ringkasan bisnis DFAM. (Kunci: bobot, jumlah part, waktu tunggu, biaya per unit, dan ROI/payback). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis keuangan DCF korporasi penuh di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan keputusan rilis menuju dokumentasi Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaparkan keindahan visual mesh warna-warni tanpa angka bobot, biaya, atau faktor aman.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Dokumentasi Desain, Komunikasi, dan Transfer Data</h2></summary>

<p><strong>Catatan:</strong> Menyelaraskan paket dokumen desain ke pemasok AM sesuai panduan komunikasi ISO/ASTM 52910.</p>

  <details>
  <summary><h3>A. Paket Data Teknis Lengkap (Technical Data Package / TDP)</h3></summary>

  <p><strong>Catatan:</strong> Memastikan operator maupun biro jasa menerima seluruh informasi yang dibutuhkan tanpa salah tafsir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun isi wajib TDP untuk pemesanan komponen AM berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model 3D solid (STEP) dan mesh resolusi tinggi (3MF/STL) dengan satuan eksplisit</li>
    <li>Gambar teknik 2D yang menunjukkan datum, toleransi kritis, dan area as-built vs finish CNC</li>
    <li>Spesifikasi material, standar acuan, perlakuan panas, dan persyaratan finishing permukaan</li>
    <li>Kriteria penerimaan inspeksi mutu dan kebutuhan kupon saksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Technical Data Package (TDP) adalah kumpulan terkendali seluruh berkas definisi produk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa nomor revisi di file 3D, gambar 2D, dan pesanan pembelian (PO) identik 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TDP bracket mencantumkan rev C di file STEP, gambar PDF, dan instruksi stress relief sebelum potong wire EDM. Latihan: sebutkan 3 komponen wajib TDP pemesanan AM. (Kunci: model 3D/mesh bersatuan, gambar 2D bertoleransi/datum, dan spesifikasi material/post-processing). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; edufacturing.com (2026), 3D Printing &amp; Additive Manufacturing Standards (ISO/ASTM 52900/52910/52915)).</p>

  <h4>Batas Cakupan</h4>
  <p>Format khusus dirgantara MIL-STD TDP penuh berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat kontrol mutu penerimaan Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim hanya file STL polos lewat surel tanpa keterangan material, satuan, atau arah beban.</p>

  </details>

  <details>
  <summary><h3>B. Penandaan Orientasi, Arah Beban, dan Zona Support pada Gambar</h3></summary>

  <p><strong>Catatan:</strong> Mencegah vendor memutar orientasi secara sepihak yang merusak kekuatan atau permukaan fungsional.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan catatan gambar eksplisit untuk mengunci orientasi bangun dan zona terlarang support.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tandai vektor arah bangun Z (+Z) yang direkomendasikan atau disyaratkan</li>
    <li>Arsir zona no-support pada permukaan optik, saluran dalam, atau permukaan segel</li>
    <li>Tandai lokasi yang diizinkan untuk penempatan kupon saksi atau ukiran kode lot</li>
    <li>Sertakan catatan apakah sifat mekanik anisotropik memengaruhi lokasi uji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol arah bangun (+Z) dan zona larang penyangga (Keep-Out Support Zone).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Komunikasikan langsung dengan vendor bila orientasi wajib mengubah kapasitas nesting.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada gambar manifold, permukaan atas bibir segel ditandai 'NO SUPPORT' agar tidak kasar oleh bekas cabut penyangga. Latihan: mengapa lokasi penandaan nomor seri perlu ditetapkan pada gambar desain? (Kunci: mencegah pengukiran di zona konsentrasi tegangan tinggi). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan standar gambar teknik ISO 128/ASME Y14.5.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci hasil matriks orientasi Bab 8 ke lantai produksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan biro jasa memilih sendiri orientasi komponen struktural kritis tanpa konsultasi.</p>

  </details>

  <details>
  <summary><h3>C. Validasi Integritas Mesh dan Pemeriksaan Pra-Cetak</h3></summary>

  <p><strong>Catatan:</strong> Menghapus lubang permukaan, segitiga terbalik, dan cangkang terbuka sebelum slicing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan pemeriksaan kualitas berkas STL/3MF menggunakan prosedur audit mesh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan mesh berstatus watertight manifold (nol tepi terbuka / non-manifold edges)</li>
    <li>Perbaiki arah vektor normal segitiga yang terbalik (inverted normals)</li>
    <li>Periksa tidak ada volume cangkang ganda yang saling menumpuk</li>
    <li>Verifikasi ulang ukuran bounding box total setelah ekspor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status mesh: 0 open edges, 0 inverted normals, 0 self-intersections.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji pratinjau penampang lapisan slicer sebelum memulai cetak panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah konversi STL, software mendeteksi 12 open edges di sambungan fillet; diperbaiki sebelum dikirim sehingga tidak ada lapisan hilang saat slicing. Latihan: sebutkan 3 jenis cacat mesh umum yang dapat menggagalkan proses slicing. (Kunci: tepi terbuka/bocor, normal terbalik, dan permukaan saling potong). (Sumber: edufacturing.com (2026), 3D Printing &amp; Additive Manufacturing Standards (ISO/ASTM 52900/52910/52915)).</p>

  <h4>Batas Cakupan</h4>
  <p>Penulisan kode perbaikan mesh tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan topik format berkas Bab 1.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim file mesh berlubang ke vendor lalu menanggung biaya waktu tunggu perbaikan.</p>

  </details>

  <details>
  <summary><h3>D. Manajemen Revisi File dan Ketertelusuran Digital</h3></summary>

  <p><strong>Catatan:</strong> Menjamin tidak ada komponen lama yang tercetak akibat salah mengambil file di folder bersama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan penamaan berkas dan catatan perubahan desain (ECN) yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan konvensi nama baku: PartID_Rev_Material_Process_Date.3mf</li>
    <li>Simpan berkas usang di folder arsip terpisah dan hanya beri akses aktif ke revisi terbaru</li>
    <li>Catat setiap perubahan offset lubang atau ketebalan dinding dalam log ECN</li>
    <li>Tautkan versi file CAD dengan nomor seri batch pada laporan QA</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Engineering Change Notice (ECN) untuk pencatatan perubahan desain terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap perubahan geometri wajib menaikkan nomor revisi (misal Rev A → Rev B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penebalan bos baut dari 3 mm ke 4 mm dicatat pada ECN-012 dengan nama file baru BRK01_RevB_AlSi10Mg_LPBF.3mf. Latihan: mengapa penamaan file 'bracket_final_v2_fix.stl' sangat berisiko di produksi? (Kunci: tidak jelas revisi resminya dan rawan memicu salah cetak versi lama). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan sistem PLM/Git enterprise berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang ketertelusuran produksi Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa file revisi lama dengan nama sama sehingga riwayat perubahan hilang.</p>

  </details>

  <details>
  <summary><h3>E. Komunikasi Desain–Manufaktur (DFM Review Loop)</h3></summary>

  <p><strong>Catatan:</strong> Membangun umpan balik dua arah cepat antara desainer dan insinyur cetak sebelum rilis akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan sesi tinjauan DFM terstruktur untuk menangkap kendala produksi sejak dini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Undang operator mesin atau perwakilan biro jasa pada tinjauan model 3D</li>
    <li>Catat seluruh rekomendasi perubahan (support, orientasi, dinding, allowance)</li>
    <li>Sepakati batas tanggung jawab jika desain melanggar jendela tipikal</li>
    <li>Tutup seluruh action item sebelum tombol cetak pertama ditekan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berita acara DFM Review bertanda tangan tim desain dan tim produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan minimal 1 putaran DFM Review sebelum membekukan model untuk prototipe fungsional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam tinjauan 20 menit, operator menyarankan menambahkan chamfer 45° di kaki bos sehingga memangkas support 40% dan menghindari tabrakan recoater. Latihan: siapa dua peran kunci yang wajib hadir dalam rapat DFM Review AM? (Kunci: desainer produk/DFAM dan insinyur/operator manufaktur AM). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur negosiasi harga kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 menuju daftar periksa akhir Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang terisolasi tanpa berdiskusi dengan tim produksi hingga komponen gagal cetak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Peta Jalan Kompetensi DFAM dan Daftar Uji Kesiapan Akhir</h2></summary>

<p><strong>Catatan:</strong> Menyajikan panduan pengembangan kemampuan tim desain DFAM serta daftar periksa menyeluruh penutup Buku 17.</p>

  <details>
  <summary><h3>A. Kurikulum Bertahap Menguasai DFAM di Tim Teknik</h3></summary>

  <p><strong>Catatan:</strong> Menyusun urutan pembelajaran praktis dari pemahaman proses hingga optimasi topologi multi-beban.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan tiga tingkat kompetensi desainer AM (Dasar, Menengah, Lanjut).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat Dasar: pahami 7 kategori AM, batas dinding/overhang, chamfer 45°, dan lubang buang</li>
    <li>Tingkat Menengah: konsolidasi BOM, aturan orientasi, toleransi datum/allowance, dan TDP lengkap</li>
    <li>Tingkat Lanjut: optimasi topologi multi-load case, struktur kisi bergradien, dan pemodelan implisit</li>
    <li>Latihan langsung dengan proyek redesain bracket dan ducting nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kompetensi tim R_dfam = (desainer tersertifikasi internal / total desainer) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Targetkan minimal 1 insinyur tingkat menengah-lanjut memimpin tiap proyek redesain bernilai tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perusahaan memulai pelatihan internal 4 minggu berbasis studi kasus bracket lama sehingga seluruh tim mampu mengurangi support rata-rata 50%. Latihan: topik apa yang cocok dipelajari pada tingkat dasar sebelum masuk optimasi topologi? (Kunci: batas dinding/overhang, chamfer 45°, lubang buang, dan karakteristik proses AM). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Program sertifikasi resmi universitas dirujuk ke lembaga pendidikan terkait.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi penerapan standar organisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengajarkan perangkat lunak optimasi topologi rumit tanpa dasar proses cetak.</p>

  </details>

  <details>
  <summary><h3>B. Membangun Perpustakaan Aturan Desain dan Kupon Internal</h3></summary>

  <p><strong>Catatan:</strong> Menyimpan hasil nyata mesin internal agar desain masa depan makin cepat dan minim coba-coba.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kupon kalibrasi geometris mengacu pada konsep test artifact ISO/ASTM 52902.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cetak kupon standar berisi dinding bertingkat, lubang berbagai diameter, overhang, dan teks emboss</li>
    <li>Ukur batas fitur terkecil yang benar-benar tercetak bersih di mesin perusahaan</li>
    <li>Catat angka konservatif, tipikal, dan agresif milik sendiri</li>
    <li>Perbarui perpustakaan setiap kali mengganti material atau firmware mesin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Test artifact geometris (rujukan ISO/ASTM 52902) untuk memetakan akurasi dan resolusi mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil ukur aktual mesin internal sebagai acuan utama menggantikan brosur umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil cetak kupon menunjukkan lubang 2 mm masih akurat tetapi overhang 30° melorot; data ini langsung dimasukkan ke panduan desain internal tim. Latihan: standar ISO/ASTM mana yang mendefinisikan test artifact kemampuan geometris AM? (Kunci: ISO/ASTM 52902). (Sumber: edufacturing.com (2026), 3D Printing &amp; Additive Manufacturing Standards (ISO/ASTM 52900/52910/52915); additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian tarik kupon mekanik (Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan DFAM ke verifikasi kualitas mesin Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Bergantung selamanya pada tabel aturan umum internet tanpa menguji kemampuan mesin sendiri.</p>

  </details>

  <details>
  <summary><h3>C. Mengelola Ekspektasi dan Kesalahan Desain Paling Umum</h3></summary>

  <p><strong>Catatan:</strong> Merangkum kesalahan klasik insinyur konvensional saat pertama kali merancang untuk AM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit proyek desain untuk menyingkirkan lima jebakan klasik DFAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jebakan 1: menyalin desain blok CNC/injeksi tanpa konsolidasi atau pengurangan massa</li>
    <li>Jebakan 2: lupa lubang buang serbuk atau drainase pada rongga tertutup</li>
    <li>Jebakan 3: mengandalkan solver topologi tanpa verifikasi FEA halus dan keep-out alat</li>
    <li>Jebakan 4: mencantumkan toleransi logam ketat pada seluruh sisi as-built</li>
    <li>Jebakan 5: mengabaikan arah beban terhadap sumbu Z anisotropik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar lima jebakan klasik untuk tinjauan cepat pra-rilis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar ini sebagai slide pembuka dalam setiap sesi DFM Review.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tinjauan proyek pemula, 3 dari 5 jebakan langsung tertangkap (hilang lubang buang, sudut fillet bawah &lt;30°, dan tak ada allowance di lubang pin). Latihan: sebutkan 3 jebakan klasik desainer pemula saat berpindah ke AM. (Kunci: lupa lubang buang, toleransi ketat di semua sisi, dan mengabaikan anisotropi sumbu Z). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya bersifat rangkuman peringatan lintas proses.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: ISO/ASTM 52910:2018). Menghimpun seluruh bagian 'Kesalahan umum' penting dari Bab 1–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang kesalahan sama pada proyek berikutnya karena ketiadaan sesi pelajaran (lessons learned).</p>

  </details>

  <details>
  <summary><h3>D. Menyiapkan Transisi Mulus dari Desain ke Kontrol Kualitas (Buku 18)</h3></summary>

  <p><strong>Catatan:</strong> Menyelaraskan seluruh keluaran DFAM agar siap diaudit dan diuji pada tahap kontrol mutu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan dokumen serah terima dari tim desain (Buku 17) ke tim QA/inspeksi (Buku 18).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sertakan daftar fitur kritis (CTQ — Critical to Quality) pada gambar 2D</li>
    <li>Tentukan batas keberterimaan porositas, kerataan, dan uji beban fungsional</li>
    <li>Tandai lokasi yang disarankan untuk kupon saksi dan penandaan nomor seri</li>
    <li>Kirim revisi terkendali TDP tanpa ambiguitas satuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Critical to Quality (CTQ) adalah fitur yang kegagalannya langsung mengganggu fungsi atau keselamatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap CTQ pada gambar wajib memiliki metode ukur resmi yang disepakati bersama tim QA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lubang pin utama bracket ditandai CTQ-1 (wajib reaming dan ukur CMM), sedangkan dinding samping diberi toleransi umum AM. Latihan: siapa penerima utama daftar CTQ dan TDP dari tim desain? (Kunci: tim produksi dan tim kontrol kualitas / QA). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations).</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria penerimaan CT scan dan Archimedes penuh dibahas pada Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan estafet langsung menuju Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan produk ke tim QA tanpa menandai fitur CTQ yang wajib diukur 100%.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Uji Kesiapan Akhir DFAM (Final Sign-Off Checklist)</h3></summary>

  <p><strong>Catatan:</strong> Gerbang verifikasi akhir penutup Buku 17 sebelum berkas desain dilepas ke tahap produksi dan inspeksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelulusan lima kelompok checklist DFAM untuk persetujuan rilis akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok Nilai &amp; Batas: bebas tumpang tindih dengan rumpun perancangan/analisis penuh dan kasus bisnis tervalidasi</li>
    <li>Kelompok Geometri: dinding/pin/lubang/chamfer 45°/celah lulus jendela konservatif/tipikal</li>
    <li>Kelompok Topologi &amp; Kisi: FEA akhir lolos faktor aman, bebas bukaan buntu, dan keep-out alat aman</li>
    <li>Kelompok Proses &amp; Data: orientasi/support optimal, TDP lengkap bersatuan, revisi terkendali, dan DFM Review selesai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status Final Sign-Off: LULUS hanya jika seluruh butir keselamatan dan CTQ terpenuhi 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan rilis ke printer apabila masih ada satu butir kritis yang belum diverifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: redesain bracket memenuhi massa 0,71 kg, faktor aman 2,25, bebas support berlebih, dan TDP Rev B lengkap sehingga dinyatakan LULUS rilis cetak. Latihan: sebutkan 4 kelompok utama pada daftar uji kesiapan akhir DFAM. (Kunci: nilai/batas, geometri, topologi/kisi, dan proses/data). (Sumber: ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019), Additive manufacturing — Design — Requirements, guidelines and recommendations; ISO/ASTM 52911-1:2019 / 52911-2:2019, Design — Laser-based powder bed fusion; additive.tools (2026), DfAM Design Rules Checklist (berbasis EOS, GE Additive, Renishaw, ISO/ASTM 52910)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 17; lanjutan inspeksi dan kualifikasi mutu dibahas penuh pada Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyerahkan tongkat estafet rangkaian Manufaktur Aditif ke Buku 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melepas rilis desain final ke produksi tanpa menandatangani sign-off bersama tim manufaktur dan QA.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Rujukan</h2></summary>
<ul>
  <li>ISO/ASTM. (2018). <em>ISO/ASTM 52910:2018 (EN ISO/ASTM 52910:2019) — Additive manufacturing — Design — Requirements, guidelines and recommendations</em>. https://standards.iteh.ai/catalog/standards/cen/aac179cc-9d70-4788-93ec-9e6cfd1965f1/en-iso-astm-52910-2019</li>
  <li>ISO/ASTM. (2019). <em>ISO/ASTM 52911-1:2019 &amp; 52911-2:2019 — Additive manufacturing — Design — Powder bed fusion</em>.</li>
  <li>ISO/ASTM. (2021). <em>ISO/ASTM 52900:2021 — Additive manufacturing — Fundamentals and vocabulary</em>. https://edufacturing.com/3d-printing-standards/</li>
  <li>ISO/ASTM. <em>ISO/ASTM 52902 (Test artifacts: Geometric capability)</em> dan <em>ISO/ASTM 52915 (AMF file format)</em>. https://edufacturing.com/3d-printing-standards/</li>
  <li>additive.tools. (2026). <em>DfAM Design Rules Checklist (EOS, GE Additive, Renishaw, ISO/ASTM 52910)</em>. https://additive.tools/tools/dfam-checklist</li>
</ul>
</details>
