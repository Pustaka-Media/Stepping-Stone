# BLUEPRINT PRODUKSI EBOOK: CALCULUS

> **Status:** Draf induk untuk pengembangan seri  
> **Folder:** Matematika  
> **Format kerja:** Markdown dengan elemen HTML `<details>` dan `<summary>` untuk toggle bertingkat  
> **Tujuan:** Menjadi peta editorial dan instruksi penulisan, bukan naskah final buku.

<details>
<summary><strong>0. Prinsip Induk Seri</strong></summary>

## Tujuan seri
Membangun seri kalkulus yang bertahap, saling terhubung, akurat secara matematis, dan dapat dipakai sebagai panduan produksi naskah untuk ebook. Urutan bergerak dari fondasi fungsi dan limit menuju kalkulus satu variabel, kalkulus multivariabel, analisis lanjut, dan penerapan.

## Pembaca sasaran
- Siswa tingkat akhir sekolah menengah yang sedang mempersiapkan diri ke perguruan tinggi.
- Mahasiswa tahun pertama dan kedua bidang sains, teknologi, teknik, matematika, ekonomi, dan bidang terkait.
- Pembaca mandiri yang membutuhkan penjelasan konsep, derivasi, contoh terpandu, serta latihan bertingkat.

## Prinsip pedagogis
1. Jelaskan makna konsep sebelum memperkenalkan manipulasi simbol yang panjang.
2. Nyatakan asumsi, domain, syarat keberlakuan teorema, dan batas metode dengan jelas.
3. Tampilkan langkah antara dalam derivasi; jangan melompat dari premis ke hasil.
4. Gunakan contoh numerik sederhana sebelum kasus abstrak atau teknis.
5. Bedakan intuisi, bukti formal, prosedur komputasi, dan interpretasi aplikasi.
6. Gunakan notasi secara konsisten dan definisikan simbol saat pertama muncul.
7. Latihan disusun dari pemahaman konsep, prosedur rutin, transfer, hingga soal HOTS atau pembuktian.
8. Hindari pengulangan materi antar-buku. Jika konsep harus diulang, nyatakan fungsi pengulangannya dan tautkan ke buku prasyarat.
9. Semua grafik, diagram, dan visual harus memiliki tujuan pembelajaran yang jelas serta deskripsi/teks alternatif.
10. Jangan menulis klaim bahwa suatu metode selalu berlaku jika ada syarat yang membatasinya.

## Kerangka standar bab
Setiap bab idealnya mencakup:
- Tujuan pembelajaran yang terukur.
- Prasyarat singkat.
- Pertanyaan pemantik atau konteks masalah.
- Definisi dan intuisi konsep.
- Teorema atau prinsip beserta syaratnya.
- Derivasi atau bukti yang sesuai tingkat buku.
- Contoh terpandu dengan langkah lengkap.
- Contoh penerapan atau interpretasi.
- Kesalahan umum dan cara memeriksanya.
- Ringkasan konsep dan rumus.
- Latihan bertingkat: dasar, menengah, transfer/HOTS, dan bukti jika relevan.
- Kunci jawaban atau pembahasan pada bagian akhir buku sesuai kebijakan editorial.
- Kebutuhan visual dan catatan produksi.

Target jumlah kata per bab **ditentukan per buku dan kompleksitas materi**, bukan dipaksakan sama untuk seluruh seri. Sebagai titik awal perencanaan, bab utama dapat ditargetkan sekitar 4.200–5.500 kata, lalu disesuaikan setelah uji baca dan penghitungan isi aktual. Setiap bab harus memiliki beberapa subbab yang bermakna, bukan dipecah hanya untuk memenuhi hitungan.

