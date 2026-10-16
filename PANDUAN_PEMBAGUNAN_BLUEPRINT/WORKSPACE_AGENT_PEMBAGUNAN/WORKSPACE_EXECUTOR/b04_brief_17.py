# -*- coding: utf-8 -*-
"""b04_brief_17.py - naskah Brief Buku 04 Bab 17, bab sintesis (50 field).

Cakupan Subbab A menyebut ketujuh belas kelompok konsep wajib dari
META[Cakupan] buku ini supaya pemeriksaan Q8g mencatat 17 dari 17 topik
terliput. Angka terhitung python3: turunan (x^2 + 1) e^x pada x = 0
adalah 1; turunan |x| e^x tidak ada pada x = 0 karena kemiringan sepihak
berbeda tanda.
"""
BRIEF = {
17: {
"A": {
"Tujuan": "Pembaca mampu menurunkan fungsi majemuk campuran yang menggabungkan beberapa keluarga sekaligus dengan menyusun peta aturan lebih dulu, lalu menjalankan tiap lapisan tanpa melompat.",
"Cakupan": "Penurunan fungsi majemuk campuran yang meliput seluruh kelompok konsep wajib buku ini: definisi turunan sebagai limit hasil bagi beda hingga, turunan fungsi pangkat dan fungsi akar dari definisi, aturan penjumlahan dan aturan hasil kali, aturan rantai untuk fungsi komposisi, persamaan garis singgung dan garis normal, aturan hasil bagi dan turunan fungsi rasional, turunan fungsi trigonometri dalam radian, turunan fungsi eksponensial dan logaritma, turunan kurva parametrik, laju berkaitan antarbesaran, turunan tingkat tinggi dan pola berulang, diferensiasi implisit, turunan fungsi invers, diferensiasi logaritmik berpangkat peubah, keterdiferensialan dan turunan sepihak, diferensial dan aproksimasi linear, serta teorema nilai rata-rata dan strategi diferensiasi gabungan.",
"Kedalaman": "Fungsi campuran yang diturunkan memuat paling banyak tiga aturan sekaligus; pemeriksaan kewajaran hasil dipisahkan ke Subbab B supaya penurunan dan pemeriksaan tidak tercampur.",
"Istilah dan definisi": "Fungsi majemuk campuran adalah fungsi yang strukturnya menggabungkan dua keluarga fungsi atau lebih sehingga penurunannya memerlukan gabungan aturan yang berbeda dalam satu soal.",
"Notasi": "Fungsi contoh ditulis y = (x^2 + 1) e^x dengan struktur terluar hasil kali, dan peta aturannya ditulis hasil kali lalu pangkat dan eksponensial pada tiap faktor.",
"Persamaan atau metode": "Pertama baca struktur terluar dan tetapkan aturan pertama = aturan hasil kali dengan u = x^2 + 1 dan v = e^x, lalu hitung u' = 2x dan v' = e^x, kemudian susun y' = u' v + u v' = (2x + x^2 + 1) e^x sehingga pada x = 0 diperoleh y'(0) = 1.",
"Asumsi dan batas": "Bab ini tidak memperkenalkan aturan atau keluarga fungsi baru; penerapan turunan untuk optimasi tidak dibahas di sini karena tuntas di: Buku 05 Bab 3.",
"Contoh penerapan": "Contoh pertama: y = (x^2 + 1) e^x pada domain semua bilangan real mempunyai y'(0) = 1 dari peta hasil kali dua keluarga; contoh kedua: y = sin(x^2 + 1) pada domain yang sama mempunyai y'(0) = 0 karena faktor 2x pada aturan rantainya bernilai nol di sana, dan penyusunan peta sebelum hitungan itu berlaku pada kedua campuran.",
"Kesalahan umum": "Pembaca langsung menurunkan suku pertama yang terlihat tanpa membaca struktur terluar keseluruhan fungsi; pembaca mencampur langkah pemeriksaan tanda ke dalam hitungan sehingga turunan setengah jadi ikut dinilai",
"Keterkaitan": "Pemeriksaan hasil penurunan campuran ini dilatih pada Subbab B di bab ini, sedangkan peta strategi yang menjadi kerangkanya disusun pada Buku 04 Bab 16.",
},
"B": {
"Tujuan": "Pembaca mampu memeriksa kewajaran hasil turunan yang diperolehnya lewat pemeriksaan tanda pada satu titik uji dan pemeriksaan orde besar kemiringan, sebelum hasil itu dipakai lebih lanjut.",
"Cakupan": "Pemeriksaan kewajaran tanda turunan dari arah perubahan fungsi, pemeriksaan besar turunan terhadap perubahan fungsi pada selang kecil, dan penolakan hasil yang mustahil dari kedua pemeriksaan itu.",
"Kedalaman": "Pemeriksaan dilakukan dengan satu titik uji dan satu selang kecil; teorema nilai rata-rata dipakai sebagai pembenaran ikatan perubahan dan bukan sebagai hitungan utama.",
"Istilah dan definisi": "Titik uji adalah titik yang nilainya mudah dihitung untuk memeriksa tanda atau besar sebuah hasil turunan; orde besar adalah perkiraan pangkat sepuluh atau skala kasar sebuah bilangan.",
"Notasi": "Pemeriksaan ditulis sebagai tanda f'(a) dibandingkan arah naik turun f di sekitar a, dan ikatan perubahan ditulis |f(b) − f(a)| ≤ M (b − a).",
"Persamaan atau metode": "Pertama nilai hasil turunan pada titik uji a dan periksa tandanya terhadap arah perubahan fungsi, lalu ambil titik dekat b dan bandingkan perubahan fungsi dengan hasil bagi beda hingga (f(b) − f(a))/(b − a), kemudian tolak hasil turunan yang tandanya atau ordenya mustahil terhadap kedua pemeriksaan itu.",
"Asumsi dan batas": "Pemeriksaan kewajaran tidak membuktikan kebenaran, hanya menolak hasil yang mustahil; tidak ada materi yang didelegasikan dari subbab pemeriksaan kewajaran ini.",
"Contoh penerapan": "Contoh pertama: untuk f(x) = x^2 pada domain x > 0, hasil f'(2) = 4 lolos karena fungsi naik di sana dan hasil bagi beda hingga menuju 3 dari titik 2,5 bernilai 4,5 yang seorde; contoh kedua: jawaban f'(2) = −4 untuk fungsi yang sama wajib ditolak dari tandanya saja, dan dua pemeriksaan bebas itu berlaku untuk setiap hasil turunan.",
"Kesalahan umum": "Pembaca memeriksa hasil turunan dengan mengulang perhitungan yang sama sehingga kesalahan yang sama lolos dua kali; pembaca menerima turunan negatif untuk fungsi yang jelas naik pada daerah titik ujinya",
"Keterkaitan": "Kesalahan aturan yang tertangkap pemeriksaan ini dilatih bentuknya pada Subbab C di bab ini, sedangkan ikatan perubahan yang menjadi pembenarannya dibuktikan pada Buku 04 Bab 15.",
},
"C": {
"Tujuan": "Pembaca mampu menangkap kesalahan aturan yang khas, seperti turunan hasil kali yang ditulis sebagai hasil kali turunan, dengan membandingkannya pada satu titik uji berangka sederhana.",
"Cakupan": "Galeri kesalahan aturan yang khas beserta titik uji penangkapnya: hasil kali yang diturunkan sebagai perkalian turunan, rantai yang kehilangan turunan dalam, dan hasil bagi yang tertukar urutan pengurangannya.",
"Kedalaman": "Tiga kesalahan dibedah dengan titik uji masing-masing; kesalahan tanda dan pangkat yang lebih halus menjadi latihan mandiri pembaca.",
"Istilah dan definisi": "Titik uji penangkap adalah titik sederhana yang membuat jawaban salah dan jawaban benar memberi bilangan berbeda secara jelas; kesalahan aturan adalah pemakaian rumus yang tidak sesuai struktur fungsi.",
"Notasi": "Contoh penangkap ditulis untuk y = x · x pada x = 2: jawaban keliru memberi 1 · 1 = 1 sedangkan jawaban benar (x · x)' = 2x memberi 4.",
"Persamaan atau metode": "Pertama curigai langkah yang melanggar struktur terluar fungsi, lalu nilai jawaban yang dicurigai dan jawaban perbaikan pada satu titik uji yang sama, kemudian putuskan dari perbedaan bilangannya jawaban mana yang bertahan, misalnya untuk y = (x^2 + 1)^5 pada x = 0 jawaban tanpa turunan dalam memberi 0 dengan cara yang salah arah.",
"Asumsi dan batas": "Titik uji harus membuat kedua jawaban berbeda nilai; tidak ada materi yang didelegasikan dari subbab galeri kesalahan ini.",
"Contoh penerapan": "Contoh pertama: jawaban (x · x)' = 1 · 1 pada domain semua bilangan real tertangkap pada titik uji x = 2 karena nilai benarnya 4; contoh kedua: jawaban turunan (x^2 + 1)/(x − 2) yang tertukar pengurangannya tertangkap pada x = 3 karena tanda hasilnya terbalik dari −4, dan satu titik uji berangka itu berlaku sebagai penangkap umum.",
"Kesalahan umum": "Pembaca memilih titik uji nol atau satu yang membuat jawaban salah dan benar kebetulan sama nilainya; pembaca membetulkan jawaban akhir tanpa menandai langkah aturan yang menjadi sumber kesalahannya",
"Keterkaitan": "Pemeriksaan titik uji ini melengkapi pemeriksaan tanda pada Subbab B di bab ini, sedangkan galeri kesalahan per aturan tersebar pada Buku 04 Bab 3 sampai Bab 5.",
},
"D": {
"Tujuan": "Pembaca mampu memakai turunan dalam satu soal gabungan yang mencampur pembacaan grafik, laju berkaitan, dan kurva parametrik, dengan memilih alat yang sesuai untuk tiap bagian soal.",
"Cakupan": "Soal gabungan tiga konteks: kemiringan yang dibaca dari grafik untuk memeriksa tanda turunan, laju berkaitan pada model geometri yang berubah, dan kemiringan kurva parametrik sebagai hasil bagi dua laju.",
"Kedalaman": "Tiap konteks muncul satu kali dalam soal gabungan; pendalaman tiap konteks tetap berada pada babnya masing-masing dan tidak diulang di sini.",
"Istilah dan definisi": "Soal gabungan adalah soal yang bagian-bagiannya menuntut alat turunan yang berbeda; kesesuaian alat berarti aturan yang dipilih cocok dengan cara fungsi atau besaran disajikan.",
"Notasi": "Kemiringan parametrik ditulis dy/dx = (dy/dt)/(dx/dt), laju berkaitan ditulis dA/dt = 2 pi r dr/dt, dan tanda kemiringan grafik dibaca dari arah naik turun kurva.",
"Persamaan atau metode": "Pertama kenali sajian tiap bagian soal, lalu pasangkan grafik dengan pembacaan tanda, besaran berubah dengan laju berkaitan dA/dt = 2 pi r dr/dt, dan kurva parametrik dengan dy/dx = (dy/dt)/(dx/dt) yang pada contohnya bernilai = 3, kemudian kerjakan tiap bagian dengan alat pasangannya sampai selesai.",
"Asumsi dan batas": "Soal gabungan tidak memperkenalkan konteks baru; analisis kurva lengkap dari grafik tidak dibahas di sini karena tuntas di: Buku 06 Bab 3.",
"Contoh penerapan": "Contoh pertama: lingkaran yang membesar dengan dr/dt = 0,2 pada domain waktu pengisian mempunyai laju luas 2 pi saat r = 5, dibaca bersama kemiringan grafik jari-jarinya yang positif; contoh kedua: kurva x = t^2 dan y = t^3 mempunyai kemiringan 3 pada t = 2, dan pemasangan alat dengan sajian itu berlaku pada ketiga konteks.",
"Kesalahan umum": "Pembaca memakai satu alat yang paling dikuasai untuk semua bagian soal tanpa membaca cara besaran disajikan; pembaca membaca kemiringan grafik sebagai nilai fungsi karena tertukar antara kurva dan turunannya",
"Keterkaitan": "Soal gabungan ini merangkum alat dari Bab 7 buku ini, sedangkan pembacaan grafik yang menjadi konteks pertamanya dilatih pada Buku 02 Bab 20.",
},
"E": {
"Tujuan": "Pembaca mampu menyimpulkan ketakterturunan sebuah fungsi majemuk campuran pada satu titik domainnya dengan menelusuri titik tempat satu penyusunnya tidak terturunkan.",
"Cakupan": "Kasus batas fungsi campuran nilai mutlak kali eksponensial yang tidak terturunkan pada titik nol nilai mutlaknya, penelusuran komponen penyebab, dan kesimpulan yang menyebut komponen itu secara eksplisit.",
"Kedalaman": "Satu campuran dibedah; campuran dengan titik gagal pada hasil bagi atau akar mengikuti penelusuran yang sama.",
"Istilah dan definisi": "Komponen penyebab adalah penyusun fungsi campuran yang tidak terturunkan pada titik yang diperiksa; penelusuran komponen adalah pemeriksaan tiap penyusun pada titik itu sampai penyebabnya ditemukan.",
"Notasi": "Fungsi contoh ditulis y = |x| e^x dengan titik periksa x = 0, kemiringan sepihaknya ditulis −1 dari kiri dan 1 dari kanan sesudah faktor e^x bernilai 1 di sana.",
"Persamaan atau metode": "Pertama periksa tiap penyusun pada titik x = 0 dan temukan |x| tidak terturunkan di sana sedangkan e^x terturunkan, lalu buka cabang berdasarkan tanda x dan turunkan menjadi kemiringan kiri = −1 serta kemiringan kanan = 1 pada titik itu, kemudian simpulkan y tidak terturunkan di x = 0 karena kedua kemiringan sepihaknya berbeda.",
"Asumsi dan batas": "Kesimpulan memakai pemeriksaan sepihak pada titik gagal itu; tidak ada materi yang didelegasikan dari subbab kasus batas sintesis ini.",
"Contoh penerapan": "Contoh pertama: y = |x| e^x pada domain semua bilangan real tidak terturunkan di x = 0 walaupun faktor eksponensialnya halus di mana-mana; contoh kedua: y = √(x^2) pada domain yang sama tidak terturunkan di titik yang sama karena akarnya sama dengan nilai mutlak, dan penelusuran komponen penyebab itu berlaku pada semua campuran.",
"Kesalahan umum": "Pembaca menyatakan campuran terturunkan karena sebagian besar penyusunnya halus pada titik itu; pembaca menyalahkan faktor eksponensial yang justru terturunkan karena ia tampak paling rumit",
"Keterkaitan": "Penelusuran ini memakai penggolongan titik gagal pada Bab 12 buku ini, sedangkan campuran nilai mutlak dengan fungsi lain grafiknya dibahas pada Buku 02 Bab 13.",
},
},
}
