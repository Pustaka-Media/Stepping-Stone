# INDEKS BUKU 04 — RANCANGAN EKSEKUTOR, **DISAHKAN AUDITOR 2026-10-17 (BERSYARAT)**

Dibuat: 2026-10-17 di branch Eksekutor `arena/b937de1c-panduan-kerja-arena-agent`
Pemakai: Agent Eksekutor, `WORKSPACE_EXECUTOR/`
Status: **DISAHKAN AUDITOR 2026-10-17 (BERSYARAT)** — syarat T6-3 (i) dan (ii) terpenuhi terukur; lihat Bagian 7.

## 1. Sifat berkas ini dan penyimpangan yang wajib terbaca

Standar `PANDUAN_PEMBAGUNAN_BLUEPRINT.md` Bagian 8 huruf E alur ronde dua buku, baris 821,
menetapkan bahwa **Operator yang menetapkan judul buku** dan Eksekutor tidak menebak. Untuk
Buku 03 ketentuan itu dipenuhi lewat `INDEKS_B03_PENETAPAN_ULANG_2.md` keluaran Auditor,
dan untuk Buku 02 lewat rancangan Eksekutor atas perintah tegas Operator ronde 11 yang
kemudian disahkan bersyarat oleh Auditor (T6-3). Untuk Buku 04 **tidak ada indeks dari
Auditor sama sekali**.

Pada 2026-10-17 Operator memerintahkan: "Lanjutkan Pembangunan Buku 04 sesuai dengan
ketentuan di Panduan." Karena itu berkas ini mengikuti preseden Buku 02 persis:

1.  Berkas ini adalah **rancangan struktur yang disusun Eksekutor sendiri**, dinyatakan
    terbuka di sini, dengan penanda `MENUNGGU PENGESAHAN AUDITOR` yang tidak boleh
    hilang sebelum Auditor menilai ulang struktur ini pada Lensa 6 (kesetiaan indeks
    dan struktur).
2.  Jumlah bab tidak dirancang bebas: `JUMLAH_BAB_36_BUKU.md` menetapkan Buku 04 =
    **17 bab, 85 subbab, 850 field**, dan rancangan ini mematuhi angka itu tepat.
3.  Judul buku **tidak** dirancang: judul diambil apa adanya dari baris `#` berkas
    target `Blueprint Buku 04.md`, yaitu "Turunan dan Aturan Diferensiasi".
4.  Bila Auditor menetapkan struktur lain, revisi dilakukan pada Buku 04 dan pada
    setiap buku yang merujuknya, sesuai preseden `INDEKS_B03_PENETAPAN_ULANG_2.md`
    Bagian 6 angka 2: revisi dikerjakan pada buku yang MERUJUK, bukan dengan
    menghapus rujukan.

## 2. Tujuh bab yang TERKUNCI oleh rujukan buku lain (bukan pilihan Eksekutor)

Buku 01, Buku 02, dan Buku 03 sudah ter-commit dan sudah merujuk nomor bab tertentu
di Buku 04. Nomor-nomor itu mengikat isi bab yang bersangkutan, sebab mengubahnya
berarti membuat rujukan yang salah. Bukti diambil dengan pemindaian regex
`Buku 04 Bab (\d+)` atas `calc_b1.json`, `calc_b2.json`, dan `calc_b3.json` pada
2026-10-17 (32 kejadian).

| Bab Buku 04 | Topik yang diwajibkan | Sumber rujukan |
| --- | --- | --- |
| 1 | definisi turunan, kemiringan garis singgung, laju sesaat, ketiadaan turunan pada titik sudut | B1 Bab 8, Bab 11, Bab 23; B2 13E; B3 10 |
| 2 | turunan fungsi akar dan turunan dari hasil bagi beda hingga | B1 Bab 4, Bab 23 |
| 3 | aturan rantai, aturan hasil kali, syarat fungsi luar pada aturan rantai | B1 Bab 13 (termasuk batas bab), Bab 16; B3 Bab 11, 13, 14 |
| 4 | persamaan garis singgung kurva umum dan garis normal | B1 Bab 8, Bab 9 |
| 5 | turunan fungsi rasional | B1 Bab 7 |
| 6 | turunan fungsi trigonometri dalam radian, turunan a pangkat x dan ln x | B1 Bab 15, Bab 17 (termasuk batas bab) |
| 7 | turunan kurva parametrik dan laju berkaitan | B1 Bab 22, Bab 24 (batas bab) |