## Standar naskah dan produksi
- Gunakan judul bab bernomor dan subbab dengan hierarki konsisten.
- Hindari kode serial internal di dalam naskah pembaca; kode boleh digunakan pada metadata editorial.
- Rumus harus dapat dibaca pada perangkat ebook yang dituju. Uji rendering rumus dan simbol pada hasil EPUB/PDF, bukan hanya di editor.
- Jangan mengandalkan warna sebagai satu-satunya pembeda informasi.
- Tabel hanya digunakan jika membantu perbandingan atau pemindaian data; hindari tabel untuk paragraf panjang atau tata letak kompleks.
- Setiap visual dicatat dengan tujuan, label, sumber bila ada, dan teks alternatif.
- Contoh dan soal harus orisinal atau memiliki izin yang sesuai; jangan menyalin soal dari buku berhak cipta.
- Semua klaim faktual dan data eksternal harus diperiksa. Referensi dicatat dalam berkas editorial dan dimasukkan ke naskah bila relevan.
- Sebelum rilis: pemeriksaan matematika, penyuntingan bahasa, konsistensi notasi, aksesibilitas, validasi tautan, dan uji file pada platform sasaran.

## Metadata wajib setiap buku
- Judul final dan subjudul.
- Posisi dalam seri serta hubungan dengan buku sebelum/sesudahnya.
- Pembaca sasaran dan prasyarat.
- Hasil belajar utama.
- Cakupan materi dan hal yang sengaja tidak dibahas.
- Perkiraan panjang naskah dan jumlah bab.
- Kata kunci, kategori toko, deskripsi produk, dan harga sebagai keputusan pemasaran terpisah.
- Daftar visual, status penulisan, status pemeriksaan matematika, dan status produksi.
- Catatan konsistensi seri dan rujukan silang.

</details>

<details>
<summary><strong>1. Peta Seri: 18 Buku Calculus</strong></summary>

Peta ini merupakan rancangan urutan editorial awal. Jumlah dan batas buku dapat ditinjau ulang jika uji cakupan menunjukkan tumpang tindih atau celah materi.

<details>
<summary><strong>Buku 1: Fondasi Pra-Kalkulus untuk Calculus</strong></summary>

**Fokus:** Menyiapkan bahasa fungsi, aljabar, grafik, dan trigonometri yang dibutuhkan sebelum limit.

**Prasyarat:** Aljabar sekolah menengah dasar.

**Bab dan subbab utama:**
1. Bahasa matematika dan notasi fungsi
   - Himpunan, interval, notasi, dan nilai mutlak
   - Domain, kodomain, range, dan notasi fungsi
   - Membaca serta membangun grafik fungsi
2. Manipulasi aljabar yang diperlukan
   - Faktorisasi dan identitas aljabar
   - Pecahan aljabar dan penyederhanaan
   - Pangkat, akar, dan eksponen
3. Keluarga fungsi dasar
   - Polinomial dan fungsi rasional
   - Fungsi eksponensial dan logaritma
   - Fungsi nilai mutlak dan fungsi bertahap
4. Trigonometri untuk kalkulus
   - Lingkaran satuan dan radian
   - Identitas trigonometri penting
   - Grafik dan transformasi fungsi trigonometri
5. Transformasi dan komposisi fungsi
   - Translasi, refleksi, dan peregangan grafik
   - Komposisi dan fungsi invers
   - Menentukan domain komposisi dan invers
6. Koordinat, garis, dan laju perubahan awal
   - Kemiringan garis dan persamaan garis
   - Selisih hingga dan laju perubahan rata-rata
   - Membaca perubahan dari grafik dan tabel

**Brief penulisan:** Tekankan keterampilan yang benar-benar menjadi prasyarat. Jangan mengubah buku ini menjadi ensiklopedia aljabar. Sertakan diagnosis kesalahan manipulasi simbol dan latihan pemulihan.

**Visual wajib:** Grafik keluarga fungsi, transformasi grafik, lingkaran satuan, dan diagram domain-range.

</details>

<details>
<summary><strong>Buku 2: Limit dan Kontinuitas</strong></summary>

