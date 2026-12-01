<h1>Simulasi: Cloth, Hair, dan Rigid Body</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Simulasi (cloth, hair, rigid body, soft body; particle system; fluid: SPH); aplikasi (film, game, iklan); aplikasi industri. TIDAK membahas animasi karakter (dibahas di Buku 08)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi industri". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: simulasi: Cloth, Hair, dan Rigid Body dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Model teoretis untuk aplikasi industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui penerapan aplikasi industri pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi industri; Sejarah singkat pemahaman tentang aplikasi industri; Perbandingan dengan pendekatan lain dalam aplikasi industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan aplikasi industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian model teoretis untuk aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi industri pada kasus nyata dalam model teoretis untuk aplikasi industri</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi industri. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi industri. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian model teoretis untuk aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi industri</li>
    <li>Pokok kegagalan model aplikasi industri pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi industri. Ruang subbab sebelumnya ("Penerapan aplikasi industri pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian model teoretis untuk aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi industri dalam model teoretis untuk aplikasi industri</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian model teoretis untuk aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi industri dalam model teoretis untuk aplikasi industri</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi industri dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian model teoretis untuk aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi industri dalam model teoretis untuk aplikasi industri</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi industri. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi industri untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi industri". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi industri dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Batas keabsahan uraian tentang aplikasi industri</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi industri; Mekanisme aplikasi industri langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi industri; Salah tafsir yang lazim mengenai aplikasi industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi industri</li>
    <li>Pokok hubungan dasar aplikasi industri pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi industri. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi industri langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem graph editor menyetel kurva interpolasi antar bingkai, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi industri langkah demi langkah dalam batas keabsahan uraian tentang aplikasi industri</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi industri dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri, kekeliruan khas pembaca adalah tertukar antara aplikasi industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi industri pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi industri. Ruang subbab sebelumnya ("Mekanisme aplikasi industri langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi industri langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi industri dalam batas keabsahan uraian tentang aplikasi industri</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi industri dalam batas keabsahan uraian tentang aplikasi industri</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri dalam batas keabsahan uraian tentang aplikasi industri</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi industri untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi (film, game, iklan)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi industri dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri, kekeliruan khas pembaca adalah tertukar antara aplikasi industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Salah tafsir yang lazim tentang aplikasi (film, game, iklan)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (film, game, iklan); Penerapan aplikasi (film, game, iklan) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (film, game, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi (film, game, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game, iklan) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi (film, game, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (film, game, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game, iklan) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi (film, game, iklan). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game, iklan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (film pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (film, game, iklan) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (film, game, iklan) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (film, game, iklan) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (film, game, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan)</li>
    <li>Pokok kegagalan model aplikasi (film pada subbab ini</li>
    <li>Pokok game pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (film, game, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Penerapan aplikasi (film, game, iklan) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (film, game, iklan) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (film, game, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (film, game, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (film, game, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (film, game, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (film, game, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (film dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi (film, game, iklan) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi (film, game, iklan)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (film, game, iklan) dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Besaran dan hubungan kunci pada aplikasi (film, game, iklan)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model aplikasi (film, game, iklan); Salah tafsir yang lazim mengenai aplikasi (film, game, iklan); Sejarah singkat pemahaman tentang aplikasi (film, game, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi (film, game, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game, iklan) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi (film, game, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game, iklan) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi (film, game, iklan). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game, iklan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (film, game, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan)</li>
    <li>Pokok kegagalan model aplikasi (film pada subbab ini</li>
    <li>Pokok game pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (film, game, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (film dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (film, game, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game, iklan) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi (film, game, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game, iklan) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (film, game, iklan) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem graph editor menyetel kurva interpolasi antar bingkai, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (film dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (film, game, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (film, game, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (film dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi (film, game, iklan) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi industri". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan aplikasi industri</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi industri; Penerapan aplikasi industri pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi industri; Pertanyaan terbuka terkait aplikasi industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian contoh penerapan gagasan aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan aplikasi industri</li>
    <li>Pokok hubungan dasar aplikasi industri pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi industri. Ruang subbab berikutnya ("Penerapan aplikasi industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi industri. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi industri dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi industri, kekeliruan khas pembaca adalah tertukar antara aplikasi industri dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian contoh penerapan gagasan aplikasi industri. Pada akhir subbab, pembaca sanggup membedakan aplikasi industri dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi industri pada kasus nyata dalam contoh penerapan gagasan aplikasi industri</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (motion capture merekam gerak aktor nyata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian contoh penerapan gagasan aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi industri dalam contoh penerapan gagasan aplikasi industri</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi industri. Ruang subbab sebelumnya ("Penerapan aplikasi industri pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem skinning mengikat mesh ke rig lewat bobot verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian contoh penerapan gagasan aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi industri dalam contoh penerapan gagasan aplikasi industri</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian contoh penerapan gagasan aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi industri dalam contoh penerapan gagasan aplikasi industri</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi industri. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian contoh penerapan gagasan aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi industri dalam contoh penerapan gagasan aplikasi industri</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi industri untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami particle system". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perbandingan pendekatan dalam memahami particle system</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui besaran penentu dan hubungan dasar particle system; Bukti, data, dan contoh pendukung particle system; Penerapan particle system pada kasus nyata; Batas keabsahan dan kegagalan model particle system. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami particle system sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian perbandingan pendekatan dalam memahami particle system. Pada akhir subbab, pembaca sanggup membedakan particle system dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami particle system.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami particle system</li>
    <li>Pokok hubungan dasar particle system pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah particle system, dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks particle system.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada particle system, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami particle system yang memuat particle system: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada particle system baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada particle system diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada particle system, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, particle system meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami particle system. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada particle system ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian perbandingan pendekatan dalam memahami particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami particle system</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung particle system pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah particle system, dibaca persis dalam pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — particle system — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami particle system. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks particle system.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada particle system, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami particle system yang memuat particle system: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada particle system baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada particle system diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada particle system, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar particle system") dan subbab berikutnya ("Penerapan particle system pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan particle system pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan particle system pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian perbandingan pendekatan dalam memahami particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan particle system pada kasus nyata dalam perbandingan pendekatan dalam memahami particle system</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (particle system) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami particle system umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung particle system") dan subbab berikutnya ("Batas keabsahan dan kegagalan model particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami particle system dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada particle system, kekeliruan khas pembaca adalah tertukar antara particle system dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian perbandingan pendekatan dalam memahami particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami particle system</li>
    <li>Pokok kegagalan model particle system pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti particle system sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur particle system diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi particle system pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus particle system dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada particle system, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data particle system yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang particle system dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami particle system. Ruang subbab sebelumnya ("Penerapan particle system pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan particle system pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil particle system sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian perbandingan pendekatan dalam memahami particle system. Pada akhir subbab, pembaca sanggup membedakan particle system dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami particle system.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang particle system dalam perbandingan pendekatan dalam memahami particle system</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah particle system, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (particle system) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami particle system umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks particle system.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada particle system, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami particle system yang memuat particle system: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada particle system baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada particle system diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada particle system, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model particle system") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian perbandingan pendekatan dalam memahami particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan particle system dalam perbandingan pendekatan dalam memahami particle system</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti particle system sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — particle system — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami particle system. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur particle system diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi particle system pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus particle system dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada particle system, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data particle system yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang particle system dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami particle system. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami particle system untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi (film, game, iklan)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil particle system sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada particle system rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami particle system. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan aplikasi (film, game, iklan)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (film, game, iklan); Salah tafsir yang lazim mengenai aplikasi (film, game, iklan); Sejarah singkat pemahaman tentang aplikasi (film, game, iklan); Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi (film, game, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan aplikasi (film, game, iklan)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (film pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi (film, game, iklan). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game, iklan) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi (film, game, iklan). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (film, game, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (film dalam contoh penerapan gagasan aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (skinning mengikat mesh ke rig lewat bobot verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (film dalam contoh penerapan gagasan aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game, iklan) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi (film, game, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game, iklan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (film, game, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (film dalam contoh penerapan gagasan aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dua belas prinsip animasi membuat gerak meyakinkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (film dalam contoh penerapan gagasan aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi (film, game, iklan) untuk dipakai pada bab berikutnya, "Aplikasi (film, game, iklan)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aplikasi (film, game, iklan)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (film, game, iklan); Mekanisme aplikasi (film, game, iklan) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (film, game, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi (film, game, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian aplikasi (film, game, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game, iklan) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada aplikasi (film, game, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (film, game, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game, iklan) meletakkan bekal bagi seluruh rangkaian aplikasi (film, game, iklan). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game, iklan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian aplikasi (film, game, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi (film, game, iklan)</li>
    <li>Pokok hubungan dasar aplikasi (film pada subbab ini</li>
    <li>Pokok game pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi (film, game, iklan) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (film, game, iklan) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan aplikasi (film, game, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi (film, game, iklan) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (film dalam aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi (film, game, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: motion capture merekam gerak aktor nyata. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (film, game, iklan)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan aplikasi (film, game, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian aplikasi (film, game, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam aplikasi (film, game, iklan)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (film pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game, iklan) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi (film, game, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Mekanisme aplikasi (film, game, iklan) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (film, game, iklan) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game, iklan) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian aplikasi (film, game, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi (film, game, iklan)</li>
    <li>Pokok kegagalan model aplikasi (film pada subbab ini</li>
    <li>Pokok game pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (film, game, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan aplikasi (film, game, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian aplikasi (film, game, iklan). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (film tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (film dalam aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (film, game, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (film dalam aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (film, game, iklan) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (film, game, iklan) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (film, game, iklan) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (film dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi (film, game, iklan), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (film yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (film, game, iklan) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi (film, game, iklan) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi (film, game, iklan)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (film, game, iklan) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar aplikasi (film, game, iklan)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini; Mekanisme aplikasi (film, game, iklan) langkah demi langkah; Penerapan aplikasi (film, game, iklan) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi (film, game, iklan). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (film, game, iklan) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (film, game, iklan). Ruang subbab berikutnya ("Mekanisme aplikasi (film, game, iklan) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (film, game, iklan) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi (film, game, iklan). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (film, game, iklan) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (film, game, iklan) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (film, game, iklan) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game, iklan). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (film — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (film, game, iklan) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (film, game, iklan) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (film, game, iklan) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (film, game, iklan) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (motion capture merekam gerak aktor nyata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (film, game, iklan) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (film, game, iklan) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (aplikasi (film; game; iklan)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (film, game, iklan) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (film, game, iklan) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (film, game, iklan) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (film, game, iklan) diambil kasus yang memuat aplikasi (film, lalu aplikasi (film, game, iklan) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (film dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (film, game, iklan) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (film, game, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (film, game, iklan) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (film, game, iklan) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (film, game, iklan) dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (film, game, iklan), kekeliruan khas pembaca adalah tertukar antara aplikasi (film dan game, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game, iklan). Pada akhir subbab, pembaca sanggup membedakan aplikasi (film dari game dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (film, game, iklan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (film; game; iklan) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (film, game, iklan), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (film, game, iklan). Ruang subbab sebelumnya ("Penerapan aplikasi (film, game, iklan) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (film, game, iklan) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (film, game, iklan)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (film, game, iklan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (film, game, iklan) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (film, game, iklan). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (film dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (film dalam pertanyaan terbuka seputar aplikasi (film, game, iklan)</li>
    <li>Pokok game pada subbab ini</li>
    <li>Pokok iklan) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (film, game, iklan), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — aplikasi (film; game; iklan) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (film, game, iklan). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (film, game, iklan).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (film, game, iklan), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (film, game, iklan) yang memuat aplikasi (film: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada aplikasi (film, game, iklan) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (film diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (film, game, iklan), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (film, game, iklan) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (film, game, iklan)" sebagai bekal masuk; tanpa bekal itu, aplikasi (film, game, iklan) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi (film, game, iklan) untuk dipakai pada bab berikutnya, "Pendalaman: particle system". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pendalaman: particle system</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian particle system dan kedudukannya dalam bab ini; Mekanisme particle system langkah demi langkah; Penerapan particle system pada kasus nyata; Salah tafsir yang lazim mengenai particle system. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: particle system sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian particle system dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian pendalaman: particle system. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok particle system tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian particle system dalam pendalaman: particle system</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: particle system. Ruang subbab berikutnya ("Mekanisme particle system langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, particle system meletakkan bekal bagi seluruh rangkaian pendalaman: particle system. Ke depan, hasilnya diteruskan ke "Mekanisme particle system langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: particle system dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme particle system langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian pendalaman: particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme particle system langkah demi langkah dalam pendalaman: particle system</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (particle system) diurai lebih dulu, sebab kekeliruan pada pendalaman: particle system umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: particle system. Ruang subbab sebelumnya ("Pengertian particle system dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan particle system pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian particle system dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan particle system pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: particle system dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada particle system, kekeliruan khas pembaca adalah tertukar antara particle system dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan particle system pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian pendalaman: particle system. Pada akhir subbab, pembaca sanggup membedakan particle system dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: particle system.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan particle system pada kasus nyata dalam pendalaman: particle system</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah particle system, dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (particle system) diurai lebih dulu, sebab kekeliruan pada pendalaman: particle system umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks particle system.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada particle system, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: particle system yang memuat particle system: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada particle system baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada particle system diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada particle system, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme particle system langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme particle system langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada particle system ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dua belas prinsip animasi membuat gerak meyakinkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian pendalaman: particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai particle system dalam pendalaman: particle system</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — particle system — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: particle system. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: particle system. Ruang subbab sebelumnya ("Penerapan particle system pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan particle system pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: particle system dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada particle system, kekeliruan khas pembaca adalah tertukar antara particle system dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian pendalaman: particle system. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil particle system dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang particle system dalam pendalaman: particle system</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai particle system") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: particle system dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian pendalaman: particle system. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok particle system tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan particle system dalam pendalaman: particle system</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: particle system. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: particle system untuk dipakai pada bab berikutnya, "Studi kasus: fluid: SPH) pada sistem nyata". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: particle system dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada particle system, kekeliruan khas pembaca adalah tertukar antara particle system dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus: fluid: SPH) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui mekanisme fluid: SPH) langkah demi langkah; Bukti, data, dan contoh pendukung fluid: SPH); Batas keabsahan dan kegagalan model fluid: SPH); Pertanyaan terbuka terkait fluid: SPH). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: fluid: SPH) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme fluid: SPH) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian studi kasus: fluid: SPH) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fluid: SPH) langkah demi langkah dalam studi kasus: fluid: SPH) pada sistem nyata</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: fluid: SPH) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: fluid: SPH) pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluid: SPH) meletakkan bekal bagi seluruh rangkaian studi kasus: fluid: SPH) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fluid: SPH) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: fluid: SPH) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian studi kasus: fluid: SPH) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluid: SPH) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: fluid: SPH) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fluid: SPH) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: fluid: SPH) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: fluid: SPH) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme fluid: SPH) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme fluid: SPH) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian studi kasus: fluid: SPH) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluid: SPH) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: fluid: SPH) pada sistem nyata</li>
    <li>Pokok kegagalan model fluid: SPH) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: fluid: SPH) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: fluid: SPH) pada sistem nyata yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: fluid: SPH) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fluid: SPH)") dan subbab berikutnya ("Pertanyaan terbuka terkait fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian studi kasus: fluid: SPH) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluid: SPH) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fluid: SPH) dalam studi kasus: fluid: SPH) pada sistem nyata</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: fluid: SPH) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: fluid: SPH) pada sistem nyata yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: fluid: SPH) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fluid: SPH)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian studi kasus: fluid: SPH) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fluid: SPH) dalam studi kasus: fluid: SPH) pada sistem nyata</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (fluid: SPH)) diurai lebih dulu, sebab kekeliruan pada studi kasus: fluid: SPH) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: fluid: SPH) pada sistem nyata yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: fluid: SPH) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: fluid: SPH) pada sistem nyata untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada particle system". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fluid: SPH) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada particle system</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui bukti, data, dan contoh pendukung particle system; Salah tafsir yang lazim mengenai particle system; Pertanyaan terbuka terkait particle system; Teknik pengukuran yang terkait dengan particle system. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada particle system sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada particle system. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok particle system tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada particle system</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung particle system pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah particle system, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks particle system.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada particle system, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada particle system yang memuat particle system: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada particle system baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada particle system diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada particle system, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada particle system. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, particle system meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada particle system. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada particle system. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok particle system tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai particle system dalam parameter penentu dan sensitivitasnya pada particle system</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti particle system sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — particle system — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada particle system. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur particle system diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi particle system pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus particle system dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada particle system, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data particle system yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang particle system dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada particle system. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung particle system") dan subbab berikutnya ("Pertanyaan terbuka terkait particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil particle system sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada particle system rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada particle system. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada particle system. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil particle system dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait particle system dalam parameter penentu dan sensitivitasnya pada particle system</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti particle system sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (particle system) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada particle system umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur particle system diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi particle system pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus particle system dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada particle system, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data particle system yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang particle system dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada particle system. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai particle system") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil particle system sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada particle system. Pada akhir subbab, pembaca sanggup membedakan particle system dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada particle system.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan particle system dalam parameter penentu dan sensitivitasnya pada particle system</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah particle system, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (particle system) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada particle system umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks particle system.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada particle system, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada particle system yang memuat particle system: diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada particle system baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada particle system diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada particle system, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada particle system. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait particle system") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada particle system ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (graph editor menyetel kurva interpolasi antar bingkai); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam particle system dalam parameter penentu dan sensitivitasnya pada particle system</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Unsur istilah yang menyusunnya (particle system) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada particle system umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada particle system. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada particle system untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi industri". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada particle system dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Mekanisme di balik aplikasi industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi industri; Bukti, data, dan contoh pendukung aplikasi industri; Batas keabsahan dan kegagalan model aplikasi industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian mekanisme di balik aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi industri dalam mekanisme di balik aplikasi industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi industri. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi industri. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian mekanisme di balik aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik aplikasi industri</li>
    <li>Pokok hubungan dasar aplikasi industri pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi industri. Ruang subbab sebelumnya ("Pengertian aplikasi industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian mekanisme di balik aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi industri pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian mekanisme di balik aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik aplikasi industri</li>
    <li>Pokok kegagalan model aplikasi industri pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi industri") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian mekanisme di balik aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi industri dalam mekanisme di balik aplikasi industri</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — aplikasi industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (graph editor menyetel kurva interpolasi antar bingkai); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian mekanisme di balik aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi industri dalam mekanisme di balik aplikasi industri</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem skinning mengikat mesh ke rig lewat bobot verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian mekanisme di balik aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi industri dalam mekanisme di balik aplikasi industri</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi industri untuk dipakai pada bab berikutnya, "Fluid: SPH)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Fluid: SPH)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian fluid: SPH) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung fluid: SPH); Penerapan fluid: SPH) pada kasus nyata; Batas keabsahan dan kegagalan model fluid: SPH). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fluid: SPH) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fluid: SPH) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian fluid: SPH). Pada akhir subbab, pembaca sanggup membedakan fluid: SPH) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam fluid: SPH).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fluid: SPH) dalam fluid: SPH)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluid: SPH) dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluid: SPH) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluid: SPH) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fluid: SPH) diambil kasus yang memuat fluid: SPH), lalu fluid: SPH) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluid: SPH) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluid: SPH) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fluid: SPH). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluid: SPH) meletakkan bekal bagi seluruh rangkaian fluid: SPH). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan fluid: SPH) dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian fluid: SPH). Pada akhir subbab, pembaca sanggup membedakan fluid: SPH) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam fluid: SPH).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam fluid: SPH)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fluid: SPH) pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fluid: SPH) yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian fluid: SPH) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan fluid: SPH) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fluid: SPH) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fluid: SPH) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan fluid: SPH) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian fluid: SPH). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluid: SPH) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fluid: SPH) pada kasus nyata dalam fluid: SPH)</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fluid: SPH). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fluid: SPH)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fluid: SPH) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam fluid: SPH). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pemetaan UV menentukan letak tekstur pada model, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian fluid: SPH). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam fluid: SPH)</li>
    <li>Pokok kegagalan model fluid: SPH) pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (fluid: SPH)) diurai lebih dulu, sebab kekeliruan pada fluid: SPH) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fluid: SPH) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fluid: SPH) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian fluid: SPH). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fluid: SPH) dalam fluid: SPH)</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluid: SPH) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (fluid: SPH)) diurai lebih dulu, sebab kekeliruan pada fluid: SPH) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluid: SPH) bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluid: SPH) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi fluid: SPH) diambil kasus yang memuat fluid: SPH), lalu fluid: SPH) dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluid: SPH) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluid: SPH) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fluid: SPH)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan fluid: SPH) dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fluid: SPH), kekeliruan khas pembaca adalah tertukar antara fluid: SPH) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian fluid: SPH). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fluid: SPH) dalam fluid: SPH)</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fluid: SPH). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fluid: SPH). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fluid: SPH) untuk dipakai pada bab berikutnya, "Mekanisme di balik particle system". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Mekanisme di balik particle system</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian particle system dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung particle system; Penerapan particle system pada kasus nyata; Sejarah singkat pemahaman tentang particle system. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik particle system sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian particle system dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian mekanisme di balik particle system. Pada akhir subbab, pembaca sanggup membedakan particle system dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik particle system.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian particle system dalam mekanisme di balik particle system</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah particle system, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — particle system — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik particle system. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks particle system.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada particle system, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik particle system yang memuat particle system: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada particle system baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada particle system diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada particle system, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik particle system. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, particle system meletakkan bekal bagi seluruh rangkaian mekanisme di balik particle system. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian mekanisme di balik particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik particle system</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung particle system pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah particle system, dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — particle system — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik particle system. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks particle system.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada particle system, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik particle system yang memuat particle system: diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada particle system baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada particle system diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada particle system, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik particle system. Ruang subbab sebelumnya ("Pengertian particle system dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan particle system pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian particle system dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan particle system pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pemetaan UV menentukan letak tekstur pada model dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan particle system pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian mekanisme di balik particle system. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok particle system tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan particle system pada kasus nyata dalam mekanisme di balik particle system</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (particle system) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik particle system umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung particle system") dan subbab berikutnya ("Sejarah singkat pemahaman tentang particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik particle system dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada particle system, kekeliruan khas pembaca adalah tertukar antara particle system dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian mekanisme di balik particle system. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil particle system dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang particle system dalam mekanisme di balik particle system</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti particle system sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur particle system diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi particle system pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus particle system dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada particle system, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data particle system yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang particle system dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan particle system pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan particle system pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil particle system sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian mekanisme di balik particle system. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai particle system — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan particle system dalam mekanisme di balik particle system</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti particle system sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — particle system — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik particle system. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur particle system diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi particle system pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus particle system dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada particle system, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data particle system yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang particle system dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik particle system dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang particle system") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil particle system sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada particle system rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik particle system. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tweening menginterpolasi gerak antar keyframe, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian mekanisme di balik particle system. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil particle system dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam particle system dalam mekanisme di balik particle system</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti particle system sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur particle system diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi particle system pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus particle system dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada particle system, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data particle system yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang particle system dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik particle system. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan particle system") dan subbab berikutnya ("Sintesis sementara mengenai particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai particle system", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil particle system sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai particle system</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan particle system secara tepat dalam rangkaian mekanisme di balik particle system. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok particle system tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai particle system dalam mekanisme di balik particle system</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: particle system dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — particle system — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik particle system, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada particle system bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal particle system dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik particle system diambil kasus yang memuat particle system, lalu particle system dikerjakan mengikuti pakem skinning mengikat mesh ke rig lewat bobot verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data particle system dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga particle system harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik particle system. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam particle system") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam particle system" sebagai bekal masuk; tanpa bekal itu, particle system kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik particle system untuk dipakai pada bab berikutnya, "Pendalaman: fluid: SPH)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik particle system dengan pakem tweening menginterpolasi gerak antar keyframe; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: fluid: SPH)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian fluid: SPH) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fluid: SPH); Penerapan fluid: SPH) pada kasus nyata; Salah tafsir yang lazim mengenai fluid: SPH). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: fluid: SPH) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fluid: SPH) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian pendalaman: fluid: SPH). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluid: SPH) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fluid: SPH) dalam pendalaman: fluid: SPH)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: fluid: SPH) yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem tweening menginterpolasi gerak antar keyframe diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluid: SPH) meletakkan bekal bagi seluruh rangkaian pendalaman: fluid: SPH). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian pendalaman: fluid: SPH). Pada akhir subbab, pembaca sanggup membedakan fluid: SPH) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: fluid: SPH).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: fluid: SPH)</li>
    <li>Pokok hubungan dasar fluid: SPH) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluid: SPH) dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (fluid: SPH)) diurai lebih dulu, sebab kekeliruan pada pendalaman: fluid: SPH) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluid: SPH) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluid: SPH) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: fluid: SPH) diambil kasus yang memuat fluid: SPH), lalu fluid: SPH) dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluid: SPH) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluid: SPH) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: fluid: SPH). Ruang subbab sebelumnya ("Pengertian fluid: SPH) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan fluid: SPH) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fluid: SPH) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fluid: SPH) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: fluid: SPH) dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fluid: SPH), kekeliruan khas pembaca adalah tertukar antara fluid: SPH) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan fluid: SPH) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian pendalaman: fluid: SPH). Pada akhir subbab, pembaca sanggup membedakan fluid: SPH) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: fluid: SPH).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fluid: SPH) pada kasus nyata dalam pendalaman: fluid: SPH)</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (fluid: SPH)) diurai lebih dulu, sebab kekeliruan pada pendalaman: fluid: SPH) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem dua belas prinsip animasi membuat gerak meyakinkan pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: fluid: SPH). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fluid: SPH)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fluid: SPH) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: fluid: SPH). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem motion capture merekam gerak aktor nyata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian pendalaman: fluid: SPH). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluid: SPH) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fluid: SPH) dalam pendalaman: fluid: SPH)</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem skinning mengikat mesh ke rig lewat bobot verteks pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: fluid: SPH). Ruang subbab sebelumnya ("Penerapan fluid: SPH) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fluid: SPH) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fluid: SPH) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: fluid: SPH). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem motion capture merekam gerak aktor nyata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian pendalaman: fluid: SPH). Pada akhir subbab, pembaca sanggup membedakan fluid: SPH) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: fluid: SPH).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fluid: SPH) dalam pendalaman: fluid: SPH)</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: fluid: SPH). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: fluid: SPH). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fluid: SPH)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian pendalaman: fluid: SPH). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluid: SPH) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fluid: SPH) dalam pendalaman: fluid: SPH)</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: fluid: SPH). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fluid: SPH)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem tweening menginterpolasi gerak antar keyframe; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian pendalaman: fluid: SPH). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluid: SPH) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fluid: SPH) dalam pendalaman: fluid: SPH)</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: fluid: SPH). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: fluid: SPH). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: fluid: SPH) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi industri". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fluid: SPH) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: fluid: SPH). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Parameter penentu dan sensitivitasnya pada aplikasi industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian aplikasi industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi industri; Bukti, data, dan contoh pendukung aplikasi industri; Pertanyaan terbuka terkait aplikasi industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi industri dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi industri dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi industri bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi industri diambil kasus yang memuat aplikasi industri, lalu aplikasi industri dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi industri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi industri meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi industri dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi industri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Pokok hubungan dasar aplikasi industri pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: motion capture merekam gerak aktor nyata. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem motion capture merekam gerak aktor nyata, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi industri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi industri pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi industri, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi industri yang memuat aplikasi industri: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada aplikasi industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi industri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi industri") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi industri dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi industri secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi industri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi industri dalam parameter penentu dan sensitivitasnya pada aplikasi industri</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi industri sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (aplikasi industri) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi industri diringkas oleh pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi industri dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada aplikasi industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi industri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi industri. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi industri" sebagai bekal masuk; tanpa bekal itu, aplikasi industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi industri untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi industri sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian simulasi (cloth, hair, rigid body, soft body dan kedudukannya dalam bab ini; Penerapan simulasi (cloth, hair, rigid body, soft body pada kasus nyata; Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body; Pertanyaan terbuka terkait simulasi (cloth, hair, rigid body, soft body. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian simulasi (cloth, hair, rigid body, soft body dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simulasi (cloth tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian simulasi (cloth dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi (cloth, hair, rigid body, soft body sebagaimana dirumuskan pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — simulasi (cloth; hair; rigid body — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi (cloth, hair, rigid body, soft body diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi (cloth, hair, rigid body, soft body pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi (cloth dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada simulasi (cloth, hair, rigid body, soft body, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi (cloth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi (cloth, hair, rigid body, soft body dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Ruang subbab berikutnya ("Penerapan simulasi (cloth, hair, rigid body, soft body pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simulasi (cloth, hair, rigid body, soft body meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Ke depan, hasilnya diteruskan ke "Penerapan simulasi (cloth, hair, rigid body, soft body pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pemetaan UV menentukan letak tekstur pada model; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi (cloth, hair, rigid body, soft body sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan simulasi (cloth, hair, rigid body, soft body pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi (cloth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan simulasi (cloth dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi (cloth, hair, rigid body, soft body sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — simulasi (cloth; hair; rigid body — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi (cloth, hair, rigid body, soft body diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi (cloth, hair, rigid body, soft body pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi (cloth dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada simulasi (cloth, hair, rigid body, soft body, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi (cloth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi (cloth, hair, rigid body, soft body dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian simulasi (cloth, hair, rigid body, soft body dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian simulasi (cloth, hair, rigid body, soft body dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi (cloth, hair, rigid body, soft body sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada simulasi (cloth, hair, rigid body, soft body rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dua belas prinsip animasi membuat gerak meyakinkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi (cloth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai simulasi (cloth dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simulasi (cloth, hair, rigid body, soft body, dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — simulasi (cloth; hair; rigid body — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simulasi (cloth, hair, rigid body, soft body.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simulasi (cloth, hair, rigid body, soft body, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body yang memuat simulasi (cloth: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada simulasi (cloth, hair, rigid body, soft body baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simulasi (cloth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simulasi (cloth, hair, rigid body, soft body, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Ruang subbab sebelumnya ("Penerapan simulasi (cloth, hair, rigid body, soft body pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan simulasi (cloth, hair, rigid body, soft body pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait simulasi (cloth, hair, rigid body, soft body", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simulasi (cloth, hair, rigid body, soft body ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dua belas prinsip animasi membuat gerak meyakinkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait simulasi (cloth, hair, rigid body, soft body</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simulasi (cloth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait simulasi (cloth dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simulasi (cloth, hair, rigid body, soft body, dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (simulasi (cloth; hair; rigid body) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simulasi (cloth, hair, rigid body, soft body.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simulasi (cloth, hair, rigid body, soft body, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body yang memuat simulasi (cloth: diketahui dan ditanyakan ditulis lebih dulu, pakem motion capture merekam gerak aktor nyata diterapkan pada simulasi (cloth, hair, rigid body, soft body baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simulasi (cloth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simulasi (cloth, hair, rigid body, soft body, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body") dan subbab berikutnya ("Sejarah singkat pemahaman tentang simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang simulasi (cloth, hair, rigid body, soft body", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang simulasi (cloth, hair, rigid body, soft body</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simulasi (cloth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang simulasi (cloth dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi (cloth, hair, rigid body, soft body sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — simulasi (cloth; hair; rigid body — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi (cloth, hair, rigid body, soft body diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi (cloth, hair, rigid body, soft body pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi (cloth dari awal sampai akhir: rumusan soal, penerapan pakem tweening menginterpolasi gerak antar keyframe pada simulasi (cloth, hair, rigid body, soft body, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi (cloth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi (cloth, hair, rigid body, soft body dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait simulasi (cloth, hair, rigid body, soft body" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar simulasi (cloth, hair, rigid body, soft body untuk dipakai pada bab berikutnya, "Pendalaman: simulasi (cloth, hair, rigid body, soft body". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem graph editor menyetel kurva interpolasi antar bingkai; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi (cloth, hair, rigid body, soft body sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pendalaman: simulasi (cloth, hair, rigid body, soft body</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian simulasi (cloth, hair, rigid body, soft body dan kedudukannya dalam bab ini; Mekanisme simulasi (cloth, hair, rigid body, soft body langkah demi langkah; Bukti, data, dan contoh pendukung simulasi (cloth, hair, rigid body, soft body; Batas keabsahan dan kegagalan model simulasi (cloth, hair, rigid body, soft body. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: simulasi (cloth, hair, rigid body, soft body sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian simulasi (cloth, hair, rigid body, soft body dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pendalaman: simulasi (cloth, hair, rigid body, soft body. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi (cloth — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian simulasi (cloth dalam pendalaman: simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi (cloth, hair, rigid body, soft body sebagaimana dirumuskan pakem kelompok Animasi 3D: graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — simulasi (cloth; hair; rigid body — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: simulasi (cloth, hair, rigid body, soft body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi (cloth, hair, rigid body, soft body diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi (cloth, hair, rigid body, soft body pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi (cloth dari awal sampai akhir: rumusan soal, penerapan pakem pemetaan UV menentukan letak tekstur pada model pada simulasi (cloth, hair, rigid body, soft body, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi (cloth yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi (cloth, hair, rigid body, soft body dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: simulasi (cloth, hair, rigid body, soft body. Ruang subbab berikutnya ("Mekanisme simulasi (cloth, hair, rigid body, soft body langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simulasi (cloth, hair, rigid body, soft body meletakkan bekal bagi seluruh rangkaian pendalaman: simulasi (cloth, hair, rigid body, soft body. Ke depan, hasilnya diteruskan ke "Mekanisme simulasi (cloth, hair, rigid body, soft body langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi (cloth, hair, rigid body, soft body sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme simulasi (cloth, hair, rigid body, soft body langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pendalaman: simulasi (cloth, hair, rigid body, soft body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simulasi (cloth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme simulasi (cloth dalam pendalaman: simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simulasi (cloth, hair, rigid body, soft body dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Pembaca dikenalkan pada kosakata pokoknya — simulasi (cloth; hair; rigid body — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: simulasi (cloth, hair, rigid body, soft body, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simulasi (cloth, hair, rigid body, soft body bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simulasi (cloth, hair, rigid body, soft body dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: simulasi (cloth, hair, rigid body, soft body diambil kasus yang memuat simulasi (cloth, lalu simulasi (cloth, hair, rigid body, soft body dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simulasi (cloth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simulasi (cloth, hair, rigid body, soft body harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: simulasi (cloth, hair, rigid body, soft body dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian simulasi (cloth, hair, rigid body, soft body dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian simulasi (cloth, hair, rigid body, soft body dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung simulasi (cloth, hair, rigid body, soft body", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: simulasi (cloth, hair, rigid body, soft body dengan pakem skinning mengikat mesh ke rig lewat bobot verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simulasi (cloth, hair, rigid body, soft body, kekeliruan khas pembaca adalah tertukar antara simulasi (cloth dan hair, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung simulasi (cloth, hair, rigid body, soft body</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pendalaman: simulasi (cloth, hair, rigid body, soft body. Pada akhir subbab, pembaca sanggup membedakan simulasi (cloth dari hair dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: simulasi (cloth, hair, rigid body, soft body.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simulasi (cloth pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simulasi (cloth, hair, rigid body, soft body dipahami mengikuti pakem kelompok Animasi 3D — skinning mengikat mesh ke rig lewat bobot verteks. Istilah penyusunnya — simulasi (cloth; hair; rigid body — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: simulasi (cloth, hair, rigid body, soft body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simulasi (cloth, hair, rigid body, soft body bertumpu pada pakem kelompok ini: pemetaan UV menentukan letak tekstur pada model. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simulasi (cloth, hair, rigid body, soft body dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: simulasi (cloth, hair, rigid body, soft body diambil kasus yang memuat simulasi (cloth, lalu simulasi (cloth, hair, rigid body, soft body dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simulasi (cloth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simulasi (cloth, hair, rigid body, soft body harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: simulasi (cloth, hair, rigid body, soft body. Ruang subbab sebelumnya ("Mekanisme simulasi (cloth, hair, rigid body, soft body langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme simulasi (cloth, hair, rigid body, soft body langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model simulasi (cloth, hair, rigid body, soft body", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: simulasi (cloth, hair, rigid body, soft body dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model simulasi (cloth, hair, rigid body, soft body</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pendalaman: simulasi (cloth, hair, rigid body, soft body. Pada akhir subbab, pembaca sanggup membedakan simulasi (cloth dari hair dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: simulasi (cloth, hair, rigid body, soft body.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok kegagalan model simulasi (cloth pada subbab ini</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simulasi (cloth, hair, rigid body, soft body dipahami mengikuti pakem kelompok Animasi 3D — motion capture merekam gerak aktor nyata. Unsur istilah yang menyusunnya (simulasi (cloth; hair; rigid body) diurai lebih dulu, sebab kekeliruan pada pendalaman: simulasi (cloth, hair, rigid body, soft body umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simulasi (cloth, hair, rigid body, soft body bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simulasi (cloth, hair, rigid body, soft body dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: simulasi (cloth, hair, rigid body, soft body diambil kasus yang memuat simulasi (cloth, lalu simulasi (cloth, hair, rigid body, soft body dikerjakan mengikuti pakem dua belas prinsip animasi membuat gerak meyakinkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simulasi (cloth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simulasi (cloth, hair, rigid body, soft body harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: simulasi (cloth, hair, rigid body, soft body dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simulasi (cloth, hair, rigid body, soft body") dan subbab berikutnya ("Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung simulasi (cloth, hair, rigid body, soft body" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: simulasi (cloth, hair, rigid body, soft body dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pendalaman: simulasi (cloth, hair, rigid body, soft body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simulasi (cloth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai simulasi (cloth dalam pendalaman: simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: simulasi (cloth, hair, rigid body, soft body dipahami mengikuti pakem kelompok Animasi 3D — graph editor menyetel kurva interpolasi antar bingkai. Istilah penyusunnya — simulasi (cloth; hair; rigid body — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: simulasi (cloth, hair, rigid body, soft body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada simulasi (cloth, hair, rigid body, soft body bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal simulasi (cloth, hair, rigid body, soft body dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: simulasi (cloth, hair, rigid body, soft body diambil kasus yang memuat simulasi (cloth, lalu simulasi (cloth, hair, rigid body, soft body dikerjakan mengikuti pakem tweening menginterpolasi gerak antar keyframe sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data simulasi (cloth dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga simulasi (cloth, hair, rigid body, soft body harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: simulasi (cloth, hair, rigid body, soft body dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simulasi (cloth, hair, rigid body, soft body") dan subbab berikutnya ("Sintesis sementara mengenai simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model simulasi (cloth, hair, rigid body, soft body" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai simulasi (cloth, hair, rigid body, soft body", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: simulasi (cloth, hair, rigid body, soft body dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada simulasi (cloth, hair, rigid body, soft body, kekeliruan khas pembaca adalah tertukar antara simulasi (cloth dan hair, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai simulasi (cloth, hair, rigid body, soft body</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi (cloth, hair, rigid body, soft body secara tepat dalam rangkaian pendalaman: simulasi (cloth, hair, rigid body, soft body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simulasi (cloth dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai simulasi (cloth dalam pendalaman: simulasi (cloth, hair, rigid body, soft body</li>
    <li>Pokok hair pada subbab ini</li>
    <li>Pokok rigid body pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simulasi (cloth, hair, rigid body, soft body, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Unsur istilah yang menyusunnya (simulasi (cloth; hair; rigid body) diurai lebih dulu, sebab kekeliruan pada pendalaman: simulasi (cloth, hair, rigid body, soft body umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simulasi (cloth, hair, rigid body, soft body.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simulasi (cloth, hair, rigid body, soft body, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: simulasi (cloth, hair, rigid body, soft body yang memuat simulasi (cloth: diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada simulasi (cloth, hair, rigid body, soft body baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simulasi (cloth diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simulasi (cloth, hair, rigid body, soft body, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: simulasi (cloth, hair, rigid body, soft body. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai simulasi (cloth, hair, rigid body, soft body" sebagai bekal masuk; tanpa bekal itu, simulasi (cloth, hair, rigid body, soft body kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: simulasi (cloth, hair, rigid body, soft body untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami fluid: SPH)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Perbandingan pendekatan dalam memahami fluid: SPH)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian fluid: SPH) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fluid: SPH); Mekanisme fluid: SPH) langkah demi langkah; Bukti, data, dan contoh pendukung fluid: SPH). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami fluid: SPH) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fluid: SPH) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fluid: SPH). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fluid: SPH) dalam perbandingan pendekatan dalam memahami fluid: SPH)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fluid: SPH) yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fluid: SPH). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluid: SPH) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami fluid: SPH). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fluid: SPH). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami fluid: SPH)</li>
    <li>Pokok hubungan dasar fluid: SPH) pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fluid: SPH) yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami fluid: SPH). Ruang subbab sebelumnya ("Pengertian fluid: SPH) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme fluid: SPH) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fluid: SPH) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme fluid: SPH) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem tweening menginterpolasi gerak antar keyframe dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fluid: SPH) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (graph editor menyetel kurva interpolasi antar bingkai); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme fluid: SPH) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fluid: SPH). Pada akhir subbab, pembaca sanggup membedakan fluid: SPH) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami fluid: SPH).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fluid: SPH) langkah demi langkah dalam perbandingan pendekatan dalam memahami fluid: SPH)</li>
    <li>Kerangka: skinning mengikat mesh ke rig lewat bobot verteks; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fluid: SPH) yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem graph editor menyetel kurva interpolasi antar bingkai diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami fluid: SPH). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fluid: SPH)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem motion capture merekam gerak aktor nyata dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fluid: SPH) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (skinning mengikat mesh ke rig lewat bobot verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fluid: SPH). Pada akhir subbab, pembaca sanggup membedakan fluid: SPH) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami fluid: SPH).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami fluid: SPH)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fluid: SPH) pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluid: SPH) dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami fluid: SPH). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluid: SPH) bertumpu pada pakem kelompok ini: graph editor menyetel kurva interpolasi antar bingkai. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluid: SPH) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami fluid: SPH) diambil kasus yang memuat fluid: SPH), lalu fluid: SPH) dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluid: SPH) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluid: SPH) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme fluid: SPH) langkah demi langkah") dan subbab berikutnya ("Penerapan fluid: SPH) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme fluid: SPH) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fluid: SPH) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami fluid: SPH) dengan pakem dua belas prinsip animasi membuat gerak meyakinkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan fluid: SPH) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fluid: SPH). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fluid: SPH) pada kasus nyata dalam perbandingan pendekatan dalam memahami fluid: SPH)</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (fluid: SPH)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami fluid: SPH) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami fluid: SPH) yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fluid: SPH). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fluid: SPH)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fluid: SPH) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (motion capture merekam gerak aktor nyata); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fluid: SPH). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluid: SPH) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fluid: SPH) dalam perbandingan pendekatan dalam memahami fluid: SPH)</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluid: SPH) dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami fluid: SPH). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluid: SPH) bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluid: SPH) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami fluid: SPH) diambil kasus yang memuat fluid: SPH), lalu fluid: SPH) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluid: SPH) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluid: SPH) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami fluid: SPH). Ruang subbab sebelumnya ("Penerapan fluid: SPH) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fluid: SPH) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami fluid: SPH) dengan pakem pemetaan UV menentukan letak tekstur pada model; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami fluid: SPH). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluid: SPH) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fluid: SPH) dalam perbandingan pendekatan dalam memahami fluid: SPH)</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami fluid: SPH) untuk dipakai pada bab berikutnya, "Mekanisme di balik fluid: SPH)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Mekanisme di balik fluid: SPH)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian fluid: SPH) dan kedudukannya dalam bab ini; Penerapan fluid: SPH) pada kasus nyata; Pertanyaan terbuka terkait fluid: SPH); Sejarah singkat pemahaman tentang fluid: SPH). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik fluid: SPH) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fluid: SPH) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian mekanisme di balik fluid: SPH). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluid: SPH) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fluid: SPH) dalam mekanisme di balik fluid: SPH)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluid: SPH) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Unsur istilah yang menyusunnya (fluid: SPH)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik fluid: SPH) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluid: SPH) bertumpu pada pakem kelompok ini: skinning mengikat mesh ke rig lewat bobot verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluid: SPH) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fluid: SPH) diambil kasus yang memuat fluid: SPH), lalu fluid: SPH) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluid: SPH) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluid: SPH) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan fluid: SPH) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fluid: SPH) meletakkan bekal bagi seluruh rangkaian mekanisme di balik fluid: SPH). Ke depan, hasilnya diteruskan ke "Penerapan fluid: SPH) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik fluid: SPH) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan fluid: SPH) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian mekanisme di balik fluid: SPH). Pada akhir subbab, pembaca sanggup membedakan fluid: SPH) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik fluid: SPH).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fluid: SPH) pada kasus nyata dalam mekanisme di balik fluid: SPH)</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: dua belas prinsip animasi membuat gerak meyakinkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluid: SPH) dipahami mengikuti pakem kelompok Animasi 3D — tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluid: SPH) bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluid: SPH) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fluid: SPH) diambil kasus yang memuat fluid: SPH), lalu fluid: SPH) dikerjakan mengikuti pakem graph editor menyetel kurva interpolasi antar bingkai sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluid: SPH) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluid: SPH) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fluid: SPH) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian fluid: SPH) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fluid: SPH) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik fluid: SPH) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fluid: SPH), kekeliruan khas pembaca adalah tertukar antara fluid: SPH) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian mekanisme di balik fluid: SPH). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fluid: SPH) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fluid: SPH) dalam mekanisme di balik fluid: SPH)</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fluid: SPH) yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem dua belas prinsip animasi membuat gerak meyakinkan diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik fluid: SPH). Ruang subbab sebelumnya ("Penerapan fluid: SPH) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fluid: SPH) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian mekanisme di balik fluid: SPH). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fluid: SPH) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fluid: SPH) dalam mekanisme di balik fluid: SPH)</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: skinning mengikat mesh ke rig lewat bobot verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fluid: SPH) dipahami mengikuti pakem kelompok Animasi 3D — dua belas prinsip animasi membuat gerak meyakinkan. Pembaca dikenalkan pada kosakata pokoknya — fluid: SPH) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fluid: SPH), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fluid: SPH) bertumpu pada pakem kelompok ini: tweening menginterpolasi gerak antar keyframe. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fluid: SPH) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fluid: SPH) diambil kasus yang memuat fluid: SPH), lalu fluid: SPH) dikerjakan mengikuti pakem pemetaan UV menentukan letak tekstur pada model sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fluid: SPH) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fluid: SPH) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fluid: SPH). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fluid: SPH)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik fluid: SPH) dengan pakem motion capture merekam gerak aktor nyata; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian mekanisme di balik fluid: SPH). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluid: SPH) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fluid: SPH) dalam mekanisme di balik fluid: SPH)</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fluid: SPH), dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik fluid: SPH). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fluid: SPH).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fluid: SPH), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fluid: SPH) yang memuat fluid: SPH): diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada fluid: SPH) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fluid: SPH) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fluid: SPH), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fluid: SPH). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fluid: SPH)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fluid: SPH)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fluid: SPH) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tweening menginterpolasi gerak antar keyframe); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fluid: SPH)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fluid: SPH) secara tepat dalam rangkaian mekanisme di balik fluid: SPH). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fluid: SPH) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fluid: SPH) dalam mekanisme di balik fluid: SPH)</li>
    <li>Kerangka: pemetaan UV menentukan letak tekstur pada model; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fluid: SPH) sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Istilah penyusunnya — fluid: SPH) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik fluid: SPH). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fluid: SPH) diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fluid: SPH) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fluid: SPH) dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada fluid: SPH), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fluid: SPH) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fluid: SPH) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fluid: SPH). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fluid: SPH)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fluid: SPH)" sebagai bekal masuk; tanpa bekal itu, fluid: SPH) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik fluid: SPH) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fluid: SPH) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi: Cloth, Hair, dan Rigid Body" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Animasi 3D). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: motion capture merekam gerak aktor nyata</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Animasi 3D: dua belas prinsip animasi membuat gerak meyakinkan. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: motion capture merekam gerak aktor nyata. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem graph editor menyetel kurva interpolasi antar bingkai dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: motion capture merekam gerak aktor nyata; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: graph editor menyetel kurva interpolasi antar bingkai. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem pemetaan UV menentukan letak tekstur pada model diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem skinning mengikat mesh ke rig lewat bobot verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: graph editor menyetel kurva interpolasi antar bingkai; kerangka kerja terkait: tweening menginterpolasi gerak antar keyframe</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Animasi 3D: motion capture merekam gerak aktor nyata. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pemetaan UV menentukan letak tekstur pada model. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem skinning mengikat mesh ke rig lewat bobot verteks diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem dua belas prinsip animasi membuat gerak meyakinkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pemetaan UV menentukan letak tekstur pada model); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; kerangka kerja terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Animasi 3D — pemetaan UV menentukan letak tekstur pada model. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: dua belas prinsip animasi membuat gerak meyakinkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem motion capture merekam gerak aktor nyata sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body dengan pakem graph editor menyetel kurva interpolasi antar bingkai; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tweening menginterpolasi gerak antar keyframe; dimensi hitung terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: skinning mengikat mesh ke rig lewat bobot verteks. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: tweening menginterpolasi gerak antar keyframe. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem dua belas prinsip animasi membuat gerak meyakinkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; dimensi hitung terkait: pemetaan UV menentukan letak tekstur pada model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: pemetaan UV menentukan letak tekstur pada model. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: skinning mengikat mesh ke rig lewat bobot verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem graph editor menyetel kurva interpolasi antar bingkai pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem motion capture merekam gerak aktor nyata; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: dua belas prinsip animasi membuat gerak meyakinkan; kerangka kerja terkait: graph editor menyetel kurva interpolasi antar bingkai</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Animasi 3D: tweening menginterpolasi gerak antar keyframe. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: dua belas prinsip animasi membuat gerak meyakinkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem motion capture merekam gerak aktor nyata pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: simulasi: Cloth, Hair, dan Rigid Body. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Animasi 3D. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem skinning mengikat mesh ke rig lewat bobot verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