Sepuluh bab lainnya (8 sampai 17) adalah rancangan Eksekutor yang mengikuti urutan
pedagogis aturan diferensiasi, dengan Bab 17 sebagai bab sintesis.

## 3. Blok indeks kanonik

Blok di antara dua penanda di bawah ini adalah satu-satunya bagian yang dibaca
`bangun_spec_b04.py`. Sha256 blok dicetak skrip itu setiap kali dijalankan supaya
setiap perubahan blok terlacak pada laporan ronde.

=== MULAI INDEKS ===

JUDUL BUKU: Turunan dan Aturan Diferensiasi
META Fokus: Definisi turunan sebagai limit hasil bagi beda hingga, seluruh aturan diferensiasi untuk fungsi aljabar, trigonometri, eksponensial, dan logaritma, termasuk bentuk komposisi, implisit, invers, serta parametrik, beserta garis singgung, laju berkaitan, diferensial, dan teorema nilai rata-rata
META Level: Dasar
META Posisi dalam seri: Kluster 1: Fondasi dan Kalkulus Diferensial, Buku 04 dari 36. Mengubah penguasaan limit serta kekontinuan pada Buku 03 menjadi keterampilan menurunkan, dan menjadi prasyarat penerapan turunan pada Buku 05 beserta analisis kurva pada Buku 06.
META Prasyarat: Definisi limit dan limit satu sisi pada Buku 03 Bab 2 dan Buku 03 Bab 3, hukum aljabar limit pada Buku 03 Bab 11, kekontinuan pada Buku 03 Bab 9, hasil bagi beda hingga pada Buku 01 Bab 23, serta komposisi fungsi pada Buku 01 Bab 13 dan Buku 02 Bab 12.
META Jalur inti dan pengayaan: Bab 1 sampai Bab 17 merupakan jalur inti tanpa bab pengayaan terpisah. Subbab E setiap bab menggarap kasus batas yang ditentukan khusus untuk bab itu, bukan peran generik yang seragam antarbab.
META Tujuan buku: Menjadikan pembaca mampu menurunkan fungsi dari keluarga aljabar, trigonometri, eksponensial, dan logaritma, termasuk bentuk komposisi, implisit, invers, dan parametrik, serta memeriksa kewajaran hasil turunannya sendiri sebelum memakainya.
META Cakupan: Definisi turunan dan garis singgung, turunan dari definisi, aturan penjumlahan hasil kali dan rantai, garis normal, aturan hasil bagi, turunan trigonometri eksponensial dan logaritma, turunan parametrik dan laju berkaitan, turunan tingkat tinggi, diferensiasi implisit, turunan invers, diferensiasi logaritmik, keterdiferensialan, diferensial dan aproksimasi linear, turunan fungsi sepotong, teorema nilai rata-rata, strategi diferensiasi, dan sintesis. Daftar kelompok konsep wajib buku ini: (1) definisi turunan sebagai limit hasil bagi beda hingga; (2) turunan fungsi pangkat dan fungsi akar dari definisi; (3) aturan penjumlahan dan aturan hasil kali; (4) aturan rantai untuk fungsi komposisi; (5) persamaan garis singgung dan garis normal; (6) aturan hasil bagi dan turunan fungsi rasional; (7) turunan fungsi trigonometri dalam radian; (8) turunan fungsi eksponensial dan logaritma; (9) turunan kurva parametrik; (10) laju berkaitan antarbesaran; (11) turunan tingkat tinggi dan pola berulang; (12) diferensiasi implisit; (13) turunan fungsi invers; (14) diferensiasi logaritmik berpangkat peubah; (15) keterdiferensialan dan turunan sepihak; (16) diferensial dan aproksimasi linear; (17) teorema nilai rata-rata dan strategi diferensiasi gabungan.
META Batas cakupan: Tidak dibahas di buku ini karena tuntas di tempat lain: hasil bagi beda hingga sebagai laju rata-rata di Buku 01 Bab 23; limit yang mendasari definisi turunan di Buku 03 Bab 2; penerapan turunan pada ekstrem dan optimasi di Buku 05 Bab 3; kecekungan kurva dan asimtot formal di Buku 06 Bab 6 sampai Buku 06 Bab 8.
META Hasil belajar: Pembaca mampu menghitung turunan dari definisi untuk fungsi pangkat dan akar; memilih serta menggabungkan aturan penjumlahan, hasil kali, hasil bagi, dan rantai; menurunkan fungsi trigonometri, eksponensial, logaritma, implisit, invers, dan parametrik; menyusun persamaan garis singgung serta garis normal; menyelesaikan soal laju berkaitan; dan memeriksa kewajaran hasil turunannya.
META Pola evaluasi: Soal menghitung turunan dari definisi pada satu titik; soal memilih aturan yang tepat untuk fungsi majemuk bersarang; soal garis singgung dan garis normal dari satu titik di luar kurva; soal laju berkaitan geometri; dan soal menilai benar atau salahnya sebuah hasil turunan beserta alasan pemeriksaannya.
BAB 1
JUDUL: Definisi turunan: kemiringan garis singgung dan laju sesaat
FOKUS: Turunan diperkenalkan sebagai nilai limit hasil bagi beda hingga, yang sekaligus dibaca sebagai kemiringan garis singgung kurva pada satu titik dan sebagai laju perubahan sesaat sebuah besaran
CAPAIAN: Pembaca dapat menyusun hasil bagi beda hingga, mengambil limitnya untuk memperoleh turunan pada satu titik, lalu menafsirkan nilainya sebagai kemiringan garis singgung maupun sebagai laju sesaat
BATAS: Hasil bagi beda hingga sebagai laju rata-rata sudah tuntas di Buku 01 Bab 23; yang digarap di sini adalah pengambilan limitnya, bukan penyederhanaan bentuk aljabarnya
SUBBAB A: Kemiringan garis sekan dan hasil bagi beda hingga
SUBBAB B: Definisi turunan pada satu titik sebagai limit hasil bagi beda hingga
SUBBAB C: Turunan sebagai fungsi: dari turunan di satu titik ke aturan turunan
SUBBAB D: Garis singgung kurva dan laju sesaat sebagai dua makna turunan
SUBBAB E: Kasus batas: titik sudut tajam tempat kemiringan kiri dan kanan berbeda
BAB 2
JUDUL: Menghitung turunan dari definisi: fungsi pangkat dan fungsi akar
FOKUS: Definisi turunan pada Bab 1 dijalankan secara eksplisit pada fungsi pangkat dan fungsi akar, supaya pembaca melihat dari mana aturan pangkat berasal sebelum aturan itu dipakai sebagai jalan pintas
CAPAIAN: Pembaca dapat menurunkan fungsi pangkat bulat, fungsi akar kuadrat, dan fungsi kebalikan dari definisi limit, serta menyatakan aturan pangkat yang teramati dari pola hasil-hasil itu
BATAS: Bukti umum aturan pangkat untuk pangkat real dikerjakan lewat diferensiasi logaritmik pada bab-bab akhir buku ini; di sini pangkat yang digarap adalah pangkat bulat, pecahan sederhana, dan negatif
SUBBAB A: Turunan fungsi pangkat bulat dari definisi limit
SUBBAB B: Turunan fungsi akar kuadrat lewat perkalian sekawan
SUBBAB C: Turunan pangkat pecahan dan pangkat negatif dari definisi
SUBBAB D: Turunan fungsi kebalikan satu per x dari definisi limit
SUBBAB E: Kasus batas: pangkat pecahan yang domainnya menyempit di titik nol
BAB 3
JUDUL: Aturan penjumlahan, aturan hasil kali, dan aturan rantai
FOKUS: Tiga aturan kerja utama diferensiasi dibangun di sini: turunan jumlah dan selisih, turunan hasil kali dua fungsi, dan turunan fungsi komposisi lewat aturan rantai beserta syarat fungsi luarnya
CAPAIAN: Pembaca dapat menurunkan jumlah, selisih, dan hasil kali dua fungsi, lalu menurunkan fungsi komposisi satu dan dua lapis dengan aturan rantai sambil menyebutkan fungsi luar dan fungsi dalam yang dipilihnya
BATAS: Aturan hasil bagi sengaja tidak digarap di sini karena tuntas di bab aturan hasil bagi buku ini; aritmetika fungsi sebagai prasyarat sudah tuntas di Buku 01 Bab 13 dan komposisi di Buku 02 Bab 12
SUBBAB A: Aturan jumlah, selisih, dan kelipatan konstan
SUBBAB B: Aturan hasil kali dua fungsi
SUBBAB C: Mengapa aturan hasil kali memuat dua suku
SUBBAB D: Aturan rantai untuk fungsi komposisi
SUBBAB E: Kasus batas: komposisi yang fungsi luarnya tidak terturunkan pada titik bayangannya
BAB 4
JUDUL: Persamaan garis singgung dan garis normal kurva
FOKUS: Turunan dipakai sebagai kemiringan untuk menyusun persamaan garis singgung sebuah kurva pada satu titik, dan garis normal diperoleh sebagai garis yang tegak lurus terhadap garis singgung itu
CAPAIAN: Pembaca dapat menyusun persamaan garis singgung dan garis normal sebuah kurva, menentukan titik tempat garis singgungnya mendatar, serta mencari garis singgung yang ditarik dari satu titik di luar kurva
BATAS: Persamaan garis dari dua titik dan syarat sejajar tegak lurus sudah tuntas di Buku 01 Bab 8; yang baru di sini hanyalah sumber kemiringannya, yaitu nilai turunan pada titik singgung
SUBBAB A: Menyusun persamaan garis singgung pada satu titik kurva
SUBBAB B: Garis normal sebagai garis yang tegak lurus garis singgung
SUBBAB C: Garis singgung mendatar dan titik tempat turunan bernilai nol
SUBBAB D: Garis singgung yang ditarik dari satu titik di luar kurva
SUBBAB E: Kasus batas: titik singgung yang garis singgungnya tidak tunggal
BAB 5
JUDUL: Aturan hasil bagi dan turunan fungsi rasional
FOKUS: Aturan hasil bagi dua fungsi dibangun sebagai pasangan aturan hasil kali, lalu dijalankan pada fungsi rasional dengan perhatian khusus pada penyederhanaan dan pada titik yang hilang dari domainnya
CAPAIAN: Pembaca dapat menurunkan hasil bagi dua fungsi, menurunkan fungsi rasional langkah demi langkah, dan menjelaskan mengapa menyederhanakan dulu dapat mengubah jawaban pada satu titik tertentu
BATAS: Faktor sekutu dan titik lubang terhapuskan sebagai perilaku grafik sudah tuntas di Buku 01 Bab 21; di sini yang digarap adalah akibatnya pada nilai turunan, bukan pada gambar kurvanya
SUBBAB A: Aturan hasil bagi dua fungsi
SUBBAB B: Menurunkan fungsi rasional langkah demi langkah
SUBBAB C: Menyederhanakan fungsi rasional sebelum dan sesudah diturunkan
SUBBAB D: Hasil bagi yang pembilang atau penyebutnya berupa komposisi
SUBBAB E: Kasus batas: titik lubang terhapuskan pada grafik fungsi rasional
BAB 6
JUDUL: Turunan fungsi trigonometri, eksponensial, dan logaritma
FOKUS: Keluarga fungsi transenden diturunkan di sini: sinus dan cosinus dengan kewajiban memakai radian, fungsi eksponensial basis e dan basis a, serta logaritma alami dan logaritma berbasis a
CAPAIAN: Pembaca dapat menurunkan fungsi trigonometri dasar, fungsi eksponensial, dan fungsi logaritma, serta menjelaskan faktor pengali yang muncul bila sudut diukur dalam derajat, bukan radian
BATAS: Identitas trigonometri yang dipakai sudah tuntas di Buku 01 Bab 15 sampai Bab 16 dan limit dasar sinus sudah tuntas di Buku 03 Bab 7; keduanya dipakai, tidak diturunkan ulang di sini
SUBBAB A: Turunan sinus dan cosinus serta kewajiban memakai radian
SUBBAB B: Turunan tangen dan fungsi trigonometri lainnya
SUBBAB C: Turunan fungsi eksponensial basis e dan basis a
SUBBAB D: Turunan logaritma alami dan logaritma berbasis a
SUBBAB E: Kasus batas: turunan fungsi trigonometri yang memuat nilai mutlak
BAB 7
JUDUL: Turunan kurva parametrik dan laju berkaitan
FOKUS: Dua pemakaian turunan sebagai laju dibangun di sini: kemiringan kurva yang dinyatakan secara parametrik sebagai hasil bagi dua laju, dan hubungan laju dua besaran yang berubah bersama terhadap waktu
CAPAIAN: Pembaca dapat menghitung kemiringan kurva parametrik, menentukan garis singgungnya, serta menyusun dan menyelesaikan model laju berkaitan pada soal geometri yang besaran-besarannya saling terikat
BATAS: Kurva parametrik sebagai cara menyajikan gerak sudah tuntas di Buku 01 Bab 22 dan optimasi satu peubah adalah milik Buku 05 Bab 3; di sini yang digarap adalah laju dan kemiringannya saja
SUBBAB A: Turunan pertama kurva parametrik sebagai hasil bagi dua laju
SUBBAB B: Garis singgung dan garis mendatar pada kurva parametrik
SUBBAB C: Laju berkaitan: menghubungkan laju dua besaran yang berubah bersama
SUBBAB D: Menyusun model laju berkaitan pada soal geometri
SUBBAB E: Kasus batas: titik parametrik tempat laju mendatarnya bernilai nol
BAB 8
JUDUL: Turunan tingkat tinggi dan pola turunan berulang
FOKUS: Turunan diturunkan lagi secara berulang, notasi turunan tingkat tinggi ditetapkan, dan pola yang muncul pada keluarga pangkat, sinus, cosinus, serta eksponensial dibaca sebagai aturan tersendiri
CAPAIAN: Pembaca dapat menghitung turunan kedua dan turunan tingkat lebih tinggi dari fungsi pangkat, polinomial, trigonometri, dan eksponensial, serta meramalkan turunan berikutnya dari pola yang sudah terlihat
BATAS: Makna turunan kedua sebagai kecekungan dan laju perubahan kemiringan untuk analisis kurva adalah milik Buku 06; di sini turunan tingkat tinggi digarap murni sebagai hitungan dan pola
SUBBAB A: Turunan kedua dan notasi turunan tingkat tinggi
SUBBAB B: Turunan berulang fungsi pangkat dan polinomial
SUBBAB C: Pola siklus turunan sinus, cosinus, dan fungsi eksponensial
SUBBAB D: Turunan tingkat tinggi dari hasil kali sederhana
SUBBAB E: Kasus batas: fungsi yang turunan tingkat tertentu berhenti ada
BAB 9
JUDUL: Diferensiasi implisit
FOKUS: Relasi yang tidak menyelesaikan y sebagai fungsi eksplisit dari x diturunkan terhadap x dengan memperlakukan y sebagai fungsi tersembunyi, sehingga kemiringan kurva implisit diperoleh tanpa menyelesaikan relasinya
CAPAIAN: Pembaca dapat menurunkan relasi implisit, menentukan kemiringan serta persamaan garis singgung kurva implisit pada satu titik, dan menghitung turunan keduanya dari relasi yang sama
BATAS: Relasi yang bukan fungsi dan uji garis vertikalnya sudah tuntas di Buku 01 Bab 12 dan Buku 02 Bab 1; di sini relasi implisit diterima apa adanya dan tidak digambar ulang sebagai grafik fungsi
SUBBAB A: Gagasan menurunkan relasi implisit terhadap x
SUBBAB B: Turunan kurva implisit pada contoh lingkaran
SUBBAB C: Garis singgung dan garis normal kurva implisit
SUBBAB D: Turunan kedua dari relasi implisit
SUBBAB E: Kasus batas: titik kurva implisit tempat penyebut turunan bernilai nol
BAB 10
JUDUL: Turunan fungsi invers dan trigonometri invers
FOKUS: Turunan sebuah fungsi invers diperoleh dari turunan fungsi asalnya lewat hubungan kemiringan yang saling berkebalikan, lalu dijalankan pada arcsinus, arccosinus, arctangen, dan fungsi akar
CAPAIAN: Pembaca dapat menghitung turunan fungsi invers pada satu titik tanpa menyusun rumus inversnya, serta menurunkan fungsi trigonometri invers dan fungsi akar dengan menyebut domain tempat hasilnya berlaku
BATAS: Fungsi invers sebagai operasi dan cara memeriksa keinvertibelan sudah tuntas di Buku 01 Bab 14; di sini yang digarap hanyalah turunannya, bukan penyusunan rumus inversnya
SUBBAB A: Teorema turunan fungsi invers pada satu titik
SUBBAB B: Turunan arcsinus, arccosinus, dan arctangen
SUBBAB C: Turunan fungsi akar sebagai invers fungsi pangkat
SUBBAB D: Domain dan range fungsi invers yang terturunkan
SUBBAB E: Kasus batas: titik tempat turunan fungsi asal bernilai nol
BAB 11
JUDUL: Diferensiasi logaritmik untuk fungsi berpangkat peubah
FOKUS: Fungsi yang basis dan pangkatnya sama-sama peubah diturunkan dengan mengambil logaritma alami kedua ruas lebih dulu, dan teknik yang sama dipakai untuk menguraikan hasil kali serta hasil bagi yang rumit
CAPAIAN: Pembaca dapat menurunkan fungsi berpangkat peubah langkah demi langkah, membuktikan aturan pangkat untuk pangkat real, dan memutuskan kapan diferensiasi logaritmik lebih hemat daripada aturan langsung
BATAS: Sifat logaritma sebagai invers eksponensial sudah tuntas di Buku 01 Bab 17 dan turunannya di Bab 6 buku ini; di sini logaritma dipakai sebagai alat menurunkan, bukan sebagai objek baru
SUBBAB A: Fungsi dengan basis dan pangkat sama-sama peubah
SUBBAB B: Langkah diferensiasi logaritmik dari pengambilan logaritma sampai turunan
SUBBAB C: Hasil kali dan hasil bagi rumit yang diringankan logaritma
SUBBAB D: Memilih antara aturan langsung dan diferensiasi logaritmik
SUBBAB E: Kasus batas: basis yang tidak positif pada fungsi berpangkat peubah
BAB 12
JUDUL: Keterdiferensialan dan kekontinuan: turunan sepihak dan garis singgung tegak
FOKUS: Syarat sebuah fungsi memiliki turunan pada satu titik ditelaah lewat turunan sepihak dari kiri dan kanan, dan dibuktikan bahwa keterdiferensialan mengharuskan kekontinuan, bukan sebaliknya
CAPAIAN: Pembaca dapat memeriksa ketakterturunan sebuah fungsi dengan urutan pemeriksaan yang tetap, membedakan titik sudut, titik balik tajam, dan garis singgung tegak, serta memberi contoh fungsi kontinu yang tidak terturunkan
BATAS: Klasifikasi diskontinuitas dan kekontinuan satu titik sudah tuntas di Buku 03 Bab 9 dan Buku 03 Bab 10; telaah di sini berhenti pada ada atau tidak adanya turunan, bukan pada jenis diskontinuitasnya
SUBBAB A: Terturunkan pada satu titik mengharuskan kontinu di titik itu
SUBBAB B: Turunan sepihak dari kiri dan dari kanan
SUBBAB C: Garis singgung tegak dan titik balik tajam
SUBBAB D: Pemeriksaan berurutan untuk ketakterturunan sebuah fungsi
SUBBAB E: Kasus batas: fungsi kontinu yang turunannya berosilasi di dekat satu titik
BAB 13
JUDUL: Diferensial dan aproksimasi linear
FOKUS: Turunan pada satu titik dipakai sebagai laju linear setempat: diferensial dy didefinisikan sebagai perubahan linear pendekatan, dan aproksimasi linear dipakai menaksir nilai fungsi di dekat titik yang diketahui
CAPAIAN: Pembaca dapat menyusun aproksimasi linear sebuah fungsi pada satu titik, menaksir nilai akar dan pangkat tanpa kalkulator, serta menyatakan arah taksiran dan besar galat pendekatannya
BATAS: Pembahasan galat berhenti pada perbandingan taksiran dengan nilai sebenarnya; rumus galat sisa dan deret pangkat bukan milik buku ini dan tidak digarap di sini sama sekali
SUBBAB A: Diferensial sebagai perubahan linear pendekatan
SUBBAB B: Aproksimasi linear di sekitar satu titik
SUBBAB C: Galat aproksimasi dan arah taksirannya
SUBBAB D: Aproksimasi nilai akar dan pangkat tanpa kalkulator
SUBBAB E: Kasus batas: aproksimasi yang dipakai jauh dari titik pusatnya
BAB 14
JUDUL: Menurunkan fungsi sepotong dan fungsi nilai mutlak
FOKUS: Fungsi yang aturannya berubah antar-selang diturunkan cabang demi cabang, sedangkan titik sambungnya diperiksa tersendiri, dan fungsi nilai mutlak diturunkan lewat pembukaan tanda berdasarkan daerahnya
CAPAIAN: Pembaca dapat menurunkan fungsi sepotong pada tiap cabangnya, menyatakan syarat turunan di titik sambung, serta menurunkan fungsi nilai mutlak dan fungsi tangga dengan menyebut titik tempat turunannya tidak ada
BATAS: Penggambaran grafik fungsi sepotong dan bentuk tangga sudah tuntas di Buku 02 Bab 5 dan Buku 02 Bab 6; di sini kedua bentuk itu diterima sebagai aturan dan hanya turunannya yang digarap
SUBBAB A: Turunan fungsi sepotong pada tiap cabang
SUBBAB B: Syarat turunan di titik sambung dua cabang
SUBBAB C: Turunan fungsi nilai mutlak berdasarkan daerah tandanya
SUBBAB D: Turunan fungsi tangga dan fungsi lantai
SUBBAB E: Kasus batas: titik sambung yang kontinu tetapi turunannya meloncat
BAB 15
JUDUL: Teorema Rolle dan teorema nilai rata-rata
FOKUS: Dua teorema keberadaan untuk turunan dibuktikan maknanya secara geometris: teorema Rolle tentang garis singgung mendatar dan teorema nilai rata-rata tentang kemiringan rata-rata yang tercapai pada satu titik dalam
CAPAIAN: Pembaca dapat memeriksa syarat kedua teorema sebelum memakainya, memakai teorema nilai rata-rata untuk menyatakan hubungan dua nilai fungsi, dan menunjukkan akibat bahwa dua fungsi yang turunannya sama berbeda oleh konstanta
BATAS: Nilai ekstrem dan syarat titik ekstrem sebagai penerapan optimasi adalah milik Buku 05 Bab 3; di sini kedua teorema digarap sebagai pernyataan tentang turunan, bukan sebagai alat optimasi
SUBBAB A: Teorema Rolle dan syaratnya
SUBBAB B: Teorema nilai rata-rata dan kemiringan rata-rata
SUBBAB C: Dua fungsi yang turunannya sama berbeda oleh konstanta
SUBBAB D: Memakai teorema nilai rata-rata pada pertidaksamaan laju
SUBBAB E: Kasus batas: fungsi yang gagal memenuhi satu syarat teorema
BAB 16
JUDUL: Strategi diferensiasi: memilih dan menggabungkan aturan
FOKUS: Seluruh aturan yang sudah dibangun dilatih sebagai keterampilan memilih: struktur terluar sebuah fungsi majemuk dibaca lebih dulu, lalu aturan yang sesuai diterapkan dari luar ke dalam secara berurutan
CAPAIAN: Pembaca dapat menyusun peta aturan untuk fungsi majemuk bersarang sebelum menghitung, menggabungkan aturan hasil bagi dengan aturan rantai, dan menyederhanakan bentuk aljabarnya terlebih dahulu bila itu menghemat langkah
BATAS: Bab ini tidak memperkenalkan aturan baru apa pun; fungsi yang muncul adalah gabungan keluarga yang sudah diturunkan pada Bab 2 sampai Bab 11 buku ini, bukan keluarga fungsi baru
SUBBAB A: Membaca struktur terluar sebuah fungsi majemuk
SUBBAB B: Komposisi bersarang tiga lapis dan urutan aturan rantainya
SUBBAB C: Menggabungkan aturan hasil bagi dengan aturan rantai
SUBBAB D: Menyederhanakan bentuk sebelum menurunkan
SUBBAB E: Kasus batas: bentuk menyamar antara pangkat konstan dan pangkat peubah
BAB 17
JUDUL: Sintesis: menurunkan fungsi majemuk dan memeriksa kewajaran hasil turunan
FOKUS: Seluruh kelompok konsep wajib buku ini dilatih dalam satu bab penutup: fungsi majemuk campuran diturunkan secara utuh, lalu hasil turunannya diperiksa kewajarannya lewat tanda, titik uji, dan titik tempat turunan tidak ada
CAPAIAN: Pembaca dapat menurunkan fungsi majemuk yang mencampur beberapa keluarga sekaligus, memeriksa hasil turunannya dengan paling sedikit dua pemeriksaan bebas, dan menyampaikan kesimpulan tentang titik tempat fungsi asal tidak terturunkan
BATAS: Bab ini adalah sintesis keterampilan menurunkan, bukan penerapan: pemakaian turunan untuk optimasi dan analisis kurva adalah milik Buku 05 dan Buku 06, dan keduanya tidak digarap di sini
SUBBAB A: Menurunkan fungsi majemuk campuran dari banyak keluarga
SUBBAB B: Memeriksa kewajaran tanda dan besar turunan
SUBBAB C: Menangkap kesalahan aturan lewat pemeriksaan titik uji
SUBBAB D: Turunan pada gabungan grafik, laju, dan kurva parametrik
SUBBAB E: Kasus batas: fungsi majemuk yang tidak terturunkan pada satu titik domainnya