**Fokus:** Memahami limit sebagai perilaku lokal fungsi dan dasar definisi turunan.

**Prasyarat:** Buku 1.

**Bab dan subbab utama:**
1. Gagasan limit
   - Perilaku fungsi di sekitar titik
   - Limit satu sisi
   - Membaca limit dari grafik, tabel, dan rumus
2. Teknik menghitung limit
   - Substitusi langsung
   - Faktorisasi dan rasionalisasi
   - Limit fungsi trigonometri dasar
3. Limit tak hingga dan asimtot
   - Limit saat variabel menuju tak hingga
   - Limit tak hingga dekat titik
   - Asimtot vertikal dan horizontal
4. Definisi formal limit
   - Makna epsilon-delta secara intuitif
   - Membaca dan menyusun pernyataan epsilon-delta
   - Bukti limit sederhana
5. Kontinuitas
   - Kontinuitas di titik dan interval
   - Diskontinuitas yang dapat dihilangkan dan tak dapat dihilangkan
   - Teorema Nilai Antara
6. Strategi dan diagnosis limit
   - Bentuk tak tentu
   - Memilih teknik berdasarkan struktur soal
   - Memeriksa hasil secara numerik dan grafik

**Brief penulisan:** Bedakan limit yang ada, nilai fungsi, dan kontinuitas. Jangan menyajikan manipulasi aljabar seolah-olah merupakan definisi limit.

**Visual wajib:** Grafik limit satu sisi, titik lubang, loncatan, asimtot, dan ilustrasi epsilon-delta.

</details>

<details>
<summary><strong>Buku 3: Turunan dan Diferensiasi Dasar</strong></summary>

**Fokus:** Turunan sebagai limit, kemiringan garis singgung, dan laju perubahan sesaat.

**Prasyarat:** Buku 2.

**Bab dan subbab utama:**
1. Dari laju rata-rata ke laju sesaat
   - Garis secan dan garis singgung
   - Limit hasil bagi selisih
   - Definisi turunan
2. Makna geometris dan fisik turunan
   - Kemiringan garis singgung
   - Posisi, kecepatan, dan percepatan
   - Satuan dan interpretasi laju perubahan
3. Aturan diferensiasi awal
   - Aturan konstanta, pangkat, dan kelipatan
   - Penjumlahan dan pengurangan
   - Turunan fungsi polinomial
4. Turunan fungsi trigonometri
   - Turunan sinus dan kosinus
   - Turunan fungsi trigonometri lain
   - Syarat dan pola yang perlu diingat
5. Diferensiabilitas dan kontinuitas
   - Diferensiabilitas mengimplikasikan kontinuitas
   - Sudut tajam, cusp, dan garis singgung vertikal
   - Membaca diferensiabilitas dari grafik
6. Aproksimasi linear awal
   - Diferensial dan perubahan kecil
   - Estimasi galat sederhana
   - Membandingkan nilai eksak dan aproksimasi

**Brief penulisan:** Turunkan aturan utama dari definisi setidaknya pada contoh representatif. Rumus tanpa alasan tidak cukup untuk pembaca yang sedang belajar.

**Visual wajib:** Secan mendekati garis singgung, grafik turunan yang tidak ada, dan interpretasi gerak.

</details>

<details>
<summary><strong>Buku 4: Aturan Turunan dan Diferensiasi Lanjutan</strong></summary>

**Fokus:** Mengembangkan teknik diferensiasi dan pemilihan aturan yang efisien.

**Prasyarat:** Buku 3.

**Bab dan subbab utama:**
1. Aturan hasil kali dan hasil bagi
2. Aturan rantai dan fungsi komposisi
3. Diferensiasi implisit
4. Turunan fungsi eksponensial dan logaritma
5. Turunan fungsi invers dan trigonometri invers
6. Diferensiasi logaritmik dan turunan orde tinggi

