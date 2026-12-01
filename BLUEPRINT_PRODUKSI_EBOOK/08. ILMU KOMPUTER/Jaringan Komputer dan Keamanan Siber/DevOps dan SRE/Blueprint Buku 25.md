<h1>DevOps: CI/CD dengan Jenkins dan GitHub Actions</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> CI/CD (Jenkins, GitHub Actions, GitLab CI; pipeline: build, test, deploy; rollback); aplikasi (automation, continuous delivery). TIDAK membahas testing (dibahas di Buku 24-29, rumpun Pengujian Perangkat Lunak dan QA)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (GitOps Argo CD memangkas MTTR sampai 64 persen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem OpenTelemetry adalah tulang punggung observabilitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem GitOps Argo CD memangkas MTTR sampai 64 persen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions dengan pakem anggaran galat mengatur kecepatan rilis fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok DevOps dan SRE: anggaran galat mengatur kecepatan rilis fitur. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem runbook dikirim bersama kode aplikasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok DevOps dan SRE: anggaran galat mengatur kecepatan rilis fitur. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SLO ditulis sebagai kode Terraform); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: devOps: CI/CD dengan Jenkins dan GitHub Actions untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan rollback)". Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Contoh penerapan gagasan rollback)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian rollback) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar rollback); Mekanisme rollback) langkah demi langkah; Batas keabsahan dan kegagalan model rollback). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan rollback) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian rollback) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian contoh penerapan gagasan rollback). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rollback) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian rollback) dalam contoh penerapan gagasan rollback)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rollback) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: anggaran galat mengatur kecepatan rilis fitur. Istilah penyusunnya — rollback) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan rollback). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rollback) diringkas oleh pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rollback) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rollback) dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada rollback), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rollback) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rollback) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan rollback). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rollback) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan rollback). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem runbook dikirim bersama kode aplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rollback) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian contoh penerapan gagasan rollback). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rollback) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan rollback)</li>
    <li>Pokok hubungan dasar rollback) pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rollback) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: SLO ditulis sebagai kode Terraform. Istilah penyusunnya — rollback) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan rollback). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rollback) diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rollback) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rollback) dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada rollback), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rollback) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rollback) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan rollback). Ruang subbab sebelumnya ("Pengertian rollback) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme rollback) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian rollback) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme rollback) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem runbook dikirim bersama kode aplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rollback) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rollback) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan rollback). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran galat mengatur kecepatan rilis fitur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme rollback) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian contoh penerapan gagasan rollback). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rollback) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme rollback) langkah demi langkah dalam contoh penerapan gagasan rollback)</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rollback) dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (rollback)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan rollback) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rollback) bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rollback) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan rollback) diambil kasus yang memuat rollback), lalu rollback) dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rollback) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rollback) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan rollback) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar rollback)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan rollback) dengan pakem anggaran galat mengatur kecepatan rilis fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rollback), kekeliruan khas pembaca adalah tertukar antara rollback) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian contoh penerapan gagasan rollback). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rollback) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan rollback)</li>
    <li>Pokok kegagalan model rollback) pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rollback) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: SLO ditulis sebagai kode Terraform. Pembaca dikenalkan pada kosakata pokoknya — rollback) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan rollback), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rollback) diringkas oleh pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rollback) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rollback) dari awal sampai akhir: rumusan soal, penerapan pakem anggaran galat mengatur kecepatan rilis fitur pada rollback), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rollback) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rollback) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan rollback). Ruang subbab sebelumnya ("Mekanisme rollback) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme rollback) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rollback) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian contoh penerapan gagasan rollback). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rollback) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai rollback) dalam contoh penerapan gagasan rollback)</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rollback), dibaca persis dalam pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Pembaca dikenalkan pada kosakata pokoknya — rollback) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan rollback), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rollback).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rollback), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan rollback) yang memuat rollback): diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada rollback) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rollback) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rollback), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan rollback). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rollback)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada rollback) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran galat mengatur kecepatan rilis fitur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian contoh penerapan gagasan rollback). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rollback) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan rollback) dalam contoh penerapan gagasan rollback)</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rollback) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Unsur istilah yang menyusunnya (rollback)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan rollback) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rollback) diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rollback) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rollback) dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada rollback), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rollback) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rollback) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan rollback). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan rollback) untuk dipakai pada bab berikutnya, "Pipeline: build, test, deploy". Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rollback) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rollback) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan rollback). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pipeline: build, test, deploy</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pipeline: build, test, deploy; Mekanisme pipeline: build, test, deploy langkah demi langkah; Bukti, data, dan contoh pendukung pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pipeline: build, test, deploy sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pipeline: build dalam pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pipeline: build, test, deploy. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian pipeline: build, test, deploy. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pipeline: build, test, deploy dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pipeline: build, test, deploy</li>
    <li>Pokok hubungan dasar pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pipeline: build, test, deploy. Ruang subbab sebelumnya ("Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme pipeline: build, test, deploy langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pipeline: build, test, deploy rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pipeline: build, test, deploy. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem runbook dikirim bersama kode aplikasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme pipeline: build, test, deploy langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pipeline: build dalam pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy langkah demi langkah pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem GitOps Argo CD memangkas MTTR sampai 64 persen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") dan subbab berikutnya ("Bukti, data, dan contoh pendukung pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pipeline: build, test, deploy dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pipeline: build, test, deploy</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pipeline: build pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem runbook dikirim bersama kode aplikasi pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pipeline: build, test, deploy langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem SLO ditulis sebagai kode Terraform; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pipeline: build, test, deploy</li>
    <li>Pokok kegagalan model pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: OpenTelemetry adalah tulang punggung observabilitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pipeline: build, test, deploy. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pipeline: build, test, deploy dengan pakem GitOps Argo CD memangkas MTTR sampai 64 persen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pipeline: build, test, deploy. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pipeline: build, test, deploy untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang pipeline: build, test, deploy". Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem OpenTelemetry adalah tulang punggung observabilitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (GitOps Argo CD memangkas MTTR sampai 64 persen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Batas keabsahan uraian tentang pipeline: build, test, deploy</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung pipeline: build, test, deploy; Penerapan pipeline: build, test, deploy pada kasus nyata; Batas keabsahan dan kegagalan model pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang pipeline: build, test, deploy sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian batas keabsahan uraian tentang pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pipeline: build dalam batas keabsahan uraian tentang pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang pipeline: build, test, deploy. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pipeline: build, test, deploy dengan pakem anggaran galat mengatur kecepatan rilis fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian batas keabsahan uraian tentang pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang pipeline: build, test, deploy</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pipeline: build pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem OpenTelemetry adalah tulang punggung observabilitas pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang pipeline: build, test, deploy. Ruang subbab sebelumnya ("Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan pipeline: build, test, deploy pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pipeline: build, test, deploy pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem GitOps Argo CD memangkas MTTR sampai 64 persen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan pipeline: build, test, deploy pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian batas keabsahan uraian tentang pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pipeline: build dalam batas keabsahan uraian tentang pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: OpenTelemetry adalah tulang punggung observabilitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang pipeline: build, test, deploy. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pipeline: build, test, deploy") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang pipeline: build, test, deploy dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian batas keabsahan uraian tentang pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang pipeline: build, test, deploy</li>
    <li>Pokok kegagalan model pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang pipeline: build, test, deploy. Ruang subbab sebelumnya ("Penerapan pipeline: build, test, deploy pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pipeline: build, test, deploy pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem runbook dikirim bersama kode aplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian batas keabsahan uraian tentang pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pipeline: build dalam batas keabsahan uraian tentang pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem OpenTelemetry adalah tulang punggung observabilitas pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem runbook dikirim bersama kode aplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian batas keabsahan uraian tentang pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam batas keabsahan uraian tentang pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pipeline: build, test, deploy") dan subbab berikutnya ("Sintesis sementara mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem runbook dikirim bersama kode aplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (OpenTelemetry adalah tulang punggung observabilitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian batas keabsahan uraian tentang pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pipeline: build dalam batas keabsahan uraian tentang pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem runbook dikirim bersama kode aplikasi pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang pipeline: build, test, deploy. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang pipeline: build, test, deploy untuk dipakai pada bab berikutnya, "Teknik analisis terkait pipeline: build, test, deploy". Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait pipeline: build, test, deploy</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui besaran penentu dan hubungan dasar pipeline: build, test, deploy; Mekanisme pipeline: build, test, deploy langkah demi langkah; Batas keabsahan dan kegagalan model pipeline: build, test, deploy; Salah tafsir yang lazim mengenai pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait pipeline: build, test, deploy sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian teknik analisis terkait pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait pipeline: build, test, deploy</li>
    <li>Pokok hubungan dasar pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian teknik analisis terkait pipeline: build, test, deploy. Ke depan, hasilnya diteruskan ke "Mekanisme pipeline: build, test, deploy langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan teknik analisis terkait pipeline: build, test, deploy dengan pakem anggaran galat mengatur kecepatan rilis fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pipeline: build, test, deploy langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian teknik analisis terkait pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pipeline: build dalam teknik analisis terkait pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy langkah demi langkah pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan teknik analisis terkait pipeline: build, test, deploy dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian teknik analisis terkait pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait pipeline: build, test, deploy</li>
    <li>Pokok kegagalan model pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait pipeline: build, test, deploy. Ruang subbab sebelumnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pipeline: build, test, deploy langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian teknik analisis terkait pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pipeline: build dalam teknik analisis terkait pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem runbook dikirim bersama kode aplikasi diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait pipeline: build, test, deploy. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SLO ditulis sebagai kode Terraform); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian teknik analisis terkait pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam teknik analisis terkait pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem runbook dikirim bersama kode aplikasi diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait pipeline: build, test, deploy. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran galat mengatur kecepatan rilis fitur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian teknik analisis terkait pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pipeline: build dalam teknik analisis terkait pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem runbook dikirim bersama kode aplikasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait pipeline: build, test, deploy. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") dan subbab berikutnya ("Sintesis sementara mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan teknik analisis terkait pipeline: build, test, deploy dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian teknik analisis terkait pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pipeline: build dalam teknik analisis terkait pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait pipeline: build, test, deploy untuk dipakai pada bab berikutnya, "Model teoretis untuk pipeline: build, test, deploy". Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model teoretis untuk pipeline: build, test, deploy</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui penerapan pipeline: build, test, deploy pada kasus nyata; Batas keabsahan dan kegagalan model pipeline: build, test, deploy; Salah tafsir yang lazim mengenai pipeline: build, test, deploy; Pertanyaan terbuka terkait pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk pipeline: build, test, deploy sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan pipeline: build, test, deploy pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian model teoretis untuk pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pipeline: build dalam model teoretis untuk pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pipeline: build, test, deploy. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian model teoretis untuk pipeline: build, test, deploy. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pipeline: build, test, deploy rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk pipeline: build, test, deploy. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OpenTelemetry adalah tulang punggung observabilitas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian model teoretis untuk pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk pipeline: build, test, deploy</li>
    <li>Pokok kegagalan model pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pipeline: build, test, deploy. Ruang subbab sebelumnya ("Penerapan pipeline: build, test, deploy pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pipeline: build, test, deploy pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan model teoretis untuk pipeline: build, test, deploy dengan pakem GitOps Argo CD memangkas MTTR sampai 64 persen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian model teoretis untuk pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pipeline: build dalam model teoretis untuk pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk pipeline: build, test, deploy. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") dan subbab berikutnya ("Pertanyaan terbuka terkait pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (runbook dikirim bersama kode aplikasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian model teoretis untuk pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pipeline: build dalam model teoretis untuk pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: OpenTelemetry adalah tulang punggung observabilitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem GitOps Argo CD memangkas MTTR sampai 64 persen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk pipeline: build, test, deploy. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan model teoretis untuk pipeline: build, test, deploy dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian model teoretis untuk pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pipeline: build dalam model teoretis untuk pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem anggaran galat mengatur kecepatan rilis fitur pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem GitOps Argo CD memangkas MTTR sampai 64 persen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian model teoretis untuk pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam model teoretis untuk pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pipeline: build, test, deploy") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan model teoretis untuk pipeline: build, test, deploy dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian model teoretis untuk pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pipeline: build dalam model teoretis untuk pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk pipeline: build, test, deploy untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI". Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem OpenTelemetry adalah tulang punggung observabilitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI; Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata; Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CI/CD (Jenkins tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian CI/CD (Jenkins dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: SLO ditulis sebagai kode Terraform. Unsur istilah yang menyusunnya (CI/CD (Jenkins; gitHub Actions; gitLab CI) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CI/CD (Jenkins, GitHub Actions, GitLab CI meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem OpenTelemetry adalah tulang punggung observabilitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung CI/CD (Jenkins pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CI/CD (Jenkins, GitHub Actions, GitLab CI, dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Istilah penyusunnya — CI/CD (Jenkins; gitHub Actions; gitLab CI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI yang memuat CI/CD (Jenkins: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada CI/CD (Jenkins, GitHub Actions, GitLab CI baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CI/CD (Jenkins diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CI/CD (Jenkins — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan CI/CD (Jenkins dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada kasus nyata pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Unsur istilah yang menyusunnya (CI/CD (Jenkins; gitHub Actions; gitLab CI) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem GitOps Argo CD memangkas MTTR sampai 64 persen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CI/CD (Jenkins, GitHub Actions, GitLab CI rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SLO ditulis sebagai kode Terraform, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CI/CD (Jenkins tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai CI/CD (Jenkins dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CI/CD (Jenkins, GitHub Actions, GitLab CI rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran galat mengatur kecepatan rilis fitur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CI/CD (Jenkins — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang CI/CD (Jenkins dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Istilah penyusunnya — CI/CD (Jenkins; gitHub Actions; gitLab CI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Sintesis sementara mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem SLO ditulis sebagai kode Terraform; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai CI/CD (Jenkins dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Istilah penyusunnya — CI/CD (Jenkins; gitHub Actions; gitLab CI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada CI/CD (Jenkins, GitHub Actions, GitLab CI untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami pipeline: build, test, deploy". Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem SLO ditulis sebagai kode Terraform; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan pendekatan dalam memahami pipeline: build, test, deploy</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pipeline: build, test, deploy; Batas keabsahan dan kegagalan model pipeline: build, test, deploy; Salah tafsir yang lazim mengenai pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami pipeline: build, test, deploy sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pipeline: build dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem runbook dikirim bersama kode aplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy</li>
    <li>Pokok hubungan dasar pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Ruang subbab sebelumnya ("Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem SLO ditulis sebagai kode Terraform; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pipeline: build, test, deploy rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran galat mengatur kecepatan rilis fitur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy</li>
    <li>Pokok kegagalan model pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem runbook dikirim bersama kode aplikasi pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pipeline: build dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem OpenTelemetry adalah tulang punggung observabilitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami pipeline: build, test, deploy dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") dan subbab berikutnya ("Sintesis sementara mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (runbook dikirim bersama kode aplikasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pipeline: build dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami pipeline: build, test, deploy. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami pipeline: build, test, deploy untuk dipakai pada bab berikutnya, "Keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini". Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami pipeline: build, test, deploy dengan pakem GitOps Argo CD memangkas MTTR sampai 64 persen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui mekanisme CI/CD (Jenkins, GitHub Actions, GitLab CI langkah demi langkah; Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI; Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI; Pertanyaan terbuka terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme CI/CD (Jenkins, GitHub Actions, GitLab CI langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme CI/CD (Jenkins dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI langkah demi langkah pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — SLO ditulis sebagai kode Terraform. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CI/CD (Jenkins, GitHub Actions, GitLab CI meletakkan bekal bagi seluruh rangkaian keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini dengan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CI/CD (Jenkins, GitHub Actions, GitLab CI, kekeliruan khas pembaca adalah tertukar antara CI/CD (Jenkins dan gitHub Actions, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CI/CD (Jenkins dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung CI/CD (Jenkins pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — GitOps Argo CD memangkas MTTR sampai 64 persen. Unsur istilah yang menyusunnya (CI/CD (Jenkins; gitHub Actions; gitLab CI) diurai lebih dulu, sebab kekeliruan pada keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme CI/CD (Jenkins, GitHub Actions, GitLab CI langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme CI/CD (Jenkins, GitHub Actions, GitLab CI langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini dengan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai CI/CD (Jenkins dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CI/CD (Jenkins, GitHub Actions, GitLab CI, dibaca persis dalam pakem kelompok DevOps dan SRE: SLO ditulis sebagai kode Terraform. Istilah penyusunnya — CI/CD (Jenkins; gitHub Actions; gitLab CI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini yang memuat CI/CD (Jenkins: diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada CI/CD (Jenkins, GitHub Actions, GitLab CI baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CI/CD (Jenkins diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Pertanyaan terbuka terkait CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem runbook dikirim bersama kode aplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada CI/CD (Jenkins, GitHub Actions, GitLab CI ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kebijakan sebagai kode (OPA) menjadi gerbang pipeline); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait CI/CD (Jenkins dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CI/CD (Jenkins, GitHub Actions, GitLab CI, dibaca persis dalam pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini yang memuat CI/CD (Jenkins: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada CI/CD (Jenkins, GitHub Actions, GitLab CI baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CI/CD (Jenkins diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CI/CD (Jenkins dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang CI/CD (Jenkins dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — OpenTelemetry adalah tulang punggung observabilitas. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini dengan pakem anggaran galat mengatur kecepatan rilis fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan CI/CD (Jenkins dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem anggaran galat mengatur kecepatan rilis fitur pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem GitOps Argo CD memangkas MTTR sampai 64 persen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CI/CD (Jenkins, GitHub Actions, GitLab CI rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan CI/CD (Jenkins, GitHub Actions, GitLab CI dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem runbook dikirim bersama kode aplikasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui mekanisme pipeline: build, test, deploy langkah demi langkah; Bukti, data, dan contoh pendukung pipeline: build, test, deploy; Salah tafsir yang lazim mengenai pipeline: build, test, deploy; Teknik pengukuran yang terkait dengan pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme pipeline: build, test, deploy langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pipeline: build dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy langkah demi langkah pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini dengan pakem GitOps Argo CD memangkas MTTR sampai 64 persen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pipeline: build pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pipeline: build, test, deploy langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem OpenTelemetry adalah tulang punggung observabilitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pipeline: build dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem SLO ditulis sebagai kode Terraform dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran galat mengatur kecepatan rilis fitur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem SLO ditulis sebagai kode Terraform dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (runbook dikirim bersama kode aplikasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pipeline: build dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem runbook dikirim bersama kode aplikasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") dan subbab berikutnya ("Sintesis sementara mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pipeline: build dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Studi kasus: pipeline: build, test, deploy pada sistem nyata". Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan pipeline: build, test, deploy dengan bahasan lain di buku ini dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi kasus: pipeline: build, test, deploy pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui besaran penentu dan hubungan dasar pipeline: build, test, deploy; Mekanisme pipeline: build, test, deploy langkah demi langkah; Bukti, data, dan contoh pendukung pipeline: build, test, deploy; Pertanyaan terbuka terkait pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: pipeline: build, test, deploy pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian studi kasus: pipeline: build, test, deploy pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: pipeline: build, test, deploy pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: pipeline: build, test, deploy pada sistem nyata</li>
    <li>Pokok hubungan dasar pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada studi kasus: pipeline: build, test, deploy pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem runbook dikirim bersama kode aplikasi pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: pipeline: build, test, deploy pada sistem nyata. Ruang subbab berikutnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian studi kasus: pipeline: build, test, deploy pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme pipeline: build, test, deploy langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem SLO ditulis sebagai kode Terraform; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pipeline: build, test, deploy rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: pipeline: build, test, deploy pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran galat mengatur kecepatan rilis fitur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pipeline: build, test, deploy langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian studi kasus: pipeline: build, test, deploy pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pipeline: build dalam studi kasus: pipeline: build, test, deploy pada sistem nyata</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy langkah demi langkah pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: pipeline: build, test, deploy pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem OpenTelemetry adalah tulang punggung observabilitas pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: pipeline: build, test, deploy pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") dan subbab berikutnya ("Bukti, data, dan contoh pendukung pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem GitOps Argo CD memangkas MTTR sampai 64 persen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pipeline: build, test, deploy rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: pipeline: build, test, deploy pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem runbook dikirim bersama kode aplikasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian studi kasus: pipeline: build, test, deploy pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: pipeline: build, test, deploy pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pipeline: build pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada studi kasus: pipeline: build, test, deploy pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: OpenTelemetry adalah tulang punggung observabilitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: pipeline: build, test, deploy pada sistem nyata diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: pipeline: build, test, deploy pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pipeline: build, test, deploy langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan studi kasus: pipeline: build, test, deploy pada sistem nyata dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian studi kasus: pipeline: build, test, deploy pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pipeline: build dalam studi kasus: pipeline: build, test, deploy pada sistem nyata</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada studi kasus: pipeline: build, test, deploy pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: pipeline: build, test, deploy pada sistem nyata diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: pipeline: build, test, deploy pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pipeline: build, test, deploy") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan studi kasus: pipeline: build, test, deploy pada sistem nyata dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian studi kasus: pipeline: build, test, deploy pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pipeline: build dalam studi kasus: pipeline: build, test, deploy pada sistem nyata</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: pipeline: build, test, deploy pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: pipeline: build, test, deploy pada sistem nyata yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: pipeline: build, test, deploy pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian studi kasus: pipeline: build, test, deploy pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam studi kasus: pipeline: build, test, deploy pada sistem nyata</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada studi kasus: pipeline: build, test, deploy pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: pipeline: build, test, deploy pada sistem nyata yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: pipeline: build, test, deploy pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pipeline: build, test, deploy") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem SLO ditulis sebagai kode Terraform dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (runbook dikirim bersama kode aplikasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian studi kasus: pipeline: build, test, deploy pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pipeline: build dalam studi kasus: pipeline: build, test, deploy pada sistem nyata</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: pipeline: build, test, deploy pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: pipeline: build, test, deploy pada sistem nyata diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem GitOps Argo CD memangkas MTTR sampai 64 persen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: pipeline: build, test, deploy pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: pipeline: build, test, deploy pada sistem nyata untuk dipakai pada bab berikutnya, "Mekanisme di balik pipeline: build, test, deploy". Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan studi kasus: pipeline: build, test, deploy pada sistem nyata dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Mekanisme di balik pipeline: build, test, deploy</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pipeline: build, test, deploy; Mekanisme pipeline: build, test, deploy langkah demi langkah; Salah tafsir yang lazim mengenai pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik pipeline: build, test, deploy sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian mekanisme di balik pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pipeline: build dalam mekanisme di balik pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik pipeline: build, test, deploy. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian mekanisme di balik pipeline: build, test, deploy. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian mekanisme di balik pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik pipeline: build, test, deploy</li>
    <li>Pokok hubungan dasar pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran galat mengatur kecepatan rilis fitur diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik pipeline: build, test, deploy. Ruang subbab sebelumnya ("Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme pipeline: build, test, deploy langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (OpenTelemetry adalah tulang punggung observabilitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme pipeline: build, test, deploy langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian mekanisme di balik pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pipeline: build dalam mekanisme di balik pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik pipeline: build, test, deploy. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem runbook dikirim bersama kode aplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pipeline: build, test, deploy rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik pipeline: build, test, deploy. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OpenTelemetry adalah tulang punggung observabilitas, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian mekanisme di balik pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pipeline: build dalam mekanisme di balik pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pipeline: build, test, deploy langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan mekanisme di balik pipeline: build, test, deploy dengan pakem GitOps Argo CD memangkas MTTR sampai 64 persen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian mekanisme di balik pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pipeline: build dalam mekanisme di balik pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem GitOps Argo CD memangkas MTTR sampai 64 persen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik pipeline: build, test, deploy. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan mekanisme di balik pipeline: build, test, deploy dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian mekanisme di balik pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam mekanisme di balik pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem runbook dikirim bersama kode aplikasi diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik pipeline: build, test, deploy. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pipeline: build, test, deploy") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem OpenTelemetry adalah tulang punggung observabilitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SLO ditulis sebagai kode Terraform); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian mekanisme di balik pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pipeline: build dalam mekanisme di balik pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik pipeline: build, test, deploy. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik pipeline: build, test, deploy untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini". Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (automation, continuous delivery); Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah; Penerapan aplikasi (automation, continuous delivery) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (automation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi (automation pada subbab ini</li>
    <li>Pokok continuous delivery) pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (automation, continuous delivery) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (automation; continuous delivery) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (automation, continuous delivery) diringkas oleh pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (automation, continuous delivery) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (automation dari awal sampai akhir: rumusan soal, penerapan pakem anggaran galat mengatur kecepatan rilis fitur pada aplikasi (automation, continuous delivery), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (automation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (automation, continuous delivery) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (automation, continuous delivery) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem OpenTelemetry adalah tulang punggung observabilitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (automation, continuous delivery) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (automation, continuous delivery) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem GitOps Argo CD memangkas MTTR sampai 64 persen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (automation dari continuous delivery) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (automation dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini</li>
    <li>Pokok continuous delivery) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (automation, continuous delivery) dipahami mengikuti pakem kelompok DevOps dan SRE — runbook dikirim bersama kode aplikasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (automation; continuous delivery) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (automation, continuous delivery) bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (automation, continuous delivery) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (automation, lalu aplikasi (automation, continuous delivery) dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (automation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (automation, continuous delivery) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (automation, continuous delivery)") dan subbab berikutnya ("Penerapan aplikasi (automation, continuous delivery) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (automation, continuous delivery)" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (automation, continuous delivery) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (automation, continuous delivery), kekeliruan khas pembaca adalah tertukar antara aplikasi (automation dan continuous delivery), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (automation, continuous delivery) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (automation dari continuous delivery) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (automation dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini</li>
    <li>Pokok continuous delivery) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (automation, continuous delivery) dipahami mengikuti pakem kelompok DevOps dan SRE — runbook dikirim bersama kode aplikasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (automation; continuous delivery) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (automation, continuous delivery) bertumpu pada pakem kelompok ini: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (automation, continuous delivery) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (automation, lalu aplikasi (automation, continuous delivery) dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (automation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (automation, continuous delivery) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (automation, continuous delivery), kekeliruan khas pembaca adalah tertukar antara aplikasi (automation dan continuous delivery), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (automation dari continuous delivery) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (automation dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini</li>
    <li>Pokok continuous delivery) pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (automation, continuous delivery) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Istilah penyusunnya — aplikasi (automation; continuous delivery) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (automation, continuous delivery) diringkas oleh pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (automation, continuous delivery) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (automation dari awal sampai akhir: rumusan soal, penerapan pakem OpenTelemetry adalah tulang punggung observabilitas pada aplikasi (automation, continuous delivery), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (automation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (automation, continuous delivery) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan aplikasi (automation, continuous delivery) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (automation, continuous delivery) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (automation, continuous delivery)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem SLO ditulis sebagai kode Terraform; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (automation, continuous delivery) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (automation, continuous delivery) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem GitOps Argo CD memangkas MTTR sampai 64 persen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (automation dari continuous delivery) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (automation dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini</li>
    <li>Pokok continuous delivery) pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (automation, continuous delivery) dipahami mengikuti pakem kelompok DevOps dan SRE — runbook dikirim bersama kode aplikasi. Unsur istilah yang menyusunnya (aplikasi (automation; continuous delivery)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (automation, continuous delivery) bertumpu pada pakem kelompok ini: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (automation, continuous delivery) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (automation, lalu aplikasi (automation, continuous delivery) dikerjakan mengikuti pakem OpenTelemetry adalah tulang punggung observabilitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (automation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (automation, continuous delivery) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (automation, continuous delivery)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (automation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (automation dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini</li>
    <li>Pokok continuous delivery) pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (automation, continuous delivery), dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Unsur istilah yang menyusunnya (aplikasi (automation; continuous delivery)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (automation, continuous delivery).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (automation, continuous delivery), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini yang memuat aplikasi (automation: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada aplikasi (automation, continuous delivery) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (automation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (automation, continuous delivery), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (automation, continuous delivery)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (automation, continuous delivery)" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (automation, continuous delivery)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem OpenTelemetry adalah tulang punggung observabilitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (automation, continuous delivery) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SLO ditulis sebagai kode Terraform); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (automation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (automation dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini</li>
    <li>Pokok continuous delivery) pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (automation, continuous delivery), dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (automation; continuous delivery) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (automation, continuous delivery).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (automation, continuous delivery), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini yang memuat aplikasi (automation: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran galat mengatur kecepatan rilis fitur diterapkan pada aplikasi (automation, continuous delivery) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (automation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (automation, continuous delivery), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (automation, continuous delivery)" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi (automation, continuous delivery) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi (automation, continuous delivery)". Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Besaran dan hubungan kunci pada aplikasi (automation, continuous delivery)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui mekanisme aplikasi (automation, continuous delivery) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (automation, continuous delivery); Penerapan aplikasi (automation, continuous delivery) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (automation, continuous delivery). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (automation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (automation dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery)</li>
    <li>Pokok continuous delivery) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (automation, continuous delivery), dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (automation; continuous delivery) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (automation, continuous delivery), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (automation, continuous delivery).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (automation, continuous delivery), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) yang memuat aplikasi (automation: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran galat mengatur kecepatan rilis fitur diterapkan pada aplikasi (automation, continuous delivery) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (automation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (automation, continuous delivery), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (automation, continuous delivery) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (automation, continuous delivery)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (automation, continuous delivery) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (OpenTelemetry adalah tulang punggung observabilitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Pada akhir subbab, pembaca sanggup membedakan aplikasi (automation dari continuous delivery) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (automation pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (automation, continuous delivery), dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Istilah penyusunnya — aplikasi (automation; continuous delivery) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (automation, continuous delivery).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (automation, continuous delivery), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) yang memuat aplikasi (automation: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada aplikasi (automation, continuous delivery) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (automation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (automation, continuous delivery), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Ruang subbab sebelumnya ("Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (automation, continuous delivery) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (automation, continuous delivery) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (automation, continuous delivery) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem SLO ditulis sebagai kode Terraform dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (automation, continuous delivery) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (automation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (automation dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery)</li>
    <li>Pokok continuous delivery) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (automation, continuous delivery) dipahami mengikuti pakem kelompok DevOps dan SRE — runbook dikirim bersama kode aplikasi. Unsur istilah yang menyusunnya (aplikasi (automation; continuous delivery)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (automation, continuous delivery) bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (automation, continuous delivery) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) diambil kasus yang memuat aplikasi (automation, lalu aplikasi (automation, continuous delivery) dikerjakan mengikuti pakem OpenTelemetry adalah tulang punggung observabilitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (automation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (automation, continuous delivery) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (automation, continuous delivery)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (automation, continuous delivery)" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (automation, continuous delivery)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) dengan pakem anggaran galat mengatur kecepatan rilis fitur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (automation, continuous delivery), kekeliruan khas pembaca adalah tertukar antara aplikasi (automation dan continuous delivery), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (automation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery)</li>
    <li>Pokok kegagalan model aplikasi (automation pada subbab ini</li>
    <li>Pokok continuous delivery) pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (automation, continuous delivery), dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Unsur istilah yang menyusunnya (aplikasi (automation; continuous delivery)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (automation, continuous delivery).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (automation, continuous delivery), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) yang memuat aplikasi (automation: diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada aplikasi (automation, continuous delivery) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (automation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (automation, continuous delivery), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (automation, continuous delivery) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (automation, continuous delivery) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (automation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (automation dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery)</li>
    <li>Pokok continuous delivery) pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (automation, continuous delivery), dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (automation; continuous delivery) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (automation, continuous delivery), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (automation, continuous delivery).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (automation, continuous delivery), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) yang memuat aplikasi (automation: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada aplikasi (automation, continuous delivery) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (automation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (automation, continuous delivery), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (automation, continuous delivery)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (automation, continuous delivery)" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (automation, continuous delivery)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (automation, continuous delivery) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran galat mengatur kecepatan rilis fitur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (automation, continuous delivery)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (automation, continuous delivery) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (automation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (automation dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery)</li>
    <li>Pokok continuous delivery) pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (automation, continuous delivery) dipahami mengikuti pakem kelompok DevOps dan SRE — runbook dikirim bersama kode aplikasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (automation; continuous delivery) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (automation, continuous delivery), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (automation, continuous delivery) bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (automation, continuous delivery) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) diambil kasus yang memuat aplikasi (automation, lalu aplikasi (automation, continuous delivery) dikerjakan mengikuti pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (automation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (automation, continuous delivery) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (automation, continuous delivery). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (automation, continuous delivery)" sebagai bekal masuk; tanpa bekal itu, aplikasi (automation, continuous delivery) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai pipeline: build, test, deploy". Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi (automation, continuous delivery) dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Bukti dan data mengenai pipeline: build, test, deploy</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pipeline: build, test, deploy; Mekanisme pipeline: build, test, deploy langkah demi langkah; Penerapan pipeline: build, test, deploy pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai pipeline: build, test, deploy sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian bukti dan data mengenai pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pipeline: build dalam bukti dan data mengenai pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pipeline: build, test, deploy sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pipeline: build, test, deploy diringkas oleh pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pipeline: build, test, deploy pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pipeline: build dari awal sampai akhir: rumusan soal, penerapan pakem runbook dikirim bersama kode aplikasi pada pipeline: build, test, deploy, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pipeline: build yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pipeline: build, test, deploy dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai pipeline: build, test, deploy. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai pipeline: build, test, deploy. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem GitOps Argo CD memangkas MTTR sampai 64 persen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pipeline: build, test, deploy sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian bukti dan data mengenai pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai pipeline: build, test, deploy</li>
    <li>Pokok hubungan dasar pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: OpenTelemetry adalah tulang punggung observabilitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem SLO ditulis sebagai kode Terraform sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai pipeline: build, test, deploy. Ruang subbab sebelumnya ("Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pipeline: build, test, deploy dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme pipeline: build, test, deploy langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai pipeline: build, test, deploy dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme pipeline: build, test, deploy langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian bukti dan data mengenai pipeline: build, test, deploy. Pada akhir subbab, pembaca sanggup membedakan pipeline: build dari test dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai pipeline: build, test, deploy.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pipeline: build dalam bukti dan data mengenai pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy langkah demi langkah pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem OpenTelemetry adalah tulang punggung observabilitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai pipeline: build, test, deploy. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pipeline: build, test, deploy") dan subbab berikutnya ("Penerapan pipeline: build, test, deploy pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pipeline: build, test, deploy pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai pipeline: build, test, deploy dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan pipeline: build, test, deploy pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian bukti dan data mengenai pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pipeline: build dalam bukti dan data mengenai pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada kasus nyata pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai pipeline: build, test, deploy. Ruang subbab sebelumnya ("Mekanisme pipeline: build, test, deploy langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pipeline: build, test, deploy langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem OpenTelemetry adalah tulang punggung observabilitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (runbook dikirim bersama kode aplikasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian bukti dan data mengenai pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai pipeline: build, test, deploy</li>
    <li>Pokok kegagalan model pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem runbook dikirim bersama kode aplikasi diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai pipeline: build, test, deploy. Ruang subbab sebelumnya ("Penerapan pipeline: build, test, deploy pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pipeline: build, test, deploy pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian bukti dan data mengenai pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pipeline: build dalam bukti dan data mengenai pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai pipeline: build, test, deploy. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") dan subbab berikutnya ("Sintesis sementara mengenai pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai pipeline: build, test, deploy dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian bukti dan data mengenai pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pipeline: build dalam bukti dan data mengenai pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai pipeline: build, test, deploy untuk dipakai pada bab berikutnya, "Pendalaman: rollback)". Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pendalaman: rollback)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui penerapan rollback) pada kasus nyata; Batas keabsahan dan kegagalan model rollback); Salah tafsir yang lazim mengenai rollback); Pertanyaan terbuka terkait rollback). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: rollback) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan rollback) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian pendalaman: rollback). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rollback) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan rollback) pada kasus nyata dalam pendalaman: rollback)</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rollback) dipahami mengikuti pakem kelompok DevOps dan SRE — SLO ditulis sebagai kode Terraform. Unsur istilah yang menyusunnya (rollback)) diurai lebih dulu, sebab kekeliruan pada pendalaman: rollback) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rollback) bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rollback) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: rollback) diambil kasus yang memuat rollback), lalu rollback) dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rollback) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rollback) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: rollback) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rollback) meletakkan bekal bagi seluruh rangkaian pendalaman: rollback). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pendalaman: rollback) dengan pakem GitOps Argo CD memangkas MTTR sampai 64 persen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rollback), kekeliruan khas pembaca adalah tertukar antara rollback) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian pendalaman: rollback). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rollback) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: rollback)</li>
    <li>Pokok kegagalan model rollback) pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rollback) dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (rollback)) diurai lebih dulu, sebab kekeliruan pada pendalaman: rollback) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rollback) bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rollback) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: rollback) diambil kasus yang memuat rollback), lalu rollback) dikerjakan mengikuti pakem runbook dikirim bersama kode aplikasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rollback) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rollback) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: rollback) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan rollback) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan rollback) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pendalaman: rollback) dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian pendalaman: rollback). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rollback) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai rollback) dalam pendalaman: rollback)</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rollback) dipahami mengikuti pakem kelompok DevOps dan SRE — runbook dikirim bersama kode aplikasi. Unsur istilah yang menyusunnya (rollback)) diurai lebih dulu, sebab kekeliruan pada pendalaman: rollback) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rollback) bertumpu pada pakem kelompok ini: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rollback) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: rollback) diambil kasus yang memuat rollback), lalu rollback) dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rollback) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rollback) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: rollback) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rollback)") dan subbab berikutnya ("Pertanyaan terbuka terkait rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pendalaman: rollback) dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rollback), kekeliruan khas pembaca adalah tertukar antara rollback) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian pendalaman: rollback). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rollback) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait rollback) dalam pendalaman: rollback)</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rollback) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: SLO ditulis sebagai kode Terraform. Istilah penyusunnya — rollback) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: rollback). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rollback) diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rollback) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rollback) dari awal sampai akhir: rumusan soal, penerapan pakem anggaran galat mengatur kecepatan rilis fitur pada rollback), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rollback) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rollback) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: rollback) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai rollback)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem GitOps Argo CD memangkas MTTR sampai 64 persen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rollback) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian pendalaman: rollback). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rollback) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan rollback) dalam pendalaman: rollback)</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: anggaran galat mengatur kecepatan rilis fitur</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rollback), dibaca persis dalam pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Unsur istilah yang menyusunnya (rollback)) diurai lebih dulu, sebab kekeliruan pada pendalaman: rollback) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rollback).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rollback), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: rollback) yang memuat rollback): diketahui dan ditanyakan ditulis lebih dulu, pakem OpenTelemetry adalah tulang punggung observabilitas diterapkan pada rollback) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rollback) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rollback), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: rollback). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: rollback) untuk dipakai pada bab berikutnya, "Mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI". Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem anggaran galat mengatur kecepatan rilis fitur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada rollback) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kebijakan sebagai kode (OPA) menjadi gerbang pipeline); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI; Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata; Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CI/CD (Jenkins tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian CI/CD (Jenkins dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CI/CD (Jenkins, GitHub Actions, GitLab CI, dibaca persis dalam pakem kelompok DevOps dan SRE: anggaran galat mengatur kecepatan rilis fitur. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI yang memuat CI/CD (Jenkins: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada CI/CD (Jenkins, GitHub Actions, GitLab CI baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CI/CD (Jenkins diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CI/CD (Jenkins, GitHub Actions, GitLab CI meletakkan bekal bagi seluruh rangkaian mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CI/CD (Jenkins dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok hubungan dasar CI/CD (Jenkins pada subbab ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — GitOps Argo CD memangkas MTTR sampai 64 persen. Unsur istilah yang menyusunnya (CI/CD (Jenkins; gitHub Actions; gitLab CI) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CI/CD (Jenkins, GitHub Actions, GitLab CI, kekeliruan khas pembaca adalah tertukar antara CI/CD (Jenkins dan gitHub Actions, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan CI/CD (Jenkins dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — SLO ditulis sebagai kode Terraform. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem OpenTelemetry adalah tulang punggung observabilitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI dengan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CI/CD (Jenkins, GitHub Actions, GitLab CI, kekeliruan khas pembaca adalah tertukar antara CI/CD (Jenkins dan gitHub Actions, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CI/CD (Jenkins dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok kegagalan model CI/CD (Jenkins pada subbab ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — SLO ditulis sebagai kode Terraform. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: runbook dikirim bersama kode aplikasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI dengan pakem OpenTelemetry adalah tulang punggung observabilitas; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai CI/CD (Jenkins dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CI/CD (Jenkins, GitHub Actions, GitLab CI, dibaca persis dalam pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI yang memuat CI/CD (Jenkins: diketahui dan ditanyakan ditulis lebih dulu, pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline diterapkan pada CI/CD (Jenkins, GitHub Actions, GitLab CI baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CI/CD (Jenkins diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada CI/CD (Jenkins, GitHub Actions, GitLab CI ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran galat mengatur kecepatan rilis fitur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CI/CD (Jenkins tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam CI/CD (Jenkins dalam mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem anggaran galat mengatur kecepatan rilis fitur pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik CI/CD (Jenkins, GitHub Actions, GitLab CI untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI". Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI; Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI; Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CI/CD (Jenkins tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian CI/CD (Jenkins dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: SLO ditulis sebagai kode Terraform. Istilah penyusunnya — CI/CD (Jenkins; gitHub Actions; gitLab CI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CI/CD (Jenkins, GitHub Actions, GitLab CI meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung CI/CD (Jenkins pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: GitOps Argo CD memangkas MTTR sampai 64 persen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (CI/CD (Jenkins; gitHub Actions; gitLab CI) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: GitOps Argo CD memangkas MTTR sampai 64 persen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian CI/CD (Jenkins, GitHub Actions, GitLab CI dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem OpenTelemetry adalah tulang punggung observabilitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CI/CD (Jenkins — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok kegagalan model CI/CD (Jenkins pada subbab ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CI/CD (Jenkins, GitHub Actions, GitLab CI, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — CI/CD (Jenkins; gitHub Actions; gitLab CI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI yang memuat CI/CD (Jenkins: diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada CI/CD (Jenkins, GitHub Actions, GitLab CI baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CI/CD (Jenkins diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem runbook dikirim bersama kode aplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CI/CD (Jenkins dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang CI/CD (Jenkins dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — anggaran galat mengatur kecepatan rilis fitur. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CI/CD (Jenkins tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan CI/CD (Jenkins dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Istilah penyusunnya — CI/CD (Jenkins; gitHub Actions; gitLab CI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem OpenTelemetry adalah tulang punggung observabilitas; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CI/CD (Jenkins, GitHub Actions, GitLab CI rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran galat mengatur kecepatan rilis fitur, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam CI/CD (Jenkins dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (CI/CD (Jenkins; gitHub Actions; gitLab CI) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: OpenTelemetry adalah tulang punggung observabilitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem GitOps Argo CD memangkas MTTR sampai 64 persen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada rollback)". Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar CI/CD (Jenkins, GitHub Actions, GitLab CI dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Parameter penentu dan sensitivitasnya pada rollback)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui mekanisme rollback) langkah demi langkah; Batas keabsahan dan kegagalan model rollback); Salah tafsir yang lazim mengenai rollback); Pertanyaan terbuka terkait rollback). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada rollback) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme rollback) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rollback). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rollback) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme rollback) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada rollback)</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rollback), dibaca persis dalam pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Pembaca dikenalkan pada kosakata pokoknya — rollback) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada rollback), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rollback).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rollback), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada rollback) yang memuat rollback): diketahui dan ditanyakan ditulis lebih dulu, pakem SLO ditulis sebagai kode Terraform diterapkan pada rollback) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rollback) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rollback), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada rollback). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rollback) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada rollback). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada rollback) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (runbook dikirim bersama kode aplikasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rollback). Pada akhir subbab, pembaca sanggup membedakan rollback) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada rollback).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada rollback)</li>
    <li>Pokok kegagalan model rollback) pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rollback) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Istilah penyusunnya — rollback) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada rollback). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rollback) diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rollback) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rollback) dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada rollback), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rollback) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rollback) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada rollback). Ruang subbab sebelumnya ("Mekanisme rollback) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme rollback) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rollback) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rollback). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rollback) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai rollback) dalam parameter penentu dan sensitivitasnya pada rollback)</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rollback) dipahami mengikuti pakem kelompok DevOps dan SRE — anggaran galat mengatur kecepatan rilis fitur. Unsur istilah yang menyusunnya (rollback)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada rollback) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rollback) bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rollback) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada rollback) diambil kasus yang memuat rollback), lalu rollback) dikerjakan mengikuti pakem OpenTelemetry adalah tulang punggung observabilitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rollback) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rollback) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada rollback). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rollback)") dan subbab berikutnya ("Pertanyaan terbuka terkait rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada rollback) dengan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rollback), kekeliruan khas pembaca adalah tertukar antara rollback) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rollback). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rollback) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait rollback) dalam parameter penentu dan sensitivitasnya pada rollback)</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rollback) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: anggaran galat mengatur kecepatan rilis fitur. Istilah penyusunnya — rollback) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada rollback). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rollback) diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rollback) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rollback) dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada rollback), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rollback) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rollback) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada rollback) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai rollback)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang rollback)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem SLO ditulis sebagai kode Terraform; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rollback) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang rollback)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rollback) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada rollback). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rollback) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang rollback) dalam parameter penentu dan sensitivitasnya pada rollback)</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rollback) sebagaimana dirumuskan pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Istilah penyusunnya — rollback) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada rollback). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rollback) diringkas oleh pakem kelompok berikut: runbook dikirim bersama kode aplikasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rollback) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rollback) dari awal sampai akhir: rumusan soal, penerapan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline pada rollback), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rollback) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rollback) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada rollback). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait rollback)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait rollback)" sebagai bekal masuk; tanpa bekal itu, rollback) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada rollback) untuk dipakai pada bab berikutnya, "Teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI". Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rollback) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI; Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata; Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI; Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok hubungan dasar CI/CD (Jenkins pada subbab ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Unsur istilah yang menyusunnya (CI/CD (Jenkins; gitHub Actions; gitLab CI) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem anggaran galat mengatur kecepatan rilis fitur pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab berikutnya ("Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CI/CD (Jenkins, GitHub Actions, GitLab CI meletakkan bekal bagi seluruh rangkaian teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Ke depan, hasilnya diteruskan ke "Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem runbook dikirim bersama kode aplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CI/CD (Jenkins, GitHub Actions, GitLab CI rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Pada akhir subbab, pembaca sanggup membedakan CI/CD (Jenkins dari gitHub Actions dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan CI/CD (Jenkins dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SLO ditulis sebagai kode Terraform; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — runbook dikirim bersama kode aplikasi. Unsur istilah yang menyusunnya (CI/CD (Jenkins; gitHub Actions; gitLab CI) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CI/CD (Jenkins, GitHub Actions, GitLab CI, kekeliruan khas pembaca adalah tertukar antara CI/CD (Jenkins dan gitHub Actions, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CI/CD (Jenkins — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok kegagalan model CI/CD (Jenkins pada subbab ini</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CI/CD (Jenkins, GitHub Actions, GitLab CI dipahami mengikuti pakem kelompok DevOps dan SRE — anggaran galat mengatur kecepatan rilis fitur. Istilah penyusunnya — CI/CD (Jenkins; gitHub Actions; gitLab CI — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CI/CD (Jenkins, GitHub Actions, GitLab CI bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CI/CD (Jenkins, GitHub Actions, GitLab CI dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI diambil kasus yang memuat CI/CD (Jenkins, lalu CI/CD (Jenkins, GitHub Actions, GitLab CI dikerjakan mengikuti pakem OpenTelemetry adalah tulang punggung observabilitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CI/CD (Jenkins dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CI/CD (Jenkins, GitHub Actions, GitLab CI harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan CI/CD (Jenkins, GitHub Actions, GitLab CI pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CI/CD (Jenkins dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang CI/CD (Jenkins dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CI/CD (Jenkins, GitHub Actions, GitLab CI, dibaca persis dalam pakem kelompok DevOps dan SRE: SLO ditulis sebagai kode Terraform. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CI/CD (Jenkins, GitHub Actions, GitLab CI.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI yang memuat CI/CD (Jenkins: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada CI/CD (Jenkins, GitHub Actions, GitLab CI baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CI/CD (Jenkins diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CI/CD (Jenkins, GitHub Actions, GitLab CI, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI") dan subbab berikutnya ("Sintesis sementara mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem runbook dikirim bersama kode aplikasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai CI/CD (Jenkins, GitHub Actions, GitLab CI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CI/CD (Jenkins, GitHub Actions, GitLab CI secara tepat dalam rangkaian teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CI/CD (Jenkins tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai CI/CD (Jenkins dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI</li>
    <li>Pokok gitHub Actions pada subbab ini</li>
    <li>Pokok gitLab CI pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CI/CD (Jenkins, GitHub Actions, GitLab CI sebagaimana dirumuskan pakem kelompok DevOps dan SRE: OpenTelemetry adalah tulang punggung observabilitas. Pembaca dikenalkan pada kosakata pokoknya — CI/CD (Jenkins; gitHub Actions; gitLab CI — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CI/CD (Jenkins, GitHub Actions, GitLab CI diringkas oleh pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CI/CD (Jenkins, GitHub Actions, GitLab CI pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CI/CD (Jenkins dari awal sampai akhir: rumusan soal, penerapan pakem SLO ditulis sebagai kode Terraform pada CI/CD (Jenkins, GitHub Actions, GitLab CI, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CI/CD (Jenkins yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CI/CD (Jenkins, GitHub Actions, GitLab CI dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang CI/CD (Jenkins, GitHub Actions, GitLab CI" sebagai bekal masuk; tanpa bekal itu, CI/CD (Jenkins, GitHub Actions, GitLab CI kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait CI/CD (Jenkins, GitHub Actions, GitLab CI untuk dipakai pada bab berikutnya, "Pendalaman: pipeline: build, test, deploy". Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem runbook dikirim bersama kode aplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CI/CD (Jenkins, GitHub Actions, GitLab CI sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pendalaman: pipeline: build, test, deploy</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui penerapan pipeline: build, test, deploy pada kasus nyata; Batas keabsahan dan kegagalan model pipeline: build, test, deploy; Sejarah singkat pemahaman tentang pipeline: build, test, deploy; Teknik pengukuran yang terkait dengan pipeline: build, test, deploy. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: pipeline: build, test, deploy sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan pipeline: build, test, deploy pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pendalaman: pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pipeline: build dalam pendalaman: pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada pendalaman: pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: OpenTelemetry adalah tulang punggung observabilitas. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pipeline: build, test, deploy meletakkan bekal bagi seluruh rangkaian pendalaman: pipeline: build, test, deploy. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pendalaman: pipeline: build, test, deploy dengan pakem GitOps Argo CD memangkas MTTR sampai 64 persen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pipeline: build, test, deploy, kekeliruan khas pembaca adalah tertukar antara pipeline: build dan test, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pendalaman: pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: pipeline: build, test, deploy</li>
    <li>Pokok kegagalan model pipeline: build pada subbab ini</li>
    <li>Pokok test pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem runbook dikirim bersama kode aplikasi diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: pipeline: build, test, deploy. Ruang subbab sebelumnya ("Penerapan pipeline: build, test, deploy pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pipeline: build, test, deploy pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem OpenTelemetry adalah tulang punggung observabilitas dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pendalaman: pipeline: build, test, deploy. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pipeline: build dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pipeline: build dalam pendalaman: pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: kebijakan sebagai kode (OPA) menjadi gerbang pipeline</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Unsur istilah yang menyusunnya (pipeline: build; test; deploy) diurai lebih dulu, sebab kekeliruan pada pendalaman: pipeline: build, test, deploy umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: GitOps Argo CD memangkas MTTR sampai 64 persen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem anggaran galat mengatur kecepatan rilis fitur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pipeline: build, test, deploy dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pipeline: build, test, deploy") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pendalaman: pipeline: build, test, deploy dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pendalaman: pipeline: build, test, deploy. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pipeline: build — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pipeline: build dalam pendalaman: pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: OpenTelemetry adalah tulang punggung observabilitas; kerangka kerja terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pipeline: build, test, deploy, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Istilah penyusunnya — pipeline: build; test; deploy — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: pipeline: build, test, deploy. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pipeline: build, test, deploy.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pipeline: build, test, deploy, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: pipeline: build, test, deploy yang memuat pipeline: build: diketahui dan ditanyakan ditulis lebih dulu, pakem GitOps Argo CD memangkas MTTR sampai 64 persen diterapkan pada pipeline: build, test, deploy baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pipeline: build diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pipeline: build, test, deploy, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: pipeline: build, test, deploy. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pipeline: build, test, deploy") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem SLO ditulis sebagai kode Terraform dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pipeline: build, test, deploy ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran galat mengatur kecepatan rilis fitur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam pipeline: build, test, deploy</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pipeline: build, test, deploy secara tepat dalam rangkaian pendalaman: pipeline: build, test, deploy. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pipeline: build tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pipeline: build dalam pendalaman: pipeline: build, test, deploy</li>
    <li>Pokok test pada subbab ini</li>
    <li>Pokok deploy pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: runbook dikirim bersama kode aplikasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pipeline: build, test, deploy dipahami mengikuti pakem kelompok DevOps dan SRE — kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — pipeline: build; test; deploy — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: pipeline: build, test, deploy, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pipeline: build, test, deploy bertumpu pada pakem kelompok ini: SLO ditulis sebagai kode Terraform. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pipeline: build, test, deploy dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: pipeline: build, test, deploy diambil kasus yang memuat pipeline: build, lalu pipeline: build, test, deploy dikerjakan mengikuti pakem OpenTelemetry adalah tulang punggung observabilitas sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pipeline: build dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pipeline: build, test, deploy harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: pipeline: build, test, deploy. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pipeline: build, test, deploy") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pipeline: build, test, deploy" sebagai bekal masuk; tanpa bekal itu, pipeline: build, test, deploy kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: pipeline: build, test, deploy untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions". Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan pendalaman: pipeline: build, test, deploy dengan pakem runbook dikirim bersama kode aplikasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DevOps: CI/CD dengan Jenkins dan GitHub Actions" (Bidang Ilmu Komputer, cabang Jaringan Komputer dan Keamanan Siber, kelompok DevOps dan SRE). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: anggaran galat mengatur kecepatan rilis fitur; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: SLO ditulis sebagai kode Terraform. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem runbook dikirim bersama kode aplikasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SLO ditulis sebagai kode Terraform, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; kerangka kerja terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok DevOps dan SRE — GitOps Argo CD memangkas MTTR sampai 64 persen. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: anggaran galat mengatur kecepatan rilis fitur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem runbook dikirim bersama kode aplikasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Jaringan Komputer dan Keamanan Siber, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions dengan pakem SLO ditulis sebagai kode Terraform; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: GitOps Argo CD memangkas MTTR sampai 64 persen; dimensi hitung terkait: SLO ditulis sebagai kode Terraform</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok DevOps dan SRE: runbook dikirim bersama kode aplikasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OpenTelemetry adalah tulang punggung observabilitas. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran galat mengatur kecepatan rilis fitur diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem SLO ditulis sebagai kode Terraform dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (OpenTelemetry adalah tulang punggung observabilitas); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kebijakan sebagai kode (OPA) menjadi gerbang pipeline; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok DevOps dan SRE: GitOps Argo CD memangkas MTTR sampai 64 persen. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem OpenTelemetry adalah tulang punggung observabilitas pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kebijakan sebagai kode (OPA) menjadi gerbang pipeline, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; kerangka kerja terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok DevOps dan SRE: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran galat mengatur kecepatan rilis fitur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem runbook dikirim bersama kode aplikasi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Jaringan Komputer dan Keamanan Siber, pokok ini bertumpu pada pakem GitOps Argo CD memangkas MTTR sampai 64 persen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: runbook dikirim bersama kode aplikasi; dimensi hitung terkait: OpenTelemetry adalah tulang punggung observabilitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok DevOps dan SRE: SLO ditulis sebagai kode Terraform. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kebijakan sebagai kode (OPA) menjadi gerbang pipeline. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem GitOps Argo CD memangkas MTTR sampai 64 persen pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: devOps: CI/CD dengan Jenkins dan GitHub Actions. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok DevOps dan SRE. Kedudukan subbab ini pada cabang Jaringan Komputer dan Keamanan Siber ditopang oleh pakem anggaran galat mengatur kecepatan rilis fitur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