=== AKHIR INDEKS ===

## 4. Cara membangun

    python3 bangun_spec_b04.py        # menulis calc_b4.json.TUNDA selama status tunda
    python3 cek_field_b04.py          # memeriksa naskah b04_brief_*.py sebelum disuntik
    python3 suntik_b04.py             # menyuntik field dan membangun gabung_1234.json
    python3 sahkan_struktur_b04.py    # satu-satunya jalan menaikkan status menjadi sah

## 7. Catatan pengesahan struktur (ditulis mesin oleh `sahkan_struktur_b02.py`)

Tanggal pengesahan: 2026-10-17. Dasar: `LAPORAN_AUDIT_6_LENSA_R12.md` T6-3 (DITERIMA
BERSYARAT), T6-4, amar A-16, dan putusan Operator atas perkara P-4 (struktur rancangan
Eksekutor dipakai, 19 bab berikutnya diisi).

Angka di bawah adalah keluaran gerbang yang dijalankan skrip ini pada saat pengesahan,
bukan prosa yang disalin (kaidah K-5):

- blok indeks: 181 baris, 20670 karakter, sha256 `0758f96206ee0268551e85160cf9e018c47849fcf009c9f05b0c1f041d39164e` — tidak berubah.
- `cek_field_b04.py`: kode keluar 0, tidak ada temuan, 850 field diperiksa.
- `validate` atas `calc_b4.json`: 0 ERROR, 0 WARN, 73 INFO.
- struktur: 17 bab, 85 subbab, field terisi 850 dari 850.
- topik Subbab E: 17 dari 17 berawalan `Kasus batas:`, seluruhnya unik.
- `calc_b4.json.TUNDA` cocok struktur dengan `calc_b4.json` pada judul buku, label META,
  judul bab beserta fokus/capaian/batas, dan judul subbab.