**Brief penulisan:** Untuk setiap aturan, tunjukkan kapan aturan diperlukan, langkah penerapan, dan cara memeriksa hasil. Beri contoh fungsi komposit yang umum menimbulkan kesalahan.

**Visual wajib:** Diagram pohon aturan rantai dan perbandingan beberapa representasi fungsi komposit.

</details>

<details>
<summary><strong>Buku 5: Aplikasi Turunan dan Optimisasi</strong></summary>

**Fokus:** Menggunakan turunan untuk menganalisis perilaku fungsi dan menyelesaikan masalah.

**Prasyarat:** Buku 4.

**Bab dan subbab utama:**
1. Titik kritis dan nilai ekstrem
2. Teorema Rolle dan Teorema Nilai Rata-rata
3. Interval naik-turun dan uji turunan pertama
4. Kecekungan, titik belok, dan uji turunan kedua
5. Optimisasi dengan kendala
6. Laju terkait dan analisis grafik lengkap

**Brief penulisan:** Masalah aplikasi harus memuat pemodelan, penentuan variabel, kendala, penyelesaian, dan interpretasi hasil. Jangan berhenti pada substitusi ke rumus.

**Visual wajib:** Diagram interval tanda, grafik ekstrem lokal/global, dan sketsa masalah optimisasi.

</details>

<details>
<summary><strong>Buku 6: Integral Tak Tentu dan Teorema Dasar Kalkulus</strong></summary>

**Fokus:** Antiturunan, integral tentu, dan hubungan diferensiasi-integrasi.

**Prasyarat:** Buku 4; konsep limit dari Buku 2.

**Bab dan subbab utama:**
1. Antiturunan dan keluarga fungsi
2. Notasi integral tak tentu
3. Jumlah Riemann dan luas bertanda
4. Integral tentu dan sifat-sifatnya
5. Teorema Dasar Kalkulus bagian I dan II
6. Evaluasi integral tentu dan interpretasi

**Brief penulisan:** Jelaskan perbedaan integral tak tentu dan integral tentu. Gunakan luas sebagai intuisi, tetapi tegaskan bahwa integral tentu dapat merepresentasikan akumulasi bertanda yang lebih umum.

**Visual wajib:** Jumlah Riemann, luas bertanda, dan hubungan grafik fungsi dengan antiturunannya.

</details>

<details>
<summary><strong>Buku 7: Teknik Integrasi</strong></summary>

**Fokus:** Memilih dan menerapkan teknik integrasi berdasarkan bentuk integran.

**Prasyarat:** Buku 6.

**Bab dan subbab utama:**
1. Substitusi u
2. Integrasi parsial
3. Integral trigonometri
4. Substitusi trigonometri
5. Pecahan parsial
6. Strategi integrasi dan integral yang tidak memiliki antiturunan elementer

**Brief penulisan:** Setiap teknik harus memiliki pola pengenalan, langkah kerja, contoh yang berhasil, contoh yang kurang cocok, dan perbandingan strategi. Hindari menyiratkan bahwa satu teknik selalu menghasilkan bentuk elementer.

**Visual wajib:** Peta keputusan pemilihan teknik dan sketsa substitusi trigonometri.

</details>

<details>
<summary><strong>Buku 8: Aplikasi Integral</strong></summary>

**Fokus:** Akumulasi, luas, volume, panjang kurva, dan aplikasi fisik.

**Prasyarat:** Buku 7.

**Bab dan subbab utama:**
1. Luas daerah antara kurva
2. Volume dengan metode cakram dan cincin
3. Volume dengan metode kulit tabung
4. Panjang kurva dan luas permukaan putar
5. Kerja, gaya, massa, dan pusat massa dalam model dasar
6. Nilai rata-rata fungsi dan aplikasi akumulasi

**Brief penulisan:** Semua masalah harus menjelaskan elemen diferensial, batas integrasi, dan alasan pemilihan variabel. Sertakan satuan pada aplikasi fisika.

