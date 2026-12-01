<h1>Word Embedding: Word2Vec hingga GloVe</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Word embedding (Word2Vec: skip-gram, CBOW; GloVe; FastText sekilas; aplikasi: similarity, analogy, downstream task); aplikasi di industri (search, recommendation). TIDAK membahas transformer (dibahas di Buku 12-17, rumpun Deep Learning dan Jaringan Saraf)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: word Embedding: Word2Vec hingga GloVe. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pertanyaan terbuka seputar fastText sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui besaran penentu dan hubungan dasar fastText sekilas; Penerapan fastText sekilas pada kasus nyata; Batas keabsahan dan kegagalan model fastText sekilas; Sejarah singkat pemahaman tentang fastText sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar fastText sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar fastText sekilas</li>
    <li>Pokok hubungan dasar fastText sekilas pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan fastText sekilas pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan fastText sekilas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fastText sekilas pada kasus nyata dalam pertanyaan terbuka seputar fastText sekilas</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fastText sekilas") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar fastText sekilas</li>
    <li>Pokok kegagalan model fastText sekilas pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar fastText sekilas. Ruang subbab sebelumnya ("Penerapan fastText sekilas pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fastText sekilas dalam pertanyaan terbuka seputar fastText sekilas</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar fastText sekilas. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fastText sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fastText sekilas dalam pertanyaan terbuka seputar fastText sekilas</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar fastText sekilas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fastText sekilas") dan subbab berikutnya ("Sintesis sementara mengenai fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fastText sekilas dalam pertanyaan terbuka seputar fastText sekilas</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; dimensi hitung terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar fastText sekilas. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah; Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW; Salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram, CBOW; Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme word embedding (Word2Vec: skip-gram dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW langkah demi langkah pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan word embedding (Word2Vec: skip-gram dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram dalam batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian aplikasi di industri (search, recommendation) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi di industri (search, recommendation); Penerapan aplikasi di industri (search, recommendation) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (search, recommendation) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (search dalam studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (search pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi di industri (search, recommendation) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di industri (search, recommendation) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri (search, recommendation) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (search dalam studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata</li>
    <li>Pokok recommendation) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (search dalam studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di industri (search, recommendation) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (search dalam studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (search dalam studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (search dalam studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri (search, recommendation) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini; Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah; Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW; Salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram, CBOW. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian word embedding (Word2Vec: skip-gram dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab berikutnya ("Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme word embedding (Word2Vec: skip-gram dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW langkah demi langkah pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok kegagalan model word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Parameter penentu dan sensitivitasnya pada fastText sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui besaran penentu dan hubungan dasar fastText sekilas; Mekanisme fastText sekilas langkah demi langkah; Batas keabsahan dan kegagalan model fastText sekilas; Salah tafsir yang lazim mengenai fastText sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada fastText sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada fastText sekilas</li>
    <li>Pokok hubungan dasar fastText sekilas pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme fastText sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme fastText sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fastText sekilas langkah demi langkah dalam parameter penentu dan sensitivitasnya pada fastText sekilas</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada fastText sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fastText sekilas") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada fastText sekilas</li>
    <li>Pokok kegagalan model fastText sekilas pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme fastText sekilas langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fastText sekilas dalam parameter penentu dan sensitivitasnya pada fastText sekilas</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada fastText sekilas. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fastText sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fastText sekilas dalam parameter penentu dan sensitivitasnya pada fastText sekilas</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada fastText sekilas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fastText sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fastText sekilas dalam parameter penentu dan sensitivitasnya pada fastText sekilas</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW; Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW; Penerapan word embedding (Word2Vec: skip-gram, CBOW pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian word embedding (Word2Vec: skip-gram dalam besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok hubungan dasar word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Penerapan word embedding (Word2Vec: skip-gram, CBOW pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan word embedding (Word2Vec: skip-gram, CBOW pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan word embedding (Word2Vec: skip-gram dalam besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada kasus nyata pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram dalam besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Penerapan word embedding (Word2Vec: skip-gram, CBOW pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk aplikasi di industri (search, recommendation)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di industri (search, recommendation); Penerapan aplikasi di industri (search, recommendation) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation); Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di industri (search, recommendation) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi di industri (search, recommendation)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (search pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (search, recommendation) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi di industri (search, recommendation) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri (search, recommendation) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (search dalam model teoretis untuk aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (search, recommendation) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (search dalam model teoretis untuk aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (search, recommendation). Ruang subbab sebelumnya ("Penerapan aplikasi di industri (search, recommendation) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (search dalam model teoretis untuk aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (search, recommendation) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (search dalam model teoretis untuk aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri (search, recommendation). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Word embedding (Word2Vec: skip-gram, CBOW</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW; Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah; Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan word embedding (Word2Vec: skip-gram, CBOW sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian word embedding (Word2Vec: skip-gram dalam word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok hubungan dasar word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme word embedding (Word2Vec: skip-gram dalam word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW langkah demi langkah pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram dalam word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Mekanisme word embedding (Word2Vec: skip-gram, CBOW langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram dalam word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram dalam word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Sintesis sementara mengenai word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai word embedding (Word2Vec: skip-gram dalam word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW; Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW; Penerapan word embedding (Word2Vec: skip-gram, CBOW pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian word embedding (Word2Vec: skip-gram dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok hubungan dasar word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Pengertian word embedding (Word2Vec: skip-gram, CBOW dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Penerapan word embedding (Word2Vec: skip-gram, CBOW pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan word embedding (Word2Vec: skip-gram, CBOW pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan word embedding (Word2Vec: skip-gram dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada kasus nyata pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok kegagalan model word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW. Ruang subbab sebelumnya ("Penerapan word embedding (Word2Vec: skip-gram, CBOW pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan word embedding (Word2Vec: skip-gram dalam teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait word embedding (Word2Vec: skip-gram, CBOW dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk gloVe</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui besaran penentu dan hubungan dasar gloVe; Bukti, data, dan contoh pendukung gloVe; Batas keabsahan dan kegagalan model gloVe; Salah tafsir yang lazim mengenai gloVe. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk gloVe sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk gloVe</li>
    <li>Pokok hubungan dasar gloVe pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk gloVe. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk gloVe</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gloVe pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk gloVe. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gloVe") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk gloVe</li>
    <li>Pokok kegagalan model gloVe pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk gloVe. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gloVe") dan subbab berikutnya ("Salah tafsir yang lazim mengenai gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gloVe dalam model teoretis untuk gloVe</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; dimensi hitung terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gloVe") dan subbab berikutnya ("Pertanyaan terbuka terkait gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gloVe dalam model teoretis untuk gloVe</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk gloVe. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gloVe") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gloVe dalam model teoretis untuk gloVe</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk gloVe. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gloVe") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gloVe dalam model teoretis untuk gloVe</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation); Pertanyaan terbuka terkait aplikasi di industri (search, recommendation); Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation); Teknik pengukuran yang terkait dengan aplikasi di industri (search, recommendation). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (search dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (search dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (search dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (search dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (search dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (search, recommendation)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (search dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri (search, recommendation) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendalaman: gloVe</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian gloVe dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar gloVe; Mekanisme gloVe langkah demi langkah; Batas keabsahan dan kegagalan model gloVe. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: gloVe sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gloVe dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gloVe dalam pendalaman: gloVe</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: gloVe</li>
    <li>Pokok hubungan dasar gloVe pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: gloVe. Ruang subbab sebelumnya ("Pengertian gloVe dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme gloVe langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme gloVe langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gloVe langkah demi langkah dalam pendalaman: gloVe</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gloVe") dan subbab berikutnya ("Batas keabsahan dan kegagalan model gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: gloVe</li>
    <li>Pokok kegagalan model gloVe pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: gloVe. Ruang subbab sebelumnya ("Mekanisme gloVe langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gloVe dalam pendalaman: gloVe</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: gloVe. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian aplikasi: similarity, analogy, downstream task) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: similarity, analogy, downstream task); Batas keabsahan dan kegagalan model aplikasi: similarity, analogy, downstream task); Salah tafsir yang lazim mengenai aplikasi: similarity, analogy, downstream task). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: similarity, analogy, downstream task) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: similarity dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini</li>
    <li>Pokok analogy pada subbab ini</li>
    <li>Pokok downstream task) pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: similarity, analogy, downstream task)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: similarity, analogy, downstream task)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi: similarity pada subbab ini</li>
    <li>Pokok analogy pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian aplikasi: similarity, analogy, downstream task) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: similarity, analogy, downstream task)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi: similarity, analogy, downstream task)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi: similarity pada subbab ini</li>
    <li>Pokok analogy pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: similarity, analogy, downstream task)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: similarity, analogy, downstream task)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: similarity, analogy, downstream task)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: similarity dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini</li>
    <li>Pokok analogy pada subbab ini</li>
    <li>Pokok downstream task) pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: similarity, analogy, downstream task)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: similarity, analogy, downstream task)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi: similarity, analogy, downstream task)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: similarity dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini</li>
    <li>Pokok analogy pada subbab ini</li>
    <li>Pokok downstream task) pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: similarity, analogy, downstream task)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: similarity, analogy, downstream task)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi: similarity, analogy, downstream task)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: similarity dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini</li>
    <li>Pokok analogy pada subbab ini</li>
    <li>Pokok downstream task) pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: similarity, analogy, downstream task)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: similarity, analogy, downstream task)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: similarity, analogy, downstream task)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: similarity dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini</li>
    <li>Pokok analogy pada subbab ini</li>
    <li>Pokok downstream task) pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: similarity, analogy, downstream task) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: similarity, analogy, downstream task)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Teknik analisis terkait gloVe</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian gloVe dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar gloVe; Mekanisme gloVe langkah demi langkah; Salah tafsir yang lazim mengenai gloVe. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait gloVe sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gloVe dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gloVe dalam teknik analisis terkait gloVe</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait gloVe</li>
    <li>Pokok hubungan dasar gloVe pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait gloVe. Ruang subbab sebelumnya ("Pengertian gloVe dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme gloVe langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme gloVe langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gloVe langkah demi langkah dalam teknik analisis terkait gloVe</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait gloVe. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gloVe") dan subbab berikutnya ("Salah tafsir yang lazim mengenai gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gloVe dalam teknik analisis terkait gloVe</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; dimensi hitung terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait gloVe. Ruang subbab sebelumnya ("Mekanisme gloVe langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gloVe dalam teknik analisis terkait gloVe</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Mekanisme di balik fastText sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian fastText sekilas dan kedudukannya dalam bab ini; Mekanisme fastText sekilas langkah demi langkah; Penerapan fastText sekilas pada kasus nyata; Batas keabsahan dan kegagalan model fastText sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik fastText sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fastText sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fastText sekilas dalam mekanisme di balik fastText sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fastText sekilas. Ruang subbab berikutnya ("Mekanisme fastText sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme fastText sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fastText sekilas langkah demi langkah dalam mekanisme di balik fastText sekilas</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian fastText sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan fastText sekilas pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan fastText sekilas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fastText sekilas pada kasus nyata dalam mekanisme di balik fastText sekilas</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fastText sekilas. Ruang subbab sebelumnya ("Mekanisme fastText sekilas langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik fastText sekilas</li>
    <li>Pokok kegagalan model fastText sekilas pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fastText sekilas. Ruang subbab sebelumnya ("Penerapan fastText sekilas pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fastText sekilas dalam mekanisme di balik fastText sekilas</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fastText sekilas. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Batas keabsahan uraian tentang aplikasi di industri (search, recommendation)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian aplikasi di industri (search, recommendation) dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri (search, recommendation) langkah demi langkah; Penerapan aplikasi di industri (search, recommendation) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di industri (search, recommendation) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (search, recommendation) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (search dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation). Ruang subbab berikutnya ("Mekanisme aplikasi di industri (search, recommendation) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri (search, recommendation) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri (search dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation). Ruang subbab sebelumnya ("Pengertian aplikasi di industri (search, recommendation) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di industri (search, recommendation) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri (search, recommendation) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (search dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation). Ruang subbab sebelumnya ("Mekanisme aplikasi di industri (search, recommendation) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (search dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation). Ruang subbab sebelumnya ("Penerapan aplikasi di industri (search, recommendation) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di industri (search, recommendation)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (search dalam batas keabsahan uraian tentang aplikasi di industri (search, recommendation)</li>
    <li>Pokok recommendation) pada subbab ini</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri (search, recommendation) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (search, recommendation)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Bukti dan data mengenai fastText sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui besaran penentu dan hubungan dasar fastText sekilas; Batas keabsahan dan kegagalan model fastText sekilas; Pertanyaan terbuka terkait fastText sekilas; Sejarah singkat pemahaman tentang fastText sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai fastText sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai fastText sekilas</li>
    <li>Pokok hubungan dasar fastText sekilas pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai fastText sekilas</li>
    <li>Pokok kegagalan model fastText sekilas pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fastText sekilas") dan subbab berikutnya ("Pertanyaan terbuka terkait fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fastText sekilas dalam bukti dan data mengenai fastText sekilas</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai fastText sekilas. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fastText sekilas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fastText sekilas dalam bukti dan data mengenai fastText sekilas</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; kerangka kerja terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fastText sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fastText sekilas dalam bukti dan data mengenai fastText sekilas</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai fastText sekilas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Bukti dan data mengenai gloVe</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian gloVe dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar gloVe; Penerapan gloVe pada kasus nyata; Salah tafsir yang lazim mengenai gloVe. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai gloVe sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gloVe dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gloVe dalam bukti dan data mengenai gloVe</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai gloVe</li>
    <li>Pokok hubungan dasar gloVe pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai gloVe. Ruang subbab sebelumnya ("Pengertian gloVe dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan gloVe pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan gloVe pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gloVe pada kasus nyata dalam bukti dan data mengenai gloVe</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; dimensi hitung terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai gloVe. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gloVe") dan subbab berikutnya ("Salah tafsir yang lazim mengenai gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gloVe dalam bukti dan data mengenai gloVe</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan gloVe pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gloVe dalam bukti dan data mengenai gloVe</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai gloVe. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gloVe") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam gloVe</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gloVe dalam bukti dan data mengenai gloVe</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai gloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gloVe") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW; Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW; Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW; Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model word embedding (Word2Vec: skip-gram pada subbab ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; dimensi hitung terkait: embedding statis memberi satu vektor per kata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram dalam keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram dalam keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; dimensi hitung terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait word embedding (Word2Vec: skip-gram, CBOW") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram, CBOW</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam word embedding (Word2Vec: skip-gram dalam keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini</li>
    <li>Pokok CBOW pada subbab ini</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan word embedding (Word2Vec: skip-gram, CBOW dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang word embedding (Word2Vec: skip-gram, CBOW") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Perbandingan pendekatan dalam memahami fastText sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui mekanisme fastText sekilas langkah demi langkah; Salah tafsir yang lazim mengenai fastText sekilas; Pertanyaan terbuka terkait fastText sekilas; Sejarah singkat pemahaman tentang fastText sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami fastText sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme fastText sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fastText sekilas langkah demi langkah dalam perbandingan pendekatan dalam memahami fastText sekilas</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fastText sekilas dalam perbandingan pendekatan dalam memahami fastText sekilas</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme fastText sekilas langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fastText sekilas dalam perbandingan pendekatan dalam memahami fastText sekilas</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fastText sekilas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fastText sekilas dalam perbandingan pendekatan dalam memahami fastText sekilas</li>
    <li>Kerangka: embedding statis memberi satu vektor per kata; kerangka kerja terkait: BERT memahami konteks dari dua arah sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fastText sekilas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fastText sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fastText sekilas dalam perbandingan pendekatan dalam memahami fastText sekilas</li>
    <li>Kerangka: TF-IDF kalah dari embedding kontekstual pada sentimen; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fastText sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fastText sekilas dalam perbandingan pendekatan dalam memahami fastText sekilas</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fastText sekilas. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fastText sekilas") dan subbab berikutnya ("Sintesis sementara mengenai fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai fastText sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fastText sekilas dalam perbandingan pendekatan dalam memahami fastText sekilas</li>
    <li>Kerangka: WordPiece memotong kata menjadi subkata di BERT; dimensi hitung terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fastText sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fastText sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Word Embedding: Word2Vec hingga GloVe" (Bidang Ilmu Komputer, cabang Kecerdasan Artifisial dan Pembelajaran Mesin, kelompok Pemrosesan Bahasa Alami). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: WordPiece memotong kata menjadi subkata di BERT</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: token [CLS] mewakili keseluruhan kalimat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: BERT memahami konteks dari dua arah sekaligus; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tiga embedding dijumlahkan: token, segmen, posisi; kerangka kerja terkait: TF-IDF kalah dari embedding kontekstual pada sentimen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: token [CLS] mewakili keseluruhan kalimat; kerangka kerja terkait: tiga embedding dijumlahkan: token, segmen, posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: word Embedding: Word2Vec hingga GloVe. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