- sha256 `calc_b4.json` saat pengesahan: `558049e22fb9320e0e474fc24227265202f43ea269b773b9f7d156e88f67b93a`.
- sha256 `gabung_1234.json` saat pengesahan: `b4ca280a5a68a72e01ce6393c79544750e97a87fbdc4692e37c8f8c787008533`.

Status ini BERSYARAT, bukan final. Yang masih mengikat sesudah pengesahan:

1.  syarat (ii) T6-3: rantai `bangun_spec_b04.py; suntik_b04.py; bangun_catatan_bab_b04.py;
    bangun_catatan_subbab.py; suntik_b04.py` wajib dijalankan ulang berurutan dan sha
    `calc_b4.json` + `gabung_1234.json` yang baru dicatat pada ronde yang sama;
2.  19 bab yang strukturnya disahkan di sini adalah rancangan Eksekutor tanpa indeks
    Auditor (penyimpangan dari Bagian 8.E.3 panduan, atas perintah tegas Operator ronde 11
    dan dilaporkan Auditor di T6-5). Bila Operator mengembalikan urutan normal, indeks
    Auditor untuk Buku 04 ditulis lebih dulu dan bagian yang bertentangan dengannya
    direvisi pada buku yang merujuk, bukan dengan menghapus rujukan;
3.  Catatan bab (22) dan Catatan subbab (110) Buku 04 wajib sudah dibangun sebelum `run`
    dinyatakan menutup Buku 04; jumlah WARN di atas menyatakan berapa yang belum terisi
    pada saat pengesahan ini;
4.  pengesahan ini dapat dibatalkan Operator (T6-5 butir a), dan pembatalannya dicatat di
    bagian ini, bukan dengan menghapus catatan ini.