**Visual wajib:** Irisan daerah, cakram/cincin, kulit tabung, dan elemen panjang kurva.

</details>

<details>
<summary><strong>Buku 9: Integral Tak Wajar dan Deret Tak Hingga</strong></summary>

**Fokus:** Konvergensi integral tak wajar dan pengantar deret sebagai limit jumlah parsial.

**Prasyarat:** Buku 7; limit dan deret dasar.

**Bab dan subbab utama:**
1. Integral pada interval tak terbatas
2. Integral dengan singularitas
3. Barisan dan limit barisan
4. Deret tak hingga dan jumlah parsial
5. Uji konvergensi deret
6. Deret pangkat dan interval konvergensi awal

**Brief penulisan:** Bedakan konvergensi absolut dan bersyarat bila relevan. Setiap uji konvergensi harus memuat syarat, alasan memilih uji, dan contoh tandingan atau batas penggunaannya.

**Visual wajib:** Jumlah parsial, perilaku suku, dan daerah konvergensi.

</details>

<details>
<summary><strong>Buku 10: Barisan, Deret, dan Aproksimasi Taylor</strong></summary>

**Fokus:** Representasi fungsi dengan deret dan estimasi galat.

**Prasyarat:** Buku 9.

**Bab dan subbab utama:**
1. Konvergensi dan sifat barisan
2. Deret Taylor dan Maclaurin
3. Radius dan interval konvergensi
4. Galat truncation dan sisa Taylor
5. Aproksimasi numerik fungsi
6. Aplikasi deret dalam model dan komputasi

**Brief penulisan:** Jelaskan perbedaan kesamaan fungsi dan kesamaan deret formal. Sertakan contoh penggunaan aproksimasi sekaligus batas ketelitiannya.

**Visual wajib:** Polinomial Taylor bertingkat dan perbandingan galat aproksimasi.

</details>

<details>
<summary><strong>Buku 11: Persamaan Parametrik dan Koordinat Polar</strong></summary>

**Fokus:** Kurva yang tidak praktis dinyatakan sebagai y=f(x).

**Prasyarat:** Buku 4 dan trigonometri.

**Bab dan subbab utama:**
1. Persamaan parametrik dan arah gerak
2. Turunan pada kurva parametrik
3. Panjang busur parametrik
4. Koordinat polar dan konversi koordinat
5. Kemiringan serta luas dalam koordinat polar
6. Kurva polar khusus dan interpretasi geometri

**Brief penulisan:** Bedakan kurva geometris dari cara kurva dilalui oleh parameter. Periksa singularitas dan titik ketika turunan parameter terhadap variabel bebas nol.

**Visual wajib:** Kurva parametrik dengan arah panah, konversi koordinat, dan kurva polar.

</details>

<details>
<summary><strong>Buku 12: Kalkulus Vektor</strong></summary>

**Fokus:** Fungsi bernilai vektor, gerak ruang, dan medan vektor sebagai persiapan kalkulus multivariabel.

**Prasyarat:** Buku 4 dan geometri analitik ruang.

**Bab dan subbab utama:**
1. Vektor dan geometri tiga dimensi
2. Fungsi vektor dan limitnya
3. Turunan serta integral fungsi vektor
4. Kurva ruang, kecepatan, dan percepatan
5. Vektor tangen, normal, dan kelengkungan
6. Medan vektor dan garis arus sebagai pengantar

**Brief penulisan:** Jaga perbedaan antara vektor posisi, kecepatan, percepatan, dan medan vektor. Beri interpretasi geometris untuk operasi simbolik.

**Visual wajib:** Kurva ruang, triad vektor, dan medan vektor sederhana.

</details>

<details>
<summary><strong>Buku 13: Kalkulus Multivariabel dan Turunan Parsial</strong></summary>

**Fokus:** Fungsi beberapa variabel, limit multivariabel, dan diferensiasi parsial.

