<h1>SQL untuk BI: Query dan Dashboard</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> SQL untuk BI (aggregation, window function, CTE, drill-down; dashboard: KPI, filter, drill-through); aplikasi (data analyst, BI developer); aplikasi di industri (perbankan, telco). TIDAK membahas SQL dasar (dibahas di Buku 01-06, rumpun Basis Data Relasional dan SQL)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem Power BI dan Tableau adalah perkakas BI utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; kerangka kerja terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Power BI dan Tableau adalah perkakas BI utama diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem bookmark menyesuaikan cerita data per peran pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bookmark menyesuaikan cerita data per peran pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem Power BI dan Tableau adalah perkakas BI utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dimensi hitung terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bookmark menyesuaikan cerita data per peran pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: SQL untuk BI: Query dan Dashboard untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem sparkline menunjukkan tren singkat di samping angka utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui batas keabsahan dan kegagalan model dashboard: KPI, filter, drill-through); Salah tafsir yang lazim mengenai dashboard: KPI, filter, drill-through); Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through); Sejarah singkat pemahaman tentang dashboard: KPI, filter, drill-through). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model dashboard: KPI, filter, drill-through)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Pada akhir subbab, pembaca sanggup membedakan dashboard: KPI dari filter dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through)</li>
    <li>Pokok kegagalan model dashboard: KPI pada subbab ini</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dashboard: KPI, filter, drill-through) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — dashboard: KPI; filter; drill-through) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dashboard: KPI, filter, drill-through) bertumpu pada pakem kelompok ini: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dashboard: KPI, filter, drill-through) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) diambil kasus yang memuat dashboard: KPI, lalu dashboard: KPI, filter, drill-through) dikerjakan mengikuti pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dashboard: KPI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dashboard: KPI, filter, drill-through) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dashboard: KPI, filter, drill-through) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai dashboard: KPI, filter, drill-through)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) dengan pakem Power BI dan Tableau adalah perkakas BI utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai dashboard: KPI, filter, drill-through)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dashboard: KPI dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai dashboard: KPI dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dashboard: KPI, filter, drill-through), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Istilah penyusunnya — dashboard: KPI; filter; drill-through) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dashboard: KPI, filter, drill-through).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dashboard: KPI, filter, drill-through), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) yang memuat dashboard: KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada dashboard: KPI, filter, drill-through) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dashboard: KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dashboard: KPI, filter, drill-through), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dashboard: KPI, filter, drill-through)") dan subbab berikutnya ("Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model dashboard: KPI, filter, drill-through)" sebagai bekal masuk; tanpa bekal itu, dashboard: KPI, filter, drill-through) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dashboard: KPI, filter, drill-through) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dashboard: KPI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dashboard: KPI dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dashboard: KPI, filter, drill-through) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — dashboard: KPI; filter; drill-through) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dashboard: KPI, filter, drill-through) diringkas oleh pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dashboard: KPI, filter, drill-through) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dashboard: KPI dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada dashboard: KPI, filter, drill-through), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dashboard: KPI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dashboard: KPI, filter, drill-through) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai dashboard: KPI, filter, drill-through)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai dashboard: KPI, filter, drill-through)" sebagai bekal masuk; tanpa bekal itu, dashboard: KPI, filter, drill-through) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang dashboard: KPI, filter, drill-through)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dashboard: KPI, filter, drill-through) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang dashboard: KPI, filter, drill-through)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dashboard: KPI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dashboard: KPI dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; dimensi hitung terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dashboard: KPI, filter, drill-through) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Unsur istilah yang menyusunnya (dashboard: KPI; filter; drill-through)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dashboard: KPI, filter, drill-through) diringkas oleh pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dashboard: KPI, filter, drill-through) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dashboard: KPI dari awal sampai akhir: rumusan soal, penerapan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti pada dashboard: KPI, filter, drill-through), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dashboard: KPI yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dashboard: KPI, filter, drill-through) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)") dan subbab berikutnya ("Sintesis sementara mengenai dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)" sebagai bekal masuk; tanpa bekal itu, dashboard: KPI, filter, drill-through) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai dashboard: KPI, filter, drill-through)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dashboard: KPI, filter, drill-through) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai dashboard: KPI, filter, drill-through)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Pada akhir subbab, pembaca sanggup membedakan dashboard: KPI dari filter dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dashboard: KPI dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dashboard: KPI, filter, drill-through), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Unsur istilah yang menyusunnya (dashboard: KPI; filter; drill-through)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dashboard: KPI, filter, drill-through).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dashboard: KPI, filter, drill-through), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) yang memuat dashboard: KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada dashboard: KPI, filter, drill-through) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dashboard: KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dashboard: KPI, filter, drill-through), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang dashboard: KPI, filter, drill-through)" sebagai bekal masuk; tanpa bekal itu, dashboard: KPI, filter, drill-through) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada dashboard: KPI, filter, drill-through) untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi (data analyst, BI developer)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem bookmark menyesuaikan cerita data per peran pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Teknik analisis terkait aplikasi (data analyst, BI developer)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (data analyst, BI developer); Penerapan aplikasi (data analyst, BI developer) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi (data analyst, BI developer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian teknik analisis terkait aplikasi (data analyst, BI developer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (data analyst dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (data analyst dalam teknik analisis terkait aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (data analyst, BI developer) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (data analyst; BI developer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi (data analyst, BI developer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (data analyst, BI developer) diringkas oleh pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (data analyst, BI developer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (data analyst dari awal sampai akhir: rumusan soal, penerapan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan pada aplikasi (data analyst, BI developer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (data analyst yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (data analyst, BI developer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (data analyst, BI developer) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi (data analyst, BI developer). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (data analyst, BI developer) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian teknik analisis terkait aplikasi (data analyst, BI developer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (data analyst tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait aplikasi (data analyst, BI developer)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (data analyst pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; kerangka kerja terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (data analyst, BI developer) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (data analyst, BI developer) bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (data analyst, BI developer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (data analyst, BI developer) diambil kasus yang memuat aplikasi (data analyst, lalu aplikasi (data analyst, BI developer) dikerjakan mengikuti pakem Power BI dan Tableau adalah perkakas BI utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (data analyst dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (data analyst, BI developer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (data analyst, BI developer) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (data analyst, BI developer) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (data analyst, BI developer) dengan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (data analyst, BI developer) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian teknik analisis terkait aplikasi (data analyst, BI developer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (data analyst dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (data analyst dalam teknik analisis terkait aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (data analyst, BI developer) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (data analyst; BI developer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi (data analyst, BI developer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (data analyst, BI developer) diringkas oleh pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (data analyst, BI developer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (data analyst dari awal sampai akhir: rumusan soal, penerapan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti pada aplikasi (data analyst, BI developer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (data analyst yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (data analyst, BI developer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (data analyst, BI developer)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (data analyst, BI developer) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (data analyst, BI developer) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait aplikasi (data analyst, BI developer). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sparkline menunjukkan tren singkat di samping angka utama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian teknik analisis terkait aplikasi (data analyst, BI developer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (data analyst — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait aplikasi (data analyst, BI developer)</li>
    <li>Pokok kegagalan model aplikasi (data analyst pada subbab ini</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dimensi hitung terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (data analyst, BI developer) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi (data analyst; BI developer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (data analyst, BI developer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (data analyst, BI developer) diringkas oleh pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (data analyst, BI developer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (data analyst dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada aplikasi (data analyst, BI developer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (data analyst yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (data analyst, BI developer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (data analyst, BI developer) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (data analyst, BI developer) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (data analyst, BI developer) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian teknik analisis terkait aplikasi (data analyst, BI developer). Pada akhir subbab, pembaca sanggup membedakan aplikasi (data analyst dari BI developer) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi (data analyst, BI developer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (data analyst dalam teknik analisis terkait aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (data analyst, BI developer) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (data analyst, BI developer) bertumpu pada pakem kelompok ini: pola pandang Z dan F menata tata letak dashboard. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (data analyst, BI developer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (data analyst, BI developer) diambil kasus yang memuat aplikasi (data analyst, lalu aplikasi (data analyst, BI developer) dikerjakan mengikuti pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (data analyst dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (data analyst, BI developer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (data analyst, BI developer) dengan pakem sparkline menunjukkan tren singkat di samping angka utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian teknik analisis terkait aplikasi (data analyst, BI developer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (data analyst dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (data analyst dalam teknik analisis terkait aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (data analyst, BI developer), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (data analyst, BI developer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (data analyst, BI developer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (data analyst, BI developer) yang memuat aplikasi (data analyst: diketahui dan ditanyakan ditulis lebih dulu, pakem pola pandang Z dan F menata tata letak dashboard diterapkan pada aplikasi (data analyst, BI developer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (data analyst diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (data analyst, BI developer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi (data analyst, BI developer) untuk dipakai pada bab berikutnya, "SQL untuk BI (aggregation, window function, CTE, drill-down". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem sparkline menunjukkan tren singkat di samping angka utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: SQL untuk BI (aggregation, window function, CTE, drill-down</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata; Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down; Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down; Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan SQL untuk BI (aggregation, window function, CTE, drill-down sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL untuk BI (aggregation dalam SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada kasus nyata pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; kerangka kerja terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL untuk BI (aggregation, window function, CTE, drill-down meletakkan bekal bagi seluruh rangkaian SQL untuk BI (aggregation, window function, CTE, drill-down. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL untuk BI (aggregation dalam SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: Power BI dan Tableau adalah perkakas BI utama. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian SQL untuk BI (aggregation, window function, CTE, drill-down. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL untuk BI (aggregation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL untuk BI (aggregation dalam SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sparkline menunjukkan tren singkat di samping angka utama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian SQL untuk BI (aggregation, window function, CTE, drill-down. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL untuk BI (aggregation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation dalam SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Sintesis sementara mengenai SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SQL untuk BI (aggregation dalam SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL untuk BI (aggregation, window function, CTE, drill-down, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: Power BI dan Tableau adalah perkakas BI utama. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL untuk BI (aggregation, window function, CTE, drill-down.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang SQL untuk BI (aggregation, window function, CTE, drill-down yang memuat SQL untuk BI (aggregation: diketahui dan ditanyakan ditulis lebih dulu, pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan diterapkan pada SQL untuk BI (aggregation, window function, CTE, drill-down baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL untuk BI (aggregation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal SQL untuk BI (aggregation, window function, CTE, drill-down untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi di industri (perbankan, telco)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem pola pandang Z dan F menata tata letak dashboard dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Model teoretis untuk aplikasi di industri (perbankan, telco)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco); Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di industri (perbankan, telco) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (perbankan, telco). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (perbankan dari telco) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri (perbankan, telco).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di industri (perbankan, telco), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (perbankan, telco) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi di industri (perbankan, telco). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri (perbankan, telco) dengan pakem bookmark menyesuaikan cerita data per peran pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (perbankan, telco). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (perbankan dari telco) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri (perbankan, telco).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi di industri (perbankan, telco)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (perbankan pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — sparkline menunjukkan tren singkat di samping angka utama. Unsur istilah yang menyusunnya (aplikasi di industri (perbankan; telco)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di industri (perbankan, telco) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: bookmark menyesuaikan cerita data per peran pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri (perbankan, telco) dengan pakem pola pandang Z dan F menata tata letak dashboard; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (perbankan, telco). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (perbankan dari telco) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri (perbankan, telco).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — sparkline menunjukkan tren singkat di samping angka utama. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: pola pandang Z dan F menata tata letak dashboard. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem bookmark menyesuaikan cerita data per peran pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di industri (perbankan, telco) dengan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (perbankan, telco), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (perbankan dan telco), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (perbankan, telco). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (perbankan, telco), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (perbankan, telco).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (perbankan, telco), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri (perbankan, telco) yang memuat aplikasi di industri (perbankan: diketahui dan ditanyakan ditulis lebih dulu, pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti diterapkan pada aplikasi di industri (perbankan, telco) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (perbankan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (perbankan, telco), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (perbankan, telco). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem Power BI dan Tableau adalah perkakas BI utama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (perbankan, telco) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi di industri (perbankan, telco). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (perbankan, telco). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (perbankan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (perbankan, telco), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (perbankan, telco).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (perbankan, telco), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri (perbankan, telco) yang memuat aplikasi di industri (perbankan: diketahui dan ditanyakan ditulis lebih dulu, pakem pola pandang Z dan F menata tata letak dashboard diterapkan pada aplikasi di industri (perbankan, telco) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (perbankan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (perbankan, telco), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem bookmark menyesuaikan cerita data per peran pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian model teoretis untuk aplikasi di industri (perbankan, telco). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (perbankan dari telco) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di industri (perbankan, telco).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (perbankan, telco), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (perbankan, telco).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (perbankan, telco), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di industri (perbankan, telco) yang memuat aplikasi di industri (perbankan: diketahui dan ditanyakan ditulis lebih dulu, pakem Power BI dan Tableau adalah perkakas BI utama diterapkan pada aplikasi di industri (perbankan, telco) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (perbankan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (perbankan, telco), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi di industri (perbankan, telco) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem sparkline menunjukkan tren singkat di samping angka utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian SQL untuk BI (aggregation, window function, CTE, drill-down dan kedudukannya dalam bab ini; Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah; Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata; Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SQL untuk BI (aggregation, window function, CTE, drill-down dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SQL untuk BI (aggregation dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL untuk BI (aggregation, window function, CTE, drill-down, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: Power BI dan Tableau adalah perkakas BI utama. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL untuk BI (aggregation, window function, CTE, drill-down.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down yang memuat SQL untuk BI (aggregation: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada SQL untuk BI (aggregation, window function, CTE, drill-down baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL untuk BI (aggregation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab berikutnya ("Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL untuk BI (aggregation, window function, CTE, drill-down meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Ke depan, hasilnya diteruskan ke "Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SQL untuk BI (aggregation dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down langkah demi langkah pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dimensi hitung terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL untuk BI (aggregation, window function, CTE, drill-down, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: Power BI dan Tableau adalah perkakas BI utama. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL untuk BI (aggregation, window function, CTE, drill-down.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down yang memuat SQL untuk BI (aggregation: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada SQL untuk BI (aggregation, window function, CTE, drill-down baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL untuk BI (aggregation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Pengertian SQL untuk BI (aggregation, window function, CTE, drill-down dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SQL untuk BI (aggregation, window function, CTE, drill-down dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem pola pandang Z dan F menata tata letak dashboard dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL untuk BI (aggregation, window function, CTE, drill-down ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Pada akhir subbab, pembaca sanggup membedakan SQL untuk BI (aggregation dari window function dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL untuk BI (aggregation dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL untuk BI (aggregation, window function, CTE, drill-down, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL untuk BI (aggregation, window function, CTE, drill-down.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down yang memuat SQL untuk BI (aggregation: diketahui dan ditanyakan ditulis lebih dulu, pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti diterapkan pada SQL untuk BI (aggregation, window function, CTE, drill-down baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL untuk BI (aggregation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem Power BI dan Tableau adalah perkakas BI utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL untuk BI (aggregation, window function, CTE, drill-down ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pola pandang Z dan F menata tata letak dashboard); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL untuk BI (aggregation dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL untuk BI (aggregation, window function, CTE, drill-down dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL untuk BI (aggregation, window function, CTE, drill-down bertumpu pada pakem kelompok ini: Power BI dan Tableau adalah perkakas BI utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL untuk BI (aggregation, window function, CTE, drill-down dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down diambil kasus yang memuat SQL untuk BI (aggregation, lalu SQL untuk BI (aggregation, window function, CTE, drill-down dikerjakan mengikuti pakem sparkline menunjukkan tren singkat di samping angka utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL untuk BI (aggregation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL untuk BI (aggregation, window function, CTE, drill-down harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down dengan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SQL untuk BI (aggregation dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL untuk BI (aggregation dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL untuk BI (aggregation, window function, CTE, drill-down, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL untuk BI (aggregation, window function, CTE, drill-down.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down yang memuat SQL untuk BI (aggregation: diketahui dan ditanyakan ditulis lebih dulu, pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan diterapkan pada SQL untuk BI (aggregation, window function, CTE, drill-down baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL untuk BI (aggregation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada SQL untuk BI (aggregation, window function, CTE, drill-down untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi (data analyst, BI developer)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem Power BI dan Tableau adalah perkakas BI utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL untuk BI (aggregation, window function, CTE, drill-down ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pola pandang Z dan F menata tata letak dashboard); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pertanyaan terbuka seputar aplikasi (data analyst, BI developer)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer); Penerapan aplikasi (data analyst, BI developer) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (data analyst, BI developer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (data analyst, BI developer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (data analyst tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (data analyst dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (data analyst, BI developer), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi (data analyst; BI developer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (data analyst, BI developer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (data analyst, BI developer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (data analyst, BI developer) yang memuat aplikasi (data analyst: diketahui dan ditanyakan ditulis lebih dulu, pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti diterapkan pada aplikasi (data analyst, BI developer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (data analyst diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (data analyst, BI developer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (data analyst, BI developer) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem sparkline menunjukkan tren singkat di samping angka utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (data analyst tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer)</li>
    <li>Pokok hubungan dasar aplikasi (data analyst pada subbab ini</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (data analyst, BI developer) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi (data analyst; BI developer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (data analyst, BI developer) diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (data analyst, BI developer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (data analyst dari awal sampai akhir: rumusan soal, penerapan pakem Power BI dan Tableau adalah perkakas BI utama pada aplikasi (data analyst, BI developer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (data analyst yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (data analyst, BI developer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (data analyst, BI developer) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (data analyst, BI developer) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (data analyst, BI developer) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (data analyst, BI developer) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (data analyst, BI developer) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (data analyst — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (data analyst dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (data analyst, BI developer), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi (data analyst; BI developer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (data analyst, BI developer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (data analyst, BI developer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (data analyst, BI developer) yang memuat aplikasi (data analyst: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada aplikasi (data analyst, BI developer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (data analyst diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (data analyst, BI developer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (data analyst, BI developer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pola pandang Z dan F menata tata letak dashboard); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (data analyst dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (data analyst dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; kerangka kerja terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (data analyst, BI developer) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (data analyst, BI developer) diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (data analyst, BI developer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (data analyst dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada aplikasi (data analyst, BI developer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (data analyst yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (data analyst, BI developer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Penerapan aplikasi (data analyst, BI developer) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (data analyst, BI developer) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (data analyst, BI developer) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Pada akhir subbab, pembaca sanggup membedakan aplikasi (data analyst dari BI developer) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (data analyst dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (data analyst, BI developer), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (data analyst, BI developer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (data analyst, BI developer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (data analyst, BI developer) yang memuat aplikasi (data analyst: diketahui dan ditanyakan ditulis lebih dulu, pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti diterapkan pada aplikasi (data analyst, BI developer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (data analyst diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (data analyst, BI developer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem sparkline menunjukkan tren singkat di samping angka utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Pada akhir subbab, pembaca sanggup membedakan aplikasi (data analyst dari BI developer) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (data analyst dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (data analyst, BI developer) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (data analyst, BI developer) diringkas oleh pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (data analyst, BI developer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (data analyst dari awal sampai akhir: rumusan soal, penerapan pakem Power BI dan Tableau adalah perkakas BI utama pada aplikasi (data analyst, BI developer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (data analyst yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (data analyst, BI developer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (data analyst, BI developer)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (data analyst, BI developer) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (data analyst, BI developer) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pola pandang Z dan F menata tata letak dashboard, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (data analyst tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (data analyst dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (data analyst, BI developer) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi (data analyst; BI developer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (data analyst, BI developer) bertumpu pada pakem kelompok ini: pola pandang Z dan F menata tata letak dashboard. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (data analyst, BI developer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (data analyst, BI developer) diambil kasus yang memuat aplikasi (data analyst, lalu aplikasi (data analyst, BI developer) dikerjakan mengikuti pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (data analyst dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (data analyst, BI developer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi (data analyst, BI developer) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi (data analyst, BI developer)". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (data analyst, BI developer) dengan pakem sparkline menunjukkan tren singkat di samping angka utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan aplikasi (data analyst, BI developer)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer); Mekanisme aplikasi (data analyst, BI developer) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi (data analyst, BI developer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (data analyst, BI developer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (data analyst tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (data analyst dalam contoh penerapan gagasan aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (data analyst, BI developer) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (data analyst, BI developer) diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (data analyst, BI developer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (data analyst dari awal sampai akhir: rumusan soal, penerapan pakem Power BI dan Tableau adalah perkakas BI utama pada aplikasi (data analyst, BI developer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (data analyst yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (data analyst, BI developer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (data analyst, BI developer) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi (data analyst, BI developer). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (data analyst, BI developer) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (data analyst, BI developer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (data analyst — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan aplikasi (data analyst, BI developer)</li>
    <li>Pokok hubungan dasar aplikasi (data analyst pada subbab ini</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (data analyst, BI developer), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (data analyst, BI developer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (data analyst, BI developer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (data analyst, BI developer) yang memuat aplikasi (data analyst: diketahui dan ditanyakan ditulis lebih dulu, pakem pola pandang Z dan F menata tata letak dashboard diterapkan pada aplikasi (data analyst, BI developer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (data analyst diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (data analyst, BI developer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi (data analyst, BI developer) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (data analyst, BI developer) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (data analyst, BI developer) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (data analyst, BI developer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi (data analyst, BI developer) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (data analyst, BI developer). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (data analyst dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (data analyst dalam contoh penerapan gagasan aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (data analyst, BI developer) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (data analyst; BI developer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (data analyst, BI developer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (data analyst, BI developer) diringkas oleh pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (data analyst, BI developer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (data analyst dari awal sampai akhir: rumusan soal, penerapan pakem Power BI dan Tableau adalah perkakas BI utama pada aplikasi (data analyst, BI developer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (data analyst yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (data analyst, BI developer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (data analyst, BI developer) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (data analyst, BI developer) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi (data analyst, BI developer). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pola pandang Z dan F menata tata letak dashboard, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (data analyst, BI developer). Pada akhir subbab, pembaca sanggup membedakan aplikasi (data analyst dari BI developer) dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (data analyst, BI developer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan aplikasi (data analyst, BI developer)</li>
    <li>Pokok kegagalan model aplikasi (data analyst pada subbab ini</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (data analyst, BI developer) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi (data analyst; BI developer)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi (data analyst, BI developer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (data analyst, BI developer) bertumpu pada pakem kelompok ini: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (data analyst, BI developer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (data analyst, BI developer) diambil kasus yang memuat aplikasi (data analyst, lalu aplikasi (data analyst, BI developer) dikerjakan mengikuti pakem Power BI dan Tableau adalah perkakas BI utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (data analyst dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (data analyst, BI developer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (data analyst, BI developer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (data analyst, BI developer) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (data analyst, BI developer) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (data analyst, BI developer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (data analyst, BI developer) dengan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (data analyst, BI developer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (data analyst, BI developer) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (data analyst, BI developer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (data analyst — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (data analyst dalam contoh penerapan gagasan aplikasi (data analyst, BI developer)</li>
    <li>Pokok BI developer) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (data analyst, BI developer), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi (data analyst; BI developer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (data analyst, BI developer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (data analyst, BI developer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (data analyst, BI developer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (data analyst, BI developer) yang memuat aplikasi (data analyst: diketahui dan ditanyakan ditulis lebih dulu, pakem Power BI dan Tableau adalah perkakas BI utama diterapkan pada aplikasi (data analyst, BI developer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (data analyst diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (data analyst, BI developer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi (data analyst, BI developer). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (data analyst, BI developer)" sebagai bekal masuk; tanpa bekal itu, aplikasi (data analyst, BI developer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi (data analyst, BI developer) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi di industri (perbankan, telco)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (data analyst, BI developer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Batas keabsahan uraian tentang aplikasi di industri (perbankan, telco)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco); Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, telco); Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok hubungan dasar aplikasi di industri (perbankan pada subbab ini</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (perbankan, telco), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Unsur istilah yang menyusunnya (aplikasi di industri (perbankan; telco)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bookmark menyesuaikan cerita data per peran pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (perbankan, telco).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (perbankan, telco), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) yang memuat aplikasi di industri (perbankan: diketahui dan ditanyakan ditulis lebih dulu, pakem Power BI dan Tableau adalah perkakas BI utama diterapkan pada aplikasi di industri (perbankan, telco) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (perbankan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (perbankan, telco), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (perbankan, telco) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem pola pandang Z dan F menata tata letak dashboard dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (perbankan, telco) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bookmark menyesuaikan cerita data per peran pengguna); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (perbankan dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di industri (perbankan, telco), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: pola pandang Z dan F menata tata letak dashboard. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) dengan pakem sparkline menunjukkan tren singkat di samping angka utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (perbankan, telco), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (perbankan dan telco), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (perbankan dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem pola pandang Z dan F menata tata letak dashboard sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) dengan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (perbankan, telco), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (perbankan dan telco), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (perbankan dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: sparkline menunjukkan tren singkat di samping angka utama. Unsur istilah yang menyusunnya (aplikasi di industri (perbankan; telco)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem Power BI dan Tableau adalah perkakas BI utama pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (perbankan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (perbankan dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: bookmark menyesuaikan cerita data per peran pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem pola pandang Z dan F menata tata letak dashboard sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) dengan pakem sparkline menunjukkan tren singkat di samping angka utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (perbankan dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di industri (perbankan, telco), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: Power BI dan Tableau adalah perkakas BI utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di industri (perbankan, telco) dengan pakem bookmark menyesuaikan cerita data per peran pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah; Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata; Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down; Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL untuk BI (aggregation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SQL untuk BI (aggregation dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL untuk BI (aggregation, window function, CTE, drill-down meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Ke depan, hasilnya diteruskan ke "Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL untuk BI (aggregation dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada kasus nyata pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok kegagalan model SQL untuk BI (aggregation pada subbab ini</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL untuk BI (aggregation, window function, CTE, drill-down dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL untuk BI (aggregation, window function, CTE, drill-down bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL untuk BI (aggregation, window function, CTE, drill-down dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down diambil kasus yang memuat SQL untuk BI (aggregation, lalu SQL untuk BI (aggregation, window function, CTE, drill-down dikerjakan mengikuti pakem Power BI dan Tableau adalah perkakas BI utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL untuk BI (aggregation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL untuk BI (aggregation, window function, CTE, drill-down harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down dengan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Pada akhir subbab, pembaca sanggup membedakan SQL untuk BI (aggregation dari window function dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SQL untuk BI (aggregation dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dimensi hitung terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem Power BI dan Tableau adalah perkakas BI utama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL untuk BI (aggregation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL untuk BI (aggregation dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; dimensi hitung terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL untuk BI (aggregation, window function, CTE, drill-down dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL untuk BI (aggregation, window function, CTE, drill-down bertumpu pada pakem kelompok ini: pola pandang Z dan F menata tata letak dashboard. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL untuk BI (aggregation, window function, CTE, drill-down dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down diambil kasus yang memuat SQL untuk BI (aggregation, lalu SQL untuk BI (aggregation, window function, CTE, drill-down dikerjakan mengikuti pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL untuk BI (aggregation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL untuk BI (aggregation, window function, CTE, drill-down harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down dengan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL untuk BI (aggregation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL untuk BI (aggregation dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Power BI dan Tableau adalah perkakas BI utama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation dalam bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai SQL untuk BI (aggregation, window function, CTE, drill-down untuk dipakai pada bab berikutnya, "Dashboard: KPI, filter, drill-through)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Dashboard: KPI, filter, drill-through)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian dashboard: KPI, filter, drill-through) dan kedudukannya dalam bab ini; Mekanisme dashboard: KPI, filter, drill-through) langkah demi langkah; Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through); Perbandingan dengan pendekatan lain dalam dashboard: KPI, filter, drill-through). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan dashboard: KPI, filter, drill-through) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian dashboard: KPI, filter, drill-through) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian dashboard: KPI, filter, drill-through). Pada akhir subbab, pembaca sanggup membedakan dashboard: KPI dari filter dan memilih pendekatan yang tepat untuk masing-masing di dalam dashboard: KPI, filter, drill-through).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian dashboard: KPI dalam dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dashboard: KPI, filter, drill-through) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — pola pandang Z dan F menata tata letak dashboard. Unsur istilah yang menyusunnya (dashboard: KPI; filter; drill-through)) diurai lebih dulu, sebab kekeliruan pada dashboard: KPI, filter, drill-through) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dashboard: KPI, filter, drill-through) bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dashboard: KPI, filter, drill-through) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi dashboard: KPI, filter, drill-through) diambil kasus yang memuat dashboard: KPI, lalu dashboard: KPI, filter, drill-through) dikerjakan mengikuti pakem Power BI dan Tableau adalah perkakas BI utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dashboard: KPI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dashboard: KPI, filter, drill-through) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam dashboard: KPI, filter, drill-through). Ruang subbab berikutnya ("Mekanisme dashboard: KPI, filter, drill-through) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dashboard: KPI, filter, drill-through) meletakkan bekal bagi seluruh rangkaian dashboard: KPI, filter, drill-through). Ke depan, hasilnya diteruskan ke "Mekanisme dashboard: KPI, filter, drill-through) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan dashboard: KPI, filter, drill-through) dengan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme dashboard: KPI, filter, drill-through) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian dashboard: KPI, filter, drill-through). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dashboard: KPI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme dashboard: KPI dalam dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dashboard: KPI, filter, drill-through), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — dashboard: KPI; filter; drill-through) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di dashboard: KPI, filter, drill-through), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dashboard: KPI, filter, drill-through).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dashboard: KPI, filter, drill-through), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang dashboard: KPI, filter, drill-through) yang memuat dashboard: KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan diterapkan pada dashboard: KPI, filter, drill-through) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dashboard: KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dashboard: KPI, filter, drill-through), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam dashboard: KPI, filter, drill-through). Ruang subbab sebelumnya ("Pengertian dashboard: KPI, filter, drill-through) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian dashboard: KPI, filter, drill-through) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, dashboard: KPI, filter, drill-through) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dashboard: KPI, filter, drill-through) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Power BI dan Tableau adalah perkakas BI utama); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian dashboard: KPI, filter, drill-through). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dashboard: KPI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dashboard: KPI dalam dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dashboard: KPI, filter, drill-through), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Unsur istilah yang menyusunnya (dashboard: KPI; filter; drill-through)) diurai lebih dulu, sebab kekeliruan pada dashboard: KPI, filter, drill-through) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dashboard: KPI, filter, drill-through).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dashboard: KPI, filter, drill-through), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang dashboard: KPI, filter, drill-through) yang memuat dashboard: KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem bookmark menyesuaikan cerita data per peran pengguna diterapkan pada dashboard: KPI, filter, drill-through) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dashboard: KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dashboard: KPI, filter, drill-through), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini dashboard: KPI, filter, drill-through) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme dashboard: KPI, filter, drill-through) langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme dashboard: KPI, filter, drill-through) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, dashboard: KPI, filter, drill-through) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam dashboard: KPI, filter, drill-through)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam dashboard: KPI, filter, drill-through)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian dashboard: KPI, filter, drill-through). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dashboard: KPI — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dashboard: KPI dalam dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dashboard: KPI, filter, drill-through), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Istilah penyusunnya — dashboard: KPI; filter; drill-through) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam dashboard: KPI, filter, drill-through). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dashboard: KPI, filter, drill-through).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dashboard: KPI, filter, drill-through), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang dashboard: KPI, filter, drill-through) yang memuat dashboard: KPI: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada dashboard: KPI, filter, drill-through) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dashboard: KPI diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dashboard: KPI, filter, drill-through), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini dashboard: KPI, filter, drill-through) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)") dan subbab berikutnya ("Sintesis sementara mengenai dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dashboard: KPI, filter, drill-through)" sebagai bekal masuk; tanpa bekal itu, dashboard: KPI, filter, drill-through) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai dashboard: KPI, filter, drill-through)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai dashboard: KPI, filter, drill-through)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dashboard: KPI, filter, drill-through) secara tepat dalam rangkaian dashboard: KPI, filter, drill-through). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dashboard: KPI tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dashboard: KPI dalam dashboard: KPI, filter, drill-through)</li>
    <li>Pokok filter pada subbab ini</li>
    <li>Pokok drill-through) pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dashboard: KPI, filter, drill-through) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — pola pandang Z dan F menata tata letak dashboard. Unsur istilah yang menyusunnya (dashboard: KPI; filter; drill-through)) diurai lebih dulu, sebab kekeliruan pada dashboard: KPI, filter, drill-through) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dashboard: KPI, filter, drill-through) bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dashboard: KPI, filter, drill-through) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi dashboard: KPI, filter, drill-through) diambil kasus yang memuat dashboard: KPI, lalu dashboard: KPI, filter, drill-through) dikerjakan mengikuti pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dashboard: KPI dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dashboard: KPI, filter, drill-through) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam dashboard: KPI, filter, drill-through). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam dashboard: KPI, filter, drill-through)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam dashboard: KPI, filter, drill-through)" sebagai bekal masuk; tanpa bekal itu, dashboard: KPI, filter, drill-through) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal dashboard: KPI, filter, drill-through) untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan dashboard: KPI, filter, drill-through) dengan pakem Power BI dan Tableau adalah perkakas BI utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco); Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco); Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (perbankan dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (perbankan, telco), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Unsur istilah yang menyusunnya (aplikasi di industri (perbankan; telco)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bookmark menyesuaikan cerita data per peran pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (perbankan, telco).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (perbankan, telco), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata yang memuat aplikasi di industri (perbankan: diketahui dan ditanyakan ditulis lebih dulu, pakem Power BI dan Tableau adalah perkakas BI utama diterapkan pada aplikasi di industri (perbankan, telco) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (perbankan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (perbankan, telco), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (perbankan, telco) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem sparkline menunjukkan tren singkat di samping angka utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (perbankan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata</li>
    <li>Pokok hubungan dasar aplikasi di industri (perbankan pada subbab ini</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (perbankan, telco), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (perbankan, telco).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (perbankan, telco), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata yang memuat aplikasi di industri (perbankan: diketahui dan ditanyakan ditulis lebih dulu, pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan diterapkan pada aplikasi di industri (perbankan, telco) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (perbankan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (perbankan, telco), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem sparkline menunjukkan tren singkat di samping angka utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (perbankan, telco) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata</li>
    <li>Pokok kegagalan model aplikasi di industri (perbankan pada subbab ini</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — sparkline menunjukkan tren singkat di samping angka utama. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem Power BI dan Tableau adalah perkakas BI utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata dengan pakem bookmark menyesuaikan cerita data per peran pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (perbankan dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — Power BI dan Tableau adalah perkakas BI utama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: bookmark menyesuaikan cerita data per peran pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata dengan pakem sparkline menunjukkan tren singkat di samping angka utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (perbankan dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (perbankan, telco), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (perbankan, telco).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (perbankan, telco), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata yang memuat aplikasi di industri (perbankan: diketahui dan ditanyakan ditulis lebih dulu, pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti diterapkan pada aplikasi di industri (perbankan, telco) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (perbankan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (perbankan, telco), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem Power BI dan Tableau adalah perkakas BI utama dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (perbankan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (perbankan dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem bookmark menyesuaikan cerita data per peran pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata dengan pakem sparkline menunjukkan tren singkat di samping angka utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri (perbankan, telco), kekeliruan khas pembaca adalah tertukar antara aplikasi di industri (perbankan dan telco), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi di industri (perbankan; telco)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi di industri (perbankan, telco) pada sistem nyata untuk dipakai pada bab berikutnya, "Model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem sparkline menunjukkan tren singkat di samping angka utama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down; Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down; Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down; Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok kegagalan model SQL untuk BI (aggregation pada subbab ini</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL untuk BI (aggregation, window function, CTE, drill-down meletakkan bekal bagi seluruh rangkaian model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SQL untuk BI (aggregation dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; kerangka kerja terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Pada akhir subbab, pembaca sanggup membedakan SQL untuk BI (aggregation dari window function dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL untuk BI (aggregation dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: sparkline menunjukkan tren singkat di samping angka utama. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem Power BI dan Tableau adalah perkakas BI utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL untuk BI (aggregation, window function, CTE, drill-down, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: sparkline menunjukkan tren singkat di samping angka utama. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL untuk BI (aggregation, window function, CTE, drill-down.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down yang memuat SQL untuk BI (aggregation: diketahui dan ditanyakan ditulis lebih dulu, pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti diterapkan pada SQL untuk BI (aggregation, window function, CTE, drill-down baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL untuk BI (aggregation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Sintesis sementara mengenai SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem bookmark menyesuaikan cerita data per peran pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL untuk BI (aggregation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SQL untuk BI (aggregation dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL untuk BI (aggregation, window function, CTE, drill-down dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL untuk BI (aggregation, window function, CTE, drill-down bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL untuk BI (aggregation, window function, CTE, drill-down dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down diambil kasus yang memuat SQL untuk BI (aggregation, lalu SQL untuk BI (aggregation, window function, CTE, drill-down dikerjakan mengikuti pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL untuk BI (aggregation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL untuk BI (aggregation, window function, CTE, drill-down harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk SQL untuk BI (aggregation, window function, CTE, drill-down dengan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata; Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down; Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down; Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL untuk BI (aggregation dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: bookmark menyesuaikan cerita data per peran pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL untuk BI (aggregation, window function, CTE, drill-down meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem bookmark menyesuaikan cerita data per peran pengguna, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL untuk BI (aggregation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SQL untuk BI (aggregation dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; kerangka kerja terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL untuk BI (aggregation, window function, CTE, drill-down pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL untuk BI (aggregation, window function, CTE, drill-down rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Power BI dan Tableau adalah perkakas BI utama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SQL untuk BI (aggregation dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: sparkline menunjukkan tren singkat di samping angka utama. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL untuk BI (aggregation dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; dimensi hitung terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL untuk BI (aggregation, window function, CTE, drill-down dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL untuk BI (aggregation, window function, CTE, drill-down bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL untuk BI (aggregation, window function, CTE, drill-down dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down diambil kasus yang memuat SQL untuk BI (aggregation, lalu SQL untuk BI (aggregation, window function, CTE, drill-down dikerjakan mengikuti pakem pola pandang Z dan F menata tata letak dashboard sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL untuk BI (aggregation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL untuk BI (aggregation, window function, CTE, drill-down harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down dengan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL untuk BI (aggregation, window function, CTE, drill-down, kekeliruan khas pembaca adalah tertukar antara SQL untuk BI (aggregation dan window function, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL untuk BI (aggregation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL untuk BI (aggregation, window function, CTE, drill-down, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bookmark menyesuaikan cerita data per peran pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL untuk BI (aggregation, window function, CTE, drill-down.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down yang memuat SQL untuk BI (aggregation: diketahui dan ditanyakan ditulis lebih dulu, pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan diterapkan pada SQL untuk BI (aggregation, window function, CTE, drill-down baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL untuk BI (aggregation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang SQL untuk BI (aggregation, window function, CTE, drill-down untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem pola pandang Z dan F menata tata letak dashboard dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah; Bukti, data, dan contoh pendukung SQL untuk BI (aggregation, window function, CTE, drill-down; Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down; Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Pada akhir subbab, pembaca sanggup membedakan SQL untuk BI (aggregation dari window function dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SQL untuk BI (aggregation dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down langkah demi langkah pada subbab ini</li>
    <li>Kerangka: bookmark menyesuaikan cerita data per peran pengguna; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL untuk BI (aggregation, window function, CTE, drill-down dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — sparkline menunjukkan tren singkat di samping angka utama. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL untuk BI (aggregation, window function, CTE, drill-down bertumpu pada pakem kelompok ini: bookmark menyesuaikan cerita data per peran pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL untuk BI (aggregation, window function, CTE, drill-down dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down diambil kasus yang memuat SQL untuk BI (aggregation, lalu SQL untuk BI (aggregation, window function, CTE, drill-down dikerjakan mengikuti pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL untuk BI (aggregation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL untuk BI (aggregation, window function, CTE, drill-down harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL untuk BI (aggregation, window function, CTE, drill-down meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down dengan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL untuk BI (aggregation, window function, CTE, drill-down, kekeliruan khas pembaca adalah tertukar antara SQL untuk BI (aggregation dan window function, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SQL untuk BI (aggregation pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem bookmark menyesuaikan cerita data per peran pengguna pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SQL untuk BI (aggregation, window function, CTE, drill-down langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem Power BI dan Tableau adalah perkakas BI utama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Pada akhir subbab, pembaca sanggup membedakan SQL untuk BI (aggregation dari window function dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL untuk BI (aggregation dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL untuk BI (aggregation, window function, CTE, drill-down dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — sparkline menunjukkan tren singkat di samping angka utama. Istilah penyusunnya — SQL untuk BI (aggregation; window function; drill-down — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL untuk BI (aggregation, window function, CTE, drill-down bertumpu pada pakem kelompok ini: Power BI dan Tableau adalah perkakas BI utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL untuk BI (aggregation, window function, CTE, drill-down dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down diambil kasus yang memuat SQL untuk BI (aggregation, lalu SQL untuk BI (aggregation, window function, CTE, drill-down dikerjakan mengikuti pakem bookmark menyesuaikan cerita data per peran pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL untuk BI (aggregation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL untuk BI (aggregation, window function, CTE, drill-down harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down dengan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL untuk BI (aggregation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SQL untuk BI (aggregation dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL untuk BI (aggregation, window function, CTE, drill-down, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: sparkline menunjukkan tren singkat di samping angka utama. Unsur istilah yang menyusunnya (SQL untuk BI (aggregation; window function; drill-down) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL untuk BI (aggregation, window function, CTE, drill-down.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down yang memuat SQL untuk BI (aggregation: diketahui dan ditanyakan ditulis lebih dulu, pakem pola pandang Z dan F menata tata letak dashboard diterapkan pada SQL untuk BI (aggregation, window function, CTE, drill-down baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL untuk BI (aggregation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL untuk BI (aggregation, window function, CTE, drill-down, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation, window function, CTE, drill-down</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL untuk BI (aggregation, window function, CTE, drill-down secara tepat dalam rangkaian pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Pada akhir subbab, pembaca sanggup membedakan SQL untuk BI (aggregation dari window function dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL untuk BI (aggregation dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down</li>
    <li>Pokok window function pada subbab ini</li>
    <li>Pokok drill-down pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL untuk BI (aggregation, window function, CTE, drill-down sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Pembaca dikenalkan pada kosakata pokoknya — SQL untuk BI (aggregation; window function; drill-down — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL untuk BI (aggregation, window function, CTE, drill-down diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL untuk BI (aggregation, window function, CTE, drill-down pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL untuk BI (aggregation dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada SQL untuk BI (aggregation, window function, CTE, drill-down, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL untuk BI (aggregation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL untuk BI (aggregation, window function, CTE, drill-down dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SQL untuk BI (aggregation, window function, CTE, drill-down" sebagai bekal masuk; tanpa bekal itu, SQL untuk BI (aggregation, window function, CTE, drill-down kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar SQL untuk BI (aggregation, window function, CTE, drill-down untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL untuk BI (aggregation, window function, CTE, drill-down sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco); Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco); Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (perbankan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (perbankan dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: Power BI dan Tableau adalah perkakas BI utama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem pola pandang Z dan F menata tata letak dashboard pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (perbankan, telco) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (perbankan dari telco) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok hubungan dasar aplikasi di industri (perbankan pada subbab ini</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; dimensi hitung terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (perbankan, telco), dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: Power BI dan Tableau adalah perkakas BI utama. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bookmark menyesuaikan cerita data per peran pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (perbankan, telco).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (perbankan, telco), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco) yang memuat aplikasi di industri (perbankan: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada aplikasi di industri (perbankan, telco) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (perbankan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (perbankan, telco), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (perbankan, telco) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem pola pandang Z dan F menata tata letak dashboard dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (perbankan, telco) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (bookmark menyesuaikan cerita data per peran pengguna); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (perbankan pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok kegagalan model aplikasi di industri (perbankan pada subbab ini</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; kerangka kerja terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: pola pandang Z dan F menata tata letak dashboard. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem sparkline menunjukkan tren singkat di samping angka utama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (perbankan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (perbankan dalam salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; dimensi hitung terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi di industri (perbankan; telco)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi di industri (perbankan, telco) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui mekanisme aplikasi di industri (perbankan, telco) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco); Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi di industri (perbankan, telco) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; dimensi hitung terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (perbankan, telco) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (perbankan, telco) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Power BI dan Tableau adalah perkakas BI utama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (perbankan pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; kerangka kerja terkait: Power BI dan Tableau adalah perkakas BI utama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — Power BI dan Tableau adalah perkakas BI utama. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: pola pandang Z dan F menata tata letak dashboard. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem sparkline menunjukkan tren singkat di samping angka utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri (perbankan, telco) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri (perbankan, telco) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) dengan pakem bookmark menyesuaikan cerita data per peran pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (perbankan dari telco) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: bookmark menyesuaikan cerita data per peran pengguna. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem Power BI dan Tableau adalah perkakas BI utama; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (perbankan, telco) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (perbankan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco)</li>
    <li>Pokok kegagalan model aplikasi di industri (perbankan pada subbab ini</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — bookmark menyesuaikan cerita data per peran pengguna. Unsur istilah yang menyusunnya (aplikasi di industri (perbankan; telco)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: Power BI dan Tableau adalah perkakas BI utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Ruang subbab sebelumnya ("Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri (perbankan, telco) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) dengan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (perbankan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; dimensi hitung terkait: bookmark menyesuaikan cerita data per peran pengguna</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri (perbankan, telco) dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — Power BI dan Tableau adalah perkakas BI utama. Istilah penyusunnya — aplikasi di industri (perbankan; telco) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri (perbankan, telco) bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri (perbankan, telco) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) diambil kasus yang memuat aplikasi di industri (perbankan, lalu aplikasi di industri (perbankan, telco) dikerjakan mengikuti pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri (perbankan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri (perbankan, telco) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) dengan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, telco)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (perbankan, telco) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (perbankan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco)</li>
    <li>Pokok telco) pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; kerangka kerja terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri (perbankan, telco) sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri (perbankan; telco) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri (perbankan, telco) diringkas oleh pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri (perbankan, telco) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri (perbankan dari awal sampai akhir: rumusan soal, penerapan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti pada aplikasi di industri (perbankan, telco), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri (perbankan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri (perbankan, telco) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri (perbankan, telco)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (perbankan, telco) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem pola pandang Z dan F menata tata letak dashboard; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri (perbankan, telco) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di industri (perbankan, telco) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, telco). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sparkline menunjukkan tren singkat di samping angka utama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL untuk BI: Query dan Dashboard" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Visualisasi Data dan Business Intelligence). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti; kerangka kerja terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: sparkline menunjukkan tren singkat di samping angka utama. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Power BI dan Tableau adalah perkakas BI utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Ruang subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard dengan pakem bookmark menyesuaikan cerita data per peran pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sparkline menunjukkan tren singkat di samping angka utama; dimensi hitung terkait: pola pandang Z dan F menata tata letak dashboard</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem sparkline menunjukkan tren singkat di samping angka utama pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; dimensi hitung terkait: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sparkline menunjukkan tren singkat di samping angka utama. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem bookmark menyesuaikan cerita data per peran pengguna diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: pola pandang Z dan F menata tata letak dashboard; kerangka kerja terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: bookmark menyesuaikan cerita data per peran pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem sparkline menunjukkan tren singkat di samping angka utama diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan; dimensi hitung terkait: satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Visualisasi Data dan Business Intelligence: pola pandang Z dan F menata tata letak dashboard. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Power BI dan Tableau adalah perkakas BI utama. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem satu batang berwarna menonjolkan wawasan yang dapat ditindaklanjuti pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem bookmark menyesuaikan cerita data per peran pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Power BI dan Tableau adalah perkakas BI utama, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Power BI dan Tableau adalah perkakas BI utama; kerangka kerja terkait: sparkline menunjukkan tren singkat di samping angka utama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Visualisasi Data dan Business Intelligence — pola pandang Z dan F menata tata letak dashboard. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: konteks membandingkan tahun-ke-tahun dan bulan-ke-bulan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sparkline menunjukkan tren singkat di samping angka utama sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Visualisasi Data dan Business Intelligence. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: SQL untuk BI: Query dan Dashboard dengan pakem Power BI dan Tableau adalah perkakas BI utama; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
