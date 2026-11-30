<h1>Penelusuran Graf: BFS dan DFS</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> penelusuran graf lewat BFS dan DFS beserta kegunaannya pada jalur serta keterhubungan; penelusuran pohon khusus menjadi milik Buku 25, Dijkstra menjadi milik Buku 27, implementasi program penelusuran menjadi milik cabang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan penelusuran graf</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui mengunjungi semua simpul; Perbedaan urutan; Contoh kecil; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gagasan penelusuran graf sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mengunjungi semua simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengunjungi semua simpul dalam gagasan penelusuran graf</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan penelusuran graf. Ruang subbab berikutnya ("Perbedaan urutan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Perbedaan urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbedaan urutan dalam gagasan penelusuran graf</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan penelusuran graf. Ruang subbab sebelumnya ("Mengunjungi semua simpul") dan subbab berikutnya ("Contoh kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Contoh kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kecil dalam gagasan penelusuran graf</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gagasan penelusuran graf. Ruang subbab sebelumnya ("Perbedaan urutan") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam gagasan penelusuran graf</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; kerangka kerja terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan penelusuran graf dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kecil") dan subbab berikutnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Latihan menandai kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menandai kunjungan dalam gagasan penelusuran graf</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gagasan penelusuran graf. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam gagasan penelusuran graf</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini gagasan penelusuran graf dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: BFS langkah demi langkah</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui memakai antrean; Mengunjungi tetangga; Contoh kecil; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan BFS langkah demi langkah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Memakai antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memakai antrean dalam BFS langkah demi langkah</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dimensi hitung terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam BFS langkah demi langkah. Ruang subbab berikutnya ("Mengunjungi tetangga") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mengunjungi tetangga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengunjungi tetangga dalam BFS langkah demi langkah</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam BFS langkah demi langkah. Ruang subbab sebelumnya ("Memakai antrean") dan subbab berikutnya ("Contoh kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Contoh kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kecil dalam BFS langkah demi langkah</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam BFS langkah demi langkah. Ruang subbab sebelumnya ("Mengunjungi tetangga") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam BFS langkah demi langkah</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; kerangka kerja terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam BFS langkah demi langkah. Ruang subbab sebelumnya ("Contoh kecil") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam BFS langkah demi langkah</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam BFS langkah demi langkah. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: DFS langkah demi langkah</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui memakai tumpukan; Masuk sedalam mungkin; Contoh kecil; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan DFS langkah demi langkah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Memakai tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memakai tumpukan dalam DFS langkah demi langkah</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam DFS langkah demi langkah. Ruang subbab berikutnya ("Masuk sedalam mungkin") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Masuk sedalam mungkin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok masuk sedalam mungkin dalam DFS langkah demi langkah</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DFS langkah demi langkah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memakai tumpukan") dan subbab berikutnya ("Contoh kecil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Contoh kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kecil dalam DFS langkah demi langkah</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DFS langkah demi langkah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Masuk sedalam mungkin") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam DFS langkah demi langkah</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; kerangka kerja terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam DFS langkah demi langkah. Ruang subbab sebelumnya ("Contoh kecil") dan subbab berikutnya ("Mencatat urutan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Mencatat urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat urutan dalam DFS langkah demi langkah</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DFS langkah demi langkah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pohon penelusuran</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui mencatat simpul pendahulu; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pohon penelusuran sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mencatat simpul pendahulu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat simpul pendahulu dalam pohon penelusuran</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pohon penelusuran. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam pohon penelusuran</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pohon penelusuran. Ruang subbab sebelumnya ("Mencatat simpul pendahulu") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam pohon penelusuran</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pohon penelusuran. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam pohon penelusuran</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pohon penelusuran. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Latihan menandai kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menandai kunjungan dalam pohon penelusuran</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pohon penelusuran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam pohon penelusuran</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; kerangka kerja terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pohon penelusuran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: BFS dan jarak tak berbobot</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui tingkat simpul tercatat; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan BFS dan jarak tak berbobot sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Tingkat simpul tercatat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok tingkat simpul tercatat dalam BFS dan jarak tak berbobot</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam BFS dan jarak tak berbobot. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam BFS dan jarak tak berbobot</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam BFS dan jarak tak berbobot. Ruang subbab sebelumnya ("Tingkat simpul tercatat") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam BFS dan jarak tak berbobot</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam BFS dan jarak tak berbobot. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam BFS dan jarak tak berbobot</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; kerangka kerja terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam BFS dan jarak tak berbobot. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam BFS dan jarak tak berbobot</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam BFS dan jarak tak berbobot. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: DFS dan deteksi siklus</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui kembali ke simpul dikunjungi; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan DFS dan deteksi siklus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kembali ke simpul dikunjungi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kembali ke simpul dikunjungi dalam DFS dan deteksi siklus</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam DFS dan deteksi siklus. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam DFS dan deteksi siklus</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DFS dan deteksi siklus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kembali ke simpul dikunjungi") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam DFS dan deteksi siklus</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam DFS dan deteksi siklus. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam DFS dan deteksi siklus</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; kerangka kerja terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DFS dan deteksi siklus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat urutan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Mencatat urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat urutan dalam DFS dan deteksi siklus</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam DFS dan deteksi siklus. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: BFS pada graf terputus</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui mengulang dari simpul baru; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan BFS pada graf terputus sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mengulang dari simpul baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mengulang dari simpul baru dalam BFS pada graf terputus</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; dimensi hitung terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam BFS pada graf terputus. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam BFS pada graf terputus</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; kerangka kerja terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam BFS pada graf terputus. Ruang subbab sebelumnya ("Mengulang dari simpul baru") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam BFS pada graf terputus</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; dimensi hitung terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini BFS pada graf terputus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam BFS pada graf terputus</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; kerangka kerja terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini BFS pada graf terputus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Latihan menandai kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menandai kunjungan dalam BFS pada graf terputus</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini BFS pada graf terputus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam BFS pada graf terputus</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; kerangka kerja terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini BFS pada graf terputus dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: DFS pada graf berarah</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui arah penelusuran menentukan; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan DFS pada graf berarah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Arah penelusuran menentukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok arah penelusuran menentukan dalam DFS pada graf berarah</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DFS pada graf berarah dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam DFS pada graf berarah</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam DFS pada graf berarah. Ruang subbab sebelumnya ("Arah penelusuran menentukan") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam DFS pada graf berarah</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam DFS pada graf berarah. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam DFS pada graf berarah</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; kerangka kerja terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DFS pada graf berarah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam DFS pada graf berarah</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam DFS pada graf berarah. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel langkah penelusuran</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui kolom langkah; Kolom isi antrean atau tumpukan; Contoh pengisian; Memeriksa hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tabel langkah penelusuran sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kolom langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom langkah dalam tabel langkah penelusuran</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tabel langkah penelusuran. Ruang subbab berikutnya ("Kolom isi antrean atau tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Kolom isi antrean atau tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok kolom isi antrean atau tumpukan dalam tabel langkah penelusuran</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; kerangka kerja terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tabel langkah penelusuran. Ruang subbab sebelumnya ("Kolom langkah") dan subbab berikutnya ("Contoh pengisian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pengisian dalam tabel langkah penelusuran</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel langkah penelusuran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Kolom isi antrean atau tumpukan") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam tabel langkah penelusuran</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; kerangka kerja terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel langkah penelusuran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh pengisian") dan subbab berikutnya ("Mencatat urutan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Mencatat urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat urutan dalam tabel langkah penelusuran</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini tabel langkah penelusuran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penelusuran dan komponen</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui menghitung komponen terhubung; Contoh kasus; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan penelusuran dan komponen sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Menghitung komponen terhubung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menghitung komponen terhubung dalam penelusuran dan komponen</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam penelusuran dan komponen. Ruang subbab berikutnya ("Contoh kasus") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh kasus dalam penelusuran dan komponen</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; kerangka kerja terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini penelusuran dan komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menghitung komponen terhubung") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam penelusuran dan komponen</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dimensi hitung terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini penelusuran dan komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Contoh kasus") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam penelusuran dan komponen</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam penelusuran dan komponen. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Latihan menandai kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menandai kunjungan dalam penelusuran dan komponen</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dimensi hitung terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini penelusuran dan komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam penelusuran dan komponen</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; kerangka kerja terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam penelusuran dan komponen. Ruang subbab sebelumnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Membandingkan BFS dan DFS</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui urutan kunjungan berbeda; Contoh pembanding; Memeriksa hasil; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan membandingkan BFS dan DFS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Urutan kunjungan berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok urutan kunjungan berbeda dalam membandingkan BFS dan DFS</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membandingkan BFS dan DFS. Ruang subbab berikutnya ("Contoh pembanding") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam membandingkan BFS dan DFS</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; kerangka kerja terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini membandingkan BFS dan DFS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Urutan kunjungan berbeda") dan subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam membandingkan BFS dan DFS</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam membandingkan BFS dan DFS. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam membandingkan BFS dan DFS</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; kerangka kerja terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam membandingkan BFS dan DFS. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam membandingkan BFS dan DFS</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam membandingkan BFS dan DFS. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum penelusuran</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui lupa menandai dikunjungi; Salah mengelola antrean; Berhenti terlalu awal; Cara memperbaiki. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kesalahan umum penelusuran sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Lupa menandai dikunjungi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok lupa menandai dikunjungi dalam kesalahan umum penelusuran</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kesalahan umum penelusuran. Ruang subbab berikutnya ("Salah mengelola antrean") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah mengelola antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah mengelola antrean dalam kesalahan umum penelusuran</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; kerangka kerja terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum penelusuran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Lupa menandai dikunjungi") dan subbab berikutnya ("Berhenti terlalu awal") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Berhenti terlalu awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok berhenti terlalu awal dalam kesalahan umum penelusuran</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum penelusuran. Ruang subbab sebelumnya ("Salah mengelola antrean") dan subbab berikutnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok cara memperbaiki dalam kesalahan umum penelusuran</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; kerangka kerja terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan umum penelusuran dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Berhenti terlalu awal") dan subbab berikutnya ("Mencatat urutan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Mencatat urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat urutan dalam kesalahan umum penelusuran</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kesalahan umum penelusuran. Ruang subbab sebelumnya ("Cara memperbaiki") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan BFS</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui soal kecil; Soal sedang; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan BFS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal kecil dalam latihan BFS</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan BFS dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Soal sedang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Soal sedang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal sedang dalam latihan BFS</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; kerangka kerja terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan BFS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal kecil") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan BFS</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan BFS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal sedang") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan BFS</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan BFS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Latihan menandai kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menandai kunjungan dalam latihan BFS</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan BFS. Ruang subbab sebelumnya ("Pembahasan") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam latihan BFS</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; kerangka kerja terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan BFS. Ruang subbab sebelumnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan DFS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui soal kecil; Soal sedang; Soal campuran; Pembahasan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan latihan DFS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Soal kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal kecil dalam latihan DFS</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; dimensi hitung terkait: relasi rekurens karakteristik: akar kembar memberi suku n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam latihan DFS. Ruang subbab berikutnya ("Soal sedang") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Soal sedang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal sedang dalam latihan DFS</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan DFS. Ruang subbab sebelumnya ("Soal kecil") dan subbab berikutnya ("Soal campuran") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok soal campuran dalam latihan DFS</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; dimensi hitung terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan DFS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Soal sedang") dan subbab berikutnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pembahasan dalam latihan DFS</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; kerangka kerja terkait: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan DFS. Ruang subbab sebelumnya ("Soal campuran") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam latihan DFS</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam latihan DFS. Ruang subbab sebelumnya ("Pembahasan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita penelusuran jaringan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui membaca data sambungan; Memilih cara; Menelusuri; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan soal cerita penelusuran jaringan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca data sambungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca data sambungan dalam soal cerita penelusuran jaringan</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam soal cerita penelusuran jaringan. Ruang subbab berikutnya ("Memilih cara") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Memilih cara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memilih cara dalam soal cerita penelusuran jaringan</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; kerangka kerja terkait: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita penelusuran jaringan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Membaca data sambungan") dan subbab berikutnya ("Menelusuri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Menelusuri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menelusuri dalam soal cerita penelusuran jaringan</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita penelusuran jaringan. Ruang subbab sebelumnya ("Memilih cara") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam soal cerita penelusuran jaringan</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini soal cerita penelusuran jaringan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menelusuri") dan subbab berikutnya ("Mencatat urutan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Mencatat urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat urutan dalam soal cerita penelusuran jaringan</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam soal cerita penelusuran jaringan. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir banyak langkah</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui contoh pembanding; Memeriksa hasil; Menyimpulkan; Mencatat hasil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan menaksir banyak langkah sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok contoh pembanding dalam menaksir banyak langkah</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir banyak langkah. Ruang subbab berikutnya ("Memeriksa hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa hasil dalam menaksir banyak langkah</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; kerangka kerja terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir banyak langkah. Ruang subbab sebelumnya ("Contoh pembanding") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam menaksir banyak langkah</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam menaksir banyak langkah. Ruang subbab sebelumnya ("Memeriksa hasil") dan subbab berikutnya ("Mencatat hasil") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat hasil dalam menaksir banyak langkah</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir banyak langkah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Latihan menandai kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok latihan menandai kunjungan dalam menaksir banyak langkah</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini menaksir banyak langkah dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mencatat hasil") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam menaksir banyak langkah</li>
    <li>Kerangka: formula Euler V-E+F = 2, kromatik, pohon n-1 sisi; kerangka kerja terkait: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam menaksir banyak langkah. Ruang subbab sebelumnya ("Latihan menandai kunjungan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan BFS dan DFS</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui membaca graf; Menelusuri dua cara; Membandingkan; Menyimpulkan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gabungan BFS dan DFS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca graf dalam gabungan BFS dan DFS</li>
    <li>Kerangka: Dijkstra bobot taknegatif, Kruskal lawan Prim, dan Hall untuk penjodohan; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan BFS dan DFS. Ruang subbab berikutnya ("Menelusuri dua cara") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Menelusuri dua cara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menelusuri dua cara dalam gabungan BFS dan DFS</li>
    <li>Kerangka: kaidah pencacahan penjumlahan dan perkalian bertingkat; kerangka kerja terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan BFS dan DFS. Ruang subbab sebelumnya ("Membaca graf") dan subbab berikutnya ("Membandingkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Membandingkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membandingkan dalam gabungan BFS dan DFS</li>
    <li>Kerangka: inklusi-eksklusi mengoreksi hitungan ganda himpunan; dimensi hitung terkait: kaidah pencacahan penjumlahan dan perkalian bertingkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini gabungan BFS dan DFS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menelusuri dua cara") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam gabungan BFS dan DFS</li>
    <li>Kerangka: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak; kerangka kerja terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan BFS dan DFS. Ruang subbab sebelumnya ("Membandingkan") dan subbab berikutnya ("Memeriksa antrean tumpukan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Memeriksa antrean tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok memeriksa antrean tumpukan dalam gabungan BFS dan DFS</li>
    <li>Kerangka: permutasi siklis (n-1)! dan unsur sama terbagi faktorial; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gabungan BFS dan DFS. Ruang subbab sebelumnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penyebaran informasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Penelusuran Graf: BFS dan DFS" (Bidang Matematika, cabang Matematika Diskrit, kelompok 05. Pohon, Algoritma, dan Optimasi Graf). Isi bab bergerak melalui membaca jaringan; Menelusuri; Menyimpulkan; Menyusun laporan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kajian kasus penyebaran informasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Membaca jaringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok membaca jaringan dalam kajian kasus penyebaran informasi</li>
    <li>Kerangka: stars and bars C(n+k-1,k) dan prinsip sarang merpati langit-langit; dimensi hitung terkait: inklusi-eksklusi mengoreksi hitungan ganda himpunan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus penyebaran informasi. Ruang subbab berikutnya ("Menelusuri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Menelusuri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menelusuri dalam kajian kasus penyebaran informasi</li>
    <li>Kerangka: relasi rekurens karakteristik: akar kembar memberi suku n; kerangka kerja terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus penyebaran informasi. Ruang subbab sebelumnya ("Membaca jaringan") dan subbab berikutnya ("Menyimpulkan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyimpulkan dalam kajian kasus penyebaran informasi</li>
    <li>Kerangka: Menara Hanoi T(n) = 2^n - 1 dan saringan prima hingga 100; dimensi hitung terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kajian kasus penyebaran informasi. Ruang subbab sebelumnya ("Menelusuri") dan subbab berikutnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok menyusun laporan dalam kajian kasus penyebaran informasi</li>
    <li>Kerangka: jumlah derajat graf = 2|E| dan matriks ketetanggaan-insidensi; kerangka kerja terkait: permutasi P(n,r) urutan berarti, kombinasi C(n,r) tidak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kajian kasus penyebaran informasi. Ruang subbab sebelumnya ("Menyimpulkan") dan subbab berikutnya ("Mencatat urutan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Mencatat urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mencatat urutan dalam kajian kasus penyebaran informasi</li>
    <li>Kerangka: Lintasan Euler: semua genap atau tepat dua ganjil; Königsberg Mustahil; dimensi hitung terkait: permutasi siklis (n-1)! dan unsur sama terbagi faktorial</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini kajian kasus penyebaran informasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Menyusun laporan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