**Prasyarat:** Buku 12 serta turunan satu variabel.

**Bab dan subbab utama:**
1. Fungsi dua atau lebih variabel
2. Grafik permukaan dan kurva level
3. Limit dan kontinuitas multivariabel
4. Turunan parsial dan interpretasi geometris
5. Diferensiabilitas dan pendekatan linear
6. Aturan rantai multivariabel dan turunan implisit

**Brief penulisan:** Jangan menggeneralisasi intuisi satu variabel tanpa memeriksa arah pendekatan. Gunakan contoh ketika limit sepanjang beberapa lintasan tampak sama tetapi belum membuktikan limit ada.

**Visual wajib:** Permukaan, kurva level, bidang singgung, dan perubahan sepanjang lintasan.

</details>

<details>
<summary><strong>Buku 14: Optimisasi Multivariabel dan Integral Lipat</strong></summary>

**Fokus:** Ekstrem fungsi multivariabel dan integrasi pada daerah bidang atau ruang.

**Prasyarat:** Buku 13.

**Bab dan subbab utama:**
1. Gradien dan turunan arah
2. Titik kritis dan uji turunan kedua
3. Pengali Lagrange dan kendala
4. Integral lipat dua
5. Integral lipat tiga dan perubahan urutan integrasi
6. Koordinat polar, silinder, dan bola untuk integrasi

**Brief penulisan:** Gambar daerah integrasi sebelum menulis batas. Untuk optimisasi, bedakan ekstrem lokal, global, dan kasus ketika syarat uji tidak konklusif.

**Visual wajib:** Kurva level dan kendala, daerah integrasi, serta elemen luas/volume koordinat berbeda.

</details>

<details>
<summary><strong>Buku 15: Integral Garis, Integral Permukaan, dan Teorema Integral</strong></summary>

**Fokus:** Integrasi pada kurva dan permukaan serta hubungan lokal-global pada medan vektor.

**Prasyarat:** Buku 12 dan Buku 13.

**Bab dan subbab utama:**
1. Medan vektor, divergensi, dan curl
2. Integral garis skalar dan vektor
3. Teorema Dasar Kalkulus untuk integral garis
4. Integral permukaan dan fluks
5. Teorema Green dan Stokes
6. Teorema Divergensi dan pemilihan teorema

**Brief penulisan:** Nyatakan orientasi kurva/permukaan dan syarat kehalusan. Untuk setiap teorema, jelaskan apa yang dihitung, asumsi, arah normal, dan kapan penggunaannya lebih efisien.

**Visual wajib:** Orientasi lintasan, normal permukaan, sirkulasi, dan fluks.

</details>

<details>
<summary><strong>Buku 16: Persamaan Diferensial untuk Pembaca Calculus</strong></summary>

**Fokus:** Pengantar persamaan diferensial biasa, solusi, dan pemodelan.

**Prasyarat:** Buku 4, Buku 6, dan pemahaman fungsi eksponensial.

**Bab dan subbab utama:**
1. Model diferensial, orde, dan kondisi awal
2. Persamaan separabel
3. Persamaan linear orde satu
4. Persamaan linear orde dua dasar
5. Sistem sederhana dan medan arah
6. Stabilitas kualitatif serta aplikasi pertumbuhan, peluruhan, dan osilasi

**Brief penulisan:** Tegaskan bahwa solusi matematis harus dibandingkan dengan kondisi awal dan asumsi model. Bedakan solusi eksak, solusi numerik, dan analisis kualitatif.

**Visual wajib:** Medan arah, kurva solusi, dan diagram model pertumbuhan/peluruhan.

</details>

<details>
<summary><strong>Buku 17: Metode Numerik untuk Calculus</strong></summary>

**Fokus:** Aproksimasi numerik untuk masalah kalkulus yang sulit atau tidak praktis diselesaikan secara simbolik.

**Prasyarat:** Buku 5, Buku 7, dan Buku 10.

