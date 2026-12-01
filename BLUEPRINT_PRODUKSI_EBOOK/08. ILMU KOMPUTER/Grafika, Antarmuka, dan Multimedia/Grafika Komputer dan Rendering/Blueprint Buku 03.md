<h1>Lighting: Phong, PBR, dan Global Illumination</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Lighting (Phong, Blinn-Phong; PBR: albedo, roughness, metallic; global illumination sekilas; shadow: shadow map); aplikasi (game, film, arsitektur). TIDAK membahas pipeline (dibahas di Buku 02)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Contoh penerapan gagasan shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar shadow: shadow map); Bukti, data, dan contoh pendukung shadow: shadow map); Pertanyaan terbuka terkait shadow: shadow map); Sejarah singkat pemahaman tentang shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Pokok hubungan dasar shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan shadow: shadow map). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") dan subbab berikutnya ("Pertanyaan terbuka terkait shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait shadow: shadow map) dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang shadow: shadow map) dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan shadow: shadow map). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait shadow: shadow map)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan shadow: shadow map) dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan shadow: shadow map). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik global illumination sekilas</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui bukti, data, dan contoh pendukung global illumination sekilas; Penerapan global illumination sekilas pada kasus nyata; Salah tafsir yang lazim mengenai global illumination sekilas; Pertanyaan terbuka terkait global illumination sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik global illumination sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik global illumination sekilas</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung global illumination sekilas pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan global illumination sekilas pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan global illumination sekilas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan global illumination sekilas pada kasus nyata dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik global illumination sekilas. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung global illumination sekilas") dan subbab berikutnya ("Salah tafsir yang lazim mengenai global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai global illumination sekilas dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan global illumination sekilas pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait global illumination sekilas dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik global illumination sekilas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai global illumination sekilas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang global illumination sekilas dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik global illumination sekilas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait global illumination sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan global illumination sekilas dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik global illumination sekilas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model teoretis untuk global illumination sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian global illumination sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar global illumination sekilas; Mekanisme global illumination sekilas langkah demi langkah; Batas keabsahan dan kegagalan model global illumination sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk global illumination sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian global illumination sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian global illumination sekilas dalam model teoretis untuk global illumination sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk global illumination sekilas. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk global illumination sekilas</li>
    <li>Pokok hubungan dasar global illumination sekilas pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian global illumination sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme global illumination sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme global illumination sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme global illumination sekilas langkah demi langkah dalam model teoretis untuk global illumination sekilas</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk global illumination sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar global illumination sekilas") dan subbab berikutnya ("Batas keabsahan dan kegagalan model global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk global illumination sekilas</li>
    <li>Pokok kegagalan model global illumination sekilas pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme global illumination sekilas langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait global illumination sekilas dalam model teoretis untuk global illumination sekilas</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model global illumination sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam global illumination sekilas dalam model teoretis untuk global illumination sekilas</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme PBR: albedo, roughness, metallic langkah demi langkah; Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic; Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic; Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang PBR: albedo, roughness, metallic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme PBR: albedo, roughness, metallic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PBR: albedo dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PBR: albedo pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme PBR: albedo, roughness, metallic langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok kegagalan model PBR: albedo pada subbab ini</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PBR: albedo dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") dan subbab berikutnya ("Sintesis sementara mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PBR: albedo dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur); Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur); Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur); Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur); Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok kegagalan model aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian shadow: shadow map) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar shadow: shadow map); Mekanisme shadow: shadow map) langkah demi langkah; Bukti, data, dan contoh pendukung shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian shadow: shadow map) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian shadow: shadow map) dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Pokok hubungan dasar shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab sebelumnya ("Pengertian shadow: shadow map) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme shadow: shadow map) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme shadow: shadow map) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme shadow: shadow map) langkah demi langkah dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme shadow: shadow map) langkah demi langkah") dan subbab berikutnya ("Penerapan shadow: shadow map) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Penerapan shadow: shadow map) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan shadow: shadow map) pada kasus nyata dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang shadow: shadow map) dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan shadow: shadow map) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Parameter penentu dan sensitivitasnya pada shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian shadow: shadow map) dan kedudukannya dalam bab ini; Mekanisme shadow: shadow map) langkah demi langkah; Batas keabsahan dan kegagalan model shadow: shadow map); Teknik pengukuran yang terkait dengan shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian shadow: shadow map) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian shadow: shadow map) dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada shadow: shadow map). Ruang subbab berikutnya ("Mekanisme shadow: shadow map) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme shadow: shadow map) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme shadow: shadow map) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian shadow: shadow map) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Pokok kegagalan model shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme shadow: shadow map) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan shadow: shadow map) dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model shadow: shadow map)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada shadow: shadow map). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh penerapan gagasan global illumination sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian global illumination sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar global illumination sekilas; Mekanisme global illumination sekilas langkah demi langkah; Penerapan global illumination sekilas pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan global illumination sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian global illumination sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian global illumination sekilas dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan global illumination sekilas. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Pokok hubungan dasar global illumination sekilas pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian global illumination sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme global illumination sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme global illumination sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme global illumination sekilas langkah demi langkah dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan global illumination sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar global illumination sekilas") dan subbab berikutnya ("Penerapan global illumination sekilas pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan global illumination sekilas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan global illumination sekilas pada kasus nyata dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme global illumination sekilas langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai global illumination sekilas dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan global illumination sekilas pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang global illumination sekilas dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan global illumination sekilas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai global illumination sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam global illumination sekilas dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan global illumination sekilas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme PBR: albedo, roughness, metallic langkah demi langkah; Penerapan PBR: albedo, roughness, metallic pada kasus nyata; Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic; Pertanyaan terbuka terkait PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: PBR: albedo, roughness, metallic pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme PBR: albedo, roughness, metallic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic langkah demi langkah pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ruang subbab berikutnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan PBR: albedo, roughness, metallic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme PBR: albedo, roughness, metallic langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok kegagalan model PBR: albedo pada subbab ini</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PBR: albedo, roughness, metallic pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PBR: albedo, roughness, metallic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PBR: albedo, roughness, metallic pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PBR: albedo, roughness, metallic pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sejarah perkembangan pemahaman tentang shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar shadow: shadow map); Mekanisme shadow: shadow map) langkah demi langkah; Bukti, data, dan contoh pendukung shadow: shadow map); Salah tafsir yang lazim mengenai shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Pokok hubungan dasar shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme shadow: shadow map) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme shadow: shadow map) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme shadow: shadow map) langkah demi langkah dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme shadow: shadow map) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai shadow: shadow map) dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai shadow: shadow map)") dan subbab berikutnya ("Sintesis sementara mengenai shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai shadow: shadow map) dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian lighting (Phong, Blinn-Phong dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong; Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong; Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian lighting (Phong, Blinn-Phong dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian lighting (Phong dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung lighting (Phong pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab sebelumnya ("Pengertian lighting (Phong, Blinn-Phong dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok kegagalan model lighting (Phong pada subbab ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait lighting (Phong dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang lighting (Phong dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan lighting (Phong dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teknik analisis terkait shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian shadow: shadow map) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar shadow: shadow map); Salah tafsir yang lazim mengenai shadow: shadow map); Teknik pengukuran yang terkait dengan shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian shadow: shadow map) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian shadow: shadow map) dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Pokok hubungan dasar shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian shadow: shadow map) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai shadow: shadow map) dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait shadow: shadow map). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan shadow: shadow map) dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait shadow: shadow map). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai shadow: shadow map)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendalaman: aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme aplikasi (game, film, arsitektur) langkah demi langkah; Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur); Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur); Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian shadow: shadow map) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung shadow: shadow map); Pertanyaan terbuka terkait shadow: shadow map); Sejarah singkat pemahaman tentang shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian shadow: shadow map) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian shadow: shadow map) dalam model teoretis untuk shadow: shadow map)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk shadow: shadow map). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk shadow: shadow map)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk shadow: shadow map). Ruang subbab sebelumnya ("Pengertian shadow: shadow map) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait shadow: shadow map) dalam model teoretis untuk shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk shadow: shadow map). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang shadow: shadow map) dalam model teoretis untuk shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait shadow: shadow map)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan shadow: shadow map) dalam model teoretis untuk shadow: shadow map)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur); Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur); Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur); Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok hubungan dasar aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok kegagalan model aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur); Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur); Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur); Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok kegagalan model aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Model teoretis untuk aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur); Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur); Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok hubungan dasar aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme PBR: albedo, roughness, metallic langkah demi langkah; Penerapan PBR: albedo, roughness, metallic pada kasus nyata; Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic; Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme PBR: albedo, roughness, metallic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ruang subbab berikutnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan PBR: albedo, roughness, metallic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Mekanisme PBR: albedo, roughness, metallic langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme lighting (Phong, Blinn-Phong langkah demi langkah; Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong; Penerapan lighting (Phong, Blinn-Phong pada kasus nyata; Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme lighting (Phong, Blinn-Phong langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung lighting (Phong pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme lighting (Phong, Blinn-Phong langkah demi langkah") dan subbab berikutnya ("Penerapan lighting (Phong, Blinn-Phong pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan lighting (Phong, Blinn-Phong pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan lighting (Phong, Blinn-Phong pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Sintesis sementara mengenai lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Bukti dan data mengenai PBR: albedo, roughness, metallic</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic; Penerapan PBR: albedo, roughness, metallic pada kasus nyata; Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai PBR: albedo, roughness, metallic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PBR: albedo dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PBR: albedo pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan PBR: albedo, roughness, metallic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PBR: albedo dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok kegagalan model PBR: albedo pada subbab ini</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PBR: albedo dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Contoh penerapan gagasan PBR: albedo, roughness, metallic</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic; Penerapan PBR: albedo, roughness, metallic pada kasus nyata; Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan PBR: albedo, roughness, metallic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PBR: albedo pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan PBR: albedo, roughness, metallic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok kegagalan model PBR: albedo pada subbab ini</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PBR: albedo, roughness, metallic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
