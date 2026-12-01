<h1>Fine-Tuning LLM: LoRA dan QLoRA</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Fine-tuning LLM (LoRA, QLoRA, PEFT; dataset preparation; aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); aplikasi di industri. TIDAK membahas prompt engineering (dibahas di Buku 31)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri; Mekanisme aplikasi di industri langkah demi langkah; Penerapan aplikasi di industri pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam aplikasi di industri</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam aplikasi di industri</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah; Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT; Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab berikutnya ("Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT langkah demi langkah pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme fine-tuning LLM (LoRA, QLoRA, PEFT langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fine-tuning LLM (LoRA dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan dataset preparation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui mekanisme dataset preparation langkah demi langkah; Batas keabsahan dan kegagalan model dataset preparation; Salah tafsir yang lazim mengenai dataset preparation; Perbandingan dengan pendekatan lain dalam dataset preparation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan dataset preparation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme dataset preparation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme dataset preparation langkah demi langkah dalam contoh penerapan gagasan dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan dataset preparation. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan dataset preparation</li>
    <li>Pokok kegagalan model dataset preparation pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan dataset preparation. Ruang subbab sebelumnya ("Mekanisme dataset preparation langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai dataset preparation dalam contoh penerapan gagasan dataset preparation</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dataset preparation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dataset preparation dalam contoh penerapan gagasan dataset preparation</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan dataset preparation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai dataset preparation") dan subbab berikutnya ("Sintesis sementara mengenai dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dataset preparation dalam contoh penerapan gagasan dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan dataset preparation. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti dan data mengenai aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi di industri; Pertanyaan terbuka terkait aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata; Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT; Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab berikutnya ("Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada kasus nyata pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pendalaman: dataset preparation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian dataset preparation dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar dataset preparation; Penerapan dataset preparation pada kasus nyata; Pertanyaan terbuka terkait dataset preparation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: dataset preparation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian dataset preparation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: dataset preparation. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: dataset preparation</li>
    <li>Pokok hubungan dasar dataset preparation pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Pengertian dataset preparation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan dataset preparation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan dataset preparation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan dataset preparation pada kasus nyata dalam pendalaman: dataset preparation</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dataset preparation") dan subbab berikutnya ("Pertanyaan terbuka terkait dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Penerapan dataset preparation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dataset preparation") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan dataset preparation") dan subbab berikutnya ("Sintesis sementara mengenai dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dataset preparation dalam pendalaman: dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: dataset preparation. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok hubungan dasar aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab berikutnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: bahasa Indonesia dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: bahasa Indonesia dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok kegagalan model aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Penerapan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: bahasa Indonesia dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: bahasa Indonesia dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: bahasa Indonesia dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok hubungan dasar aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Pengertian aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: bahasa Indonesia dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: bahasa Indonesia dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT; Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT; Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok kegagalan model fine-tuning LLM (LoRA pada subbab ini</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fine-tuning LLM (LoRA dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fine-tuning LLM (LoRA dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok hubungan dasar aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab berikutnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: bahasa Indonesia dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok kegagalan model aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: bahasa Indonesia dalam model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model teoretis untuk aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di industri; Bukti, data, dan contoh pendukung aplikasi di industri; Salah tafsir yang lazim mengenai aplikasi di industri; Pertanyaan terbuka terkait aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam model teoretis untuk aplikasi di industri</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada dataset preparation</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar dataset preparation; Bukti, data, dan contoh pendukung dataset preparation; Penerapan dataset preparation pada kasus nyata; Pertanyaan terbuka terkait dataset preparation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada dataset preparation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Pokok hubungan dasar dataset preparation pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung dataset preparation pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dataset preparation") dan subbab berikutnya ("Penerapan dataset preparation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan dataset preparation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan dataset preparation pada kasus nyata dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada dataset preparation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung dataset preparation") dan subbab berikutnya ("Pertanyaan terbuka terkait dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dataset preparation dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada dataset preparation. Ruang subbab sebelumnya ("Penerapan dataset preparation pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dataset preparation dalam parameter penentu dan sensitivitasnya pada dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis); Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok hubungan dasar aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok kegagalan model aplikasi: bahasa Indonesia pada subbab ini</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; kerangka kerja terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: bahasa Indonesia dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)</li>
    <li>Pokok domain spesifik: hukum pada subbab ini</li>
    <li>Pokok medis) pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: bahasa Indonesia, domain spesifik: hukum, medis)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata; Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT; Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada kasus nyata pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fine-tuning LLM (LoRA, QLoRA, PEFT pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fine-tuning LLM (LoRA dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Fine-tuning LLM (LoRA, QLoRA, PEFT</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT; Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT; Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fine-tuning LLM (LoRA, QLoRA, PEFT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok hubungan dasar fine-tuning LLM (LoRA pada subbab ini</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pengertian fine-tuning LLM (LoRA, QLoRA, PEFT dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: pralatih mempelajari prediksi token berikutnya; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fine-tuning LLM (LoRA, QLoRA, PEFT") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA, QLoRA, PEFT</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fine-tuning LLM (LoRA dalam fine-tuning LLM (LoRA, QLoRA, PEFT</li>
    <li>Pokok QLoRA pada subbab ini</li>
    <li>Pokok PEFT pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fine-tuning LLM (LoRA, QLoRA, PEFT. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fine-tuning LLM (LoRA, QLoRA, PEFT") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Batas keabsahan uraian tentang dataset preparation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui besaran penentu dan hubungan dasar dataset preparation; Batas keabsahan dan kegagalan model dataset preparation; Pertanyaan terbuka terkait dataset preparation; Sejarah singkat pemahaman tentang dataset preparation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang dataset preparation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Pokok hubungan dasar dataset preparation pada subbab ini</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang dataset preparation. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Pokok kegagalan model dataset preparation pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dataset preparation") dan subbab berikutnya ("Pertanyaan terbuka terkait dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dataset preparation dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang dataset preparation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dataset preparation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dataset preparation dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang dataset preparation. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dataset preparation") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan dataset preparation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dataset preparation dalam batas keabsahan uraian tentang dataset preparation</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang dataset preparation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang dataset preparation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Parameter penentu dan sensitivitasnya pada aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di industri; Penerapan aplikasi di industri pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri; Sejarah singkat pemahaman tentang aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: halusinasi adalah masalah keandalan sistem, bukan sekadar model; dimensi hitung terkait: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; dimensi hitung terkait: pralatih mempelajari prediksi token berikutnya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam parameter penentu dan sensitivitasnya pada aplikasi di industri</li>
    <li>Kerangka: 50 token virtual menambah hanya 0,2 juta parameter Mistral-7B; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Fine-Tuning LLM: LoRA dan QLoRA" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Model Bahasa Besar dan AI Generatif). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; kerangka kerja terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: halusinasi adalah masalah keandalan sistem, bukan sekadar model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: prompt mengubah konteks; pralatih mengubah parameter; dimensi hitung terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; dimensi hitung terkait: prompt mengubah konteks; pralatih mengubah parameter</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: embedding kalimat untuk temu kembali berbeda dari embedding token; kerangka kerja terkait: suhu dan top-p mengubah dekoding, bukan pengetahuan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: suhu dan top-p mengubah dekoding, bukan pengetahuan; kerangka kerja terkait: embedding kalimat untuk temu kembali berbeda dari embedding token</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: fine-Tuning LLM: LoRA dan QLoRA. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