**Bab dan subbab utama:**
1. Galat, presisi, dan stabilitas numerik
2. Pencarian akar dengan metode bagi dua dan Newton
3. Diferensiasi numerik
4. Kuadratur numerik dan aturan komposit
5. Penyelesaian numerik persamaan diferensial
6. Validasi hasil komputasi dan pelaporan galat

**Brief penulisan:** Setiap algoritme harus menjelaskan masukan, langkah, kriteria berhenti, biaya komputasi secara kualitatif, dan kemungkinan gagal. Jangan menyamakan keluaran desimal dengan bukti nilai eksak.

**Visual wajib:** Konvergensi iterasi, perbandingan galat, dan aproksimasi luas.

</details>

<details>
<summary><strong>Buku 18: Analisis Real dan Sintesis Kalkulus</strong></summary>

**Fokus:** Memperkuat fondasi logis kalkulus dan menyatukan ide limit, kontinuitas, diferensiasi, integrasi, dan konvergensi.

**Prasyarat:** Buku 2, 3, 6, dan 9; kenyamanan dengan pembuktian dasar.

**Bab dan subbab utama:**
1. Logika, kuantor, dan teknik pembuktian
2. Bilangan real, supremum, dan kelengkapan
3. Definisi formal limit dan kontinuitas
4. Teorema kontinuitas dan diferensiasi
5. Riemann integral dan sifat integrabilitas
6. Konvergensi barisan/deret fungsi sebagai pengantar

**Brief penulisan:** Buku ini lebih berorientasi bukti daripada buku kalkulus komputasional. Bedakan intuisi dari pembuktian, tuliskan kuantor secara benar, dan gunakan contoh tandingan untuk menguji hipotesis teorema.

**Visual wajib:** Visual bersifat pendukung; prioritas utama adalah definisi, diagram logika, contoh tandingan, dan struktur bukti.

</details>

</details>

<details>
<summary><strong>2. Format Toggle untuk Setiap Buku, Bab, dan Subbab</strong></summary>

Gunakan struktur bertingkat berikut. Toggle Buku memuat toggle Bab, dan toggle Bab memuat toggle subbab. Isi subbab adalah brief yang dapat langsung dipakai penulis untuk mengembangkan naskah.

```html
<details>
<summary><strong>Buku N: Judul Buku</strong></summary>

Ringkasan buku, metadata, prasyarat, dan hasil belajar.

<details>
<summary><strong>Bab N: Judul Bab</strong></summary>

Tujuan bab dan prasyarat spesifik.

<details>
<summary><strong>N.1: Judul Subbab</strong></summary>

**Konsep inti:**  
Apa gagasan utama yang harus dipahami pembaca.

**Penjelasan/derivasi/bukti:**  
Urutan penjelasan dan langkah yang tidak boleh dilompati.

**Contoh wajib:**  
Contoh terpandu yang harus disiapkan beserta tujuan tiap contoh.

**Latihan:**  
Jenis soal, tingkat kesulitan, dan keterampilan yang diuji.

**Kesalahan umum:**  
Miskonsepsi atau langkah keliru yang perlu diantisipasi.

**Batas cakupan:**  
Apa yang termasuk dan tidak termasuk dalam subbab ini.

**Kebutuhan visual:**  
Grafik, diagram, ilustrasi, atau visualisasi data yang dibutuhkan.

</details>
</details>
</details>
```

Jangan membuat semua subbab identik secara mekanis. Subbab pembuktian memerlukan asumsi dan struktur bukti; subbab aplikasi memerlukan pemodelan dan interpretasi; subbab teknik memerlukan prosedur pemilihan metode dan pemeriksaan hasil.

</details>

<details>
<summary><strong>3. Matriks Prasyarat dan Pencegahan Tumpang Tindih</strong></summary>

| Materi | Prasyarat utama | Buku lanjutan yang menggunakannya |
|---|---|---|
| Fungsi dan trigonometri | Aljabar dasar | Semua buku kalkulus |
| Limit dan kontinuitas | Fungsi, grafik, aljabar | Turunan, integral, analisis real |
| Diferensiasi | Limit | Optimisasi, integral, multivariabel, ODE |
| Teknik integrasi | Antiturunan, Teorema Dasar Kalkulus | Aplikasi integral, integral tak wajar |
| Deret | Limit dan integral dasar | Taylor, metode numerik, analisis real |
| Kurva parametrik/polar | Trigonometri dan diferensiasi | Kalkulus multivariabel |
| Fungsi vektor | Vektor dan diferensiasi | Kalkulus multivariabel dan kalkulus vektor |
| Turunan parsial | Turunan satu variabel, geometri ruang | Optimisasi multivariabel, integral lipat |
| Teorema integral | Integral garis/permukaan dan medan vektor | Fisika matematis dan aplikasi lanjut |
| Persamaan diferensial | Diferensiasi, integrasi | Pemodelan dan metode numerik |
| Metode numerik | Kalkulus dasar | Komputasi ilmiah dan aplikasi |
| Analisis real | Pembuktian dasar dan kalkulus | Studi matematika lanjut |

**Aturan pencegahan duplikasi:** Materi yang sudah diajarkan secara lengkap di buku terdahulu cukup diringkas ketika dipakai lagi. Setiap pengulangan harus memiliki fungsi jelas, misalnya penguatan prasyarat, penerapan pada konteks baru, atau pembuktian yang lebih ketat.

</details>

<details>
<summary><strong>4. Rubrik Pemeriksaan Kualitas Blueprint</strong></summary>

Sebelum suatu buku dinyatakan siap ditulis, pastikan:

- [ ] Cakupan buku jelas dan tidak terlalu luas.
- [ ] Prasyarat realistis serta menunjuk ke materi sebelumnya.
- [ ] Urutan bab membangun konsep secara bertahap.
- [ ] Setiap bab memiliki hasil belajar yang dapat diperiksa.
- [ ] Setiap subbab memiliki brief yang cukup spesifik untuk penulis.
- [ ] Teorema menyebutkan syarat dan ruang lingkup.
- [ ] Contoh wajib mencakup kasus dasar dan kasus yang menguji pemahaman.
- [ ] Latihan mencakup konsep, prosedur, transfer, dan pembuktian bila sesuai.
- [ ] Kesalahan umum dan batas metode dicatat.
- [ ] Kebutuhan visual dicatat dengan tujuan pembelajaran.
- [ ] Notasi konsisten dengan buku lain dalam seri.
- [ ] Ada rencana jawaban, pembahasan, dan pemeriksaan matematika.
- [ ] Perkiraan panjang masuk akal dan akan divalidasi saat penulisan.
- [ ] Metadata penerbitan dipisahkan dari isi pembelajaran.

</details>

<details>
<summary><strong>5. Tahap Kerja Editorial Berikutnya</strong></summary>

1. Tinjau peta 18 buku dan koreksi urutan atau batas cakupan jika diperlukan.
2. Kembangkan Buku 1 menjadi blueprint bab dan subbab dengan brief rinci.
3. Uji format toggle dan kedalaman brief pada satu buku sebelum menerapkannya ke semua buku.
4. Lakukan pemeriksaan prasyarat, pengulangan, dan celah materi lintas-buku.
5. Baru setelah struktur disetujui, kembangkan brief rinci buku-buku berikutnya.
6. Setelah blueprint stabil, produksi naskah, soal, jawaban, visual, metadata toko, dan file ebook sebagai alur kerja terpisah.

**Catatan status:** Dokumen ini adalah kerangka induk awal. Ia belum menggantikan pemeriksaan ahli materi, uji pembaca, verifikasi referensi, atau keputusan akhir tentang panjang dan positioning komersial setiap buku.

</details>
