# INDEKS BUKU 02 — RANCANGAN EKSEKUTOR, **DISAHKAN AUDITOR 2026-10-17 (BERSYARAT)**

Dibuat: 2026-10-16 di branch Executor `arena/b937de1c-panduan-kerja-arena-agent`
Pemakai: Agent Eksekutor, `WORKSPACE_EXECUTOR/`
Status: **DISAHKAN AUDITOR 2026-10-17 (BERSYARAT)** — syarat T6-3 (i) dan (ii) terpenuhi terukur; lihat Bagian 7.

## 1. Sifat berkas ini dan penyimpangan yang wajib terbaca

Standar `PANDUAN_PEMBAGUNAN_BLUEPRINT.md` Bagian 8 huruf E alur ronde dua buku, baris 821,
menetapkan bahwa **Operator yang menetapkan judul buku** dan Eksekutor tidak menebak. Untuk
Buku 03 ketentuan itu dipenuhi lewat `INDEKS_B03_PENETAPAN_ULANG_2.md` keluaran Auditor.
Untuk Buku 02 **tidak ada indeks dari Auditor sama sekali**: indeks Buku 02 dahulu ditahan
menunggu tanda tangan Operator atas perkara Q2.

Pada ronde 11 (2026-10-16) Operator memutus melalui jawaban kustom:

> "Tetap Bangun. Nanti minta Auditor untuk mengauditnya secara 6 lensa."

Karena itu berkas ini adalah **rancangan struktur yang disusun Eksekutor sendiri atas
perintah tegas Operator**, dengan penyimpangan dari baris 821 yang dinyatakan terbuka di
sini dan bukan disembunyikan. Konsekuensinya:

1.  Struktur 22 bab dan 110 subbab di bawah **wajib dinilai ulang oleh Auditor pada Lensa 6
    (kesetiaan indeks dan struktur)**, karena tidak ada indeks pembanding yang sah.
2.  Bila Auditor menetapkan struktur lain, revisi dilakukan pada Buku 02 dan pada setiap
    buku yang merujuknya, sesuai preseden `INDEKS_B03_PENETAPAN_ULANG_2.md` Bagian 6
    angka 2: revisi dikerjakan pada buku yang MERUJUK, bukan dengan menghapus rujukan.
3.  Jumlah bab tidak dirancang bebas: `JUMLAH_BAB_36_BUKU.md` baris 12 menetapkan
    Buku 02 = **22 bab, 110 subbab, 1100 field**, dan rancangan ini mematuhi angka itu
    tepat. Baris yang sama menandai angka itu sebagai "PENETAPAN AUDITOR ... belum
    diverifikasi terhadap berkas"; verifikasi terhadap berkas inilah yang dikerjakan di sini.
4.  Judul buku **tidak** dirancang: judul diambil apa adanya dari baris `#` berkas target
    `Blueprint Buku 02.md` yang dipasang ronde 5 dari katalog `main`, yaitu
    "Fungsi dan Transformasi Grafik: Pergeseran, Skala, dan Komposisi", dan dari
    `PETA_KATALOG_CALCULUS.md` baris 62 dengan lingkup "representasi fungsi, pembacaan
    grafik, dan transformasi".

## 2. Delapan bab yang TERKUNCI oleh rujukan buku lain (bukan pilihan Eksekutor)

Buku 01 dan Buku 03 sudah ter-commit dan sudah merujuk nomor bab tertentu di Buku 02.
Nomor-nomor itu mengikat isi bab yang bersangkutan, sebab mengubahnya berarti membuat
rujukan yang salah. Bukti diambil dengan pemindaian regex `Buku 02 Bab (\d+)` atas
`calc_b1.json` dan `calc_b3.json` pada 2026-10-16.

| Bab Buku 02 | Topik yang diwajibkan | Sumber rujukan |
| --- | --- | --- |
| 1 | penafsiran pemetaan sebagai kurva bidang | B1 1A [Keterkaitan] |
| 2 | kalibrasi baca grafik | B1 12A [Keterkaitan] |
| 3 | pembacaan range langsung dari grafik | B1 11E [Keterkaitan] |
| 5 | fungsi sepotong, termasuk fungsi lantai sebagai aturan sepotong | B3 14E [Asumsi dan batas], B3 16D [Asumsi dan batas], B3 16D [Keterkaitan] |
| 6 | simetri grafik sebagai alat melukis kurva, dan pembacaan bentuk tangga pada grafik fungsi lantai | B1 14A [Keterkaitan], B3 14E [Keterkaitan] |
| 12 | komposisi fungsi, termasuk bentuk berulang sebagai komposisi yang diulang | B3 15A [Asumsi dan batas], B3 15A [Keterkaitan] |
| 13 | transformasi pencerminan, sifat `|x|` pada grafik, bentuk V dan titik sudut tajamnya | B1 1E, B1 14C, B1 14E, B1 18D [Keterkaitan] |
| 17 | pembacaan grafik osilasi | B3 6E [Asumsi dan batas], B3 Bab 17 [batas], B3 17A–17E [Keterkaitan] |

Bab 17 adalah kunci yang paling kuat: `BATAS` Bab 17 Buku 03 pada indeks Auditor
menyatakan "rujukan keluar yang dipakai hanyalah tautan ke Buku 02 Bab 17 untuk
pembacaan grafik osilasi", sehingga kelima subbab Bab 17 Buku 03 menunjuk ke sana.

Keempat belas bab lainnya (4, 7, 8, 9, 10, 11, 14, 15, 16, 18, 19, 20, 21, 22) adalah
rancangan bebas Eksekutor yang dibatasi oleh judul buku, lingkup katalog, dan kewajiban
tidak mengambil alih materi milik buku lain.

## 3. Batas wilayah yang dijaga agar tidak mengambil alih materi buku lain

Setiap baris `BATAS` pada blok di bawah mendelegasikan materi ke pemiliknya. Pemilik yang
dipakai hanya buku yang jumlahnya sudah ditetapkan `JUMLAH_BAB_36_BUKU.md`, dan nomor
babnya berada di dalam rentang buku tujuan: Buku 01 (24 bab), Buku 03 (17), Buku 04 (17),
Buku 06 (18). Materi yang sengaja **tidak** disentuh Buku 02:

* definisi formal fungsi, domain alami, uji garis vertikal, faktorisasi, pertidaksamaan,
  identitas trigonometri, fungsi invers, perilaku akar dan multiplisitas, penyusunan model
  dari kendala — seluruhnya milik Buku 01;
* limit, kekontinuan, klasifikasi diskontinuitas, teorema apit, bentuk berulang sebagai
  objek limit — seluruhnya milik Buku 03;
* turunan, kemiringan garis singgung, laju sesaat — milik Buku 04;
* kemonotonan, kecekungan, titik kritis, dan asimtot sebagai objek analisis — milik Buku 06.

## 4. Blok indeks (format mesin, satu baris per butir)

Blok ini dibaca oleh `bangun_spec_b02.py` dan formatnya disamakan persis dengan blok pada
`INDEKS_B03_PENETAPAN_ULANG_2.md` Bagian 2 supaya perkakas yang sama dapat dipakai.

=== MULAI INDEKS ===

JUDUL BUKU: Fungsi dan Transformasi Grafik: Pergeseran, Skala, dan Komposisi
META Fokus: Representasi sebuah fungsi sebagai kurva bidang, kalibrasi pembacaan grafik, lalu seluruh transformasi grafik yaitu pergeseran, skala, pencerminan, dan komposisi, beserta cara menyusun persamaan dari sebuah gambar
META Level: Dasar
META Posisi dalam seri: Kluster 1: Fondasi dan Kalkulus Diferensial, Buku 02 dari 36. Menjadi jembatan antara penguasaan fungsi pada Buku 01 dan penelaahan limit pada Buku 03, sekaligus penyediaan keterampilan baca grafik bagi Buku 04 sampai Buku 08.
META Prasyarat: Seluruh bab Buku 01, khususnya pemetaan fungsi beserta domain dan range pada Buku 01 Bab 11, relasi bukan fungsi pada Buku 01 Bab 12, operasi aljabar fungsi pada Buku 01 Bab 13, simetri genap ganjil periodik pada Buku 01 Bab 14, dan fungsi sepotong pada Buku 01 Bab 18.
META Jalur inti dan pengayaan: Bab 1 sampai Bab 22 merupakan jalur inti tanpa bab pengayaan terpisah. Subbab E setiap bab menggarap kasus batas yang ditentukan khusus untuk bab itu, bukan peran generik yang seragam antarbab.
META Tujuan buku: Menjadikan pembaca mampu membaca sebuah grafik dengan teliti, memindahkan bentuk grafik dasar melalui pergeseran, skala, dan pencerminan tanpa menggambar ulang titik demi titik, serta menyusun persamaan sebuah fungsi dari gambar yang diberikan kepadanya.
META Cakupan: Fungsi sebagai kurva bidang, kalibrasi sumbu dan satuan, pembacaan domain dan range dari gambar, empat representasi fungsi, aturan sepotong beserta grafiknya, simetri dan bentuk tangga, pergeseran tegak dan mendatar, skala tegak dan mendatar, gabungan transformasi beserta urutannya, komposisi dan pengulangannya, pencerminan dan nilai mutlak, transformasi gelombang, penyusunan persamaan dari gambar, operasi grafik titik demi titik, grafik berosilasi, penandaan lubang dan loncatan, sketsa gabungan, grafik sebagai alat periksa, pencocokan bentuk pada sebaran titik, dan sintesis penilaian sketsa
META Batas cakupan: Tidak dibahas di buku ini karena tuntas di tempat lain: definisi formal pemetaan dan uji garis vertikal di Buku 01 Bab 11 dan Buku 01 Bab 12; limit dan klasifikasi diskontinuitas di Buku 03 Bab 9 dan Buku 03 Bab 10; turunan serta kemiringan garis singgung di Buku 04 Bab 1; kemonotonan, kecekungan, dan asimtot sebagai objek analisis di Buku 06 Bab 3 sampai Buku 06 Bab 8
META Hasil belajar: Pembaca mampu membaca domain dan range langsung dari sebuah grafik; menggeser, menskala, dan mencerminkan grafik fungsi dasar tanpa menghitung titiknya satu per satu; menyusun persamaan sebuah fungsi dari gambarnya; menandai lubang dan loncatan dengan lambang yang benar; serta membaca grafik berosilasi dan menyatakan apa yang boleh dan tidak boleh disimpulkan darinya
META Pola evaluasi: Soal membaca domain, range, dan nilai fungsi dari grafik berskala; menggambar hasil sebuah transformasi gabungan beserta urutan penerapannya; menyusun persamaan dari sebuah gambar; menilai benar atau salahnya sebuah sketsa dengan alasan geometris; dan membaca grafik berosilasi untuk menyatakan ada tidaknya kecenderungan nilai
BAB 1
JUDUL: Fungsi sebagai kurva bidang: dari pemetaan ke grafik
FOKUS: Perpindahan sudut pandang dari pemetaan masukan ke keluaran menjadi sebuah himpunan titik pada bidang, sehingga sebuah fungsi dapat dibaca sebagai kurva dan bukan hanya sebagai aturan hitung
CAPAIAN: Pembaca dapat mengubah sebuah aturan fungsi menjadi himpunan titik, menjelaskan arti tiap titik pada kurva, dan menafsirkan bentuk kurva sebagai catatan seluruh pasangan masukan dan keluaran
BATAS: Definisi formal pemetaan beserta domain alami sudah tuntas di Buku 01 Bab 11 dan uji garis vertikal sudah tuntas di Buku 01 Bab 12, sehingga yang digarap di sini hanyalah penafsiran geometrinya sebagai sebuah kurva bidang
SUBBAB A: Titik pada bidang sebagai catatan satu pasangan masukan dan keluaran
SUBBAB B: Dari aturan hitung ke himpunan titik lalu ke kurva
SUBBAB C: Membaca bentuk kurva sebagai ringkasan perilaku sebuah fungsi
SUBBAB D: Ciri visual kurva yang gagal menjadi grafik sebuah fungsi
SUBBAB E: Kasus batas: kurva yang seluruh titiknya terletak pada satu garis tegak
BAB 2
JUDUL: Kalibrasi pembacaan grafik: skala sumbu dan satuan
FOKUS: Ketelitian membaca sebuah grafik sebagai keterampilan yang dapat dilatih, yaitu mengenali skala tiap sumbu, satuan yang dipakai, dan batas ketelitian yang wajar dari sebuah gambar
CAPAIAN: Pembaca dapat menentukan skala sebuah sumbu dari dua titik bertanda, memperkirakan nilai yang tidak bertanda dengan interpolasi baca, dan menyatakan batas ketelitian perkiraannya sendiri
BATAS: Pengertian fungsi dan cara menghitung nilainya dari sebuah aturan sudah tuntas di Buku 01 Bab 11, sehingga yang digarap di sini hanyalah pembacaan sebuah gambar beserta batas ketelitiannya
SUBBAB A: Menentukan skala sebuah sumbu dari dua titik yang bertanda
SUBBAB B: Memperkirakan nilai di antara dua tanda dengan interpolasi baca
SUBBAB C: Satuan, label sumbu, dan akibatnya pada penafsiran sebuah nilai
SUBBAB D: Batas ketelitian sebuah gambar dan kapan hitungan wajib dipakai
SUBBAB E: Kasus batas: sumbu yang tiap bagiannya mewakili selisih nilai yang berbeda
BAB 3
JUDUL: Membaca domain dan range langsung dari grafik
FOKUS: Domain dan range sebagai bayangan sebuah kurva pada sumbu masukan dan pada sumbu keluaran, sehingga keduanya dapat dibaca dari gambar tanpa menyelesaikan pertidaksamaan apa pun
CAPAIAN: Pembaca dapat menyatakan domain dan range dari sebuah kurva dalam notasi selang, menjelaskan mengapa sebagian nilai tidak tercapai, dan membedakan ujung yang diikutkan dari ujung yang tidak
BATAS: Penentuan domain alami dari sebuah aturan aljabar sudah tuntas di Buku 01 Bab 11 dan domain sebuah pecahan aljabar sudah tuntas di Buku 01 Bab 7, sehingga yang digarap di sini hanyalah pembacaannya dari gambar
SUBBAB A: Domain sebagai bayangan sebuah kurva pada sumbu masukan
SUBBAB B: Range sebagai bayangan sebuah kurva pada sumbu keluaran
SUBBAB C: Ujung terbuka dan ujung tertutup pada pembacaan sebuah selang
SUBBAB D: Nilai yang tidak tercapai beserta alasan geometrinya
SUBBAB E: Kasus batas: kurva yang domainnya berupa gabungan dua selang terpisah
BAB 4
JUDUL: Empat representasi fungsi dan perpindahan antar-representasi
FOKUS: Sebuah fungsi dapat disajikan sebagai rumus, tabel, grafik, dan uraian kata, dan keempatnya menyimpan informasi yang berbeda sehingga perpindahan antar-representasi wajib disadari akibatnya
CAPAIAN: Pembaca dapat mengubah sebuah tabel menjadi sketsa grafik, mengubah sebuah uraian kata menjadi aturan hitung, dan menyatakan informasi yang hilang ketika satu representasi diganti dengan yang lain
BATAS: Penyusunan sebuah fungsi model dari kendala geometri atau fisis sudah tuntas di Buku 01 Bab 24, sehingga yang digarap di sini hanyalah perpindahan antar-representasi tanpa pemodelan yang baru
SUBBAB A: Rumus, tabel, grafik, dan uraian kata sebagai empat wajah satu fungsi
SUBBAB B: Dari tabel ke sketsa dan informasi yang hilang di antaranya
SUBBAB C: Dari uraian kata ke aturan hitung lalu ke gambarnya
SUBBAB D: Memilih representasi yang paling hemat untuk sebuah pertanyaan
SUBBAB E: Kasus batas: satu tabel yang dapat diwakili oleh dua rumus yang berbeda
BAB 5
JUDUL: Fungsi sepotong: aturan per bagian dan grafiknya
FOKUS: Fungsi yang aturannya berganti pada titik tertentu, cara menggambar tiap bagiannya pada selangnya sendiri, dan cara menandai ujung tiap bagian itu dengan benar
CAPAIAN: Pembaca dapat menggambar grafik sebuah fungsi sepotong dari aturannya, menuliskan aturan sepotong dari sebuah gambar, dan menentukan ujung bagian mana yang diikutkan sebagai anggota domain
BATAS: Penulisan nilai mutlak sebagai fungsi sepotong dan evaluasi aljabarnya sudah tuntas di Buku 01 Bab 18, sedangkan akibat kepotongan aturan itu pada kekontinuan digarap di Buku 03 Bab 10
SUBBAB A: Bentuk umum sebuah aturan yang berganti pada titik tertentu
SUBBAB B: Menggambar tiap bagian pada selangnya sendiri
SUBBAB C: Ujung yang diikutkan dan ujung yang ditinggalkan pada tiap bagian
SUBBAB D: Menulis sebuah aturan sepotong dari gambar yang diberikan
SUBBAB E: Kasus batas: fungsi lantai sebagai aturan sepotong dengan tak hingga bagian
BAB 6
JUDUL: Simetri grafik dan pembacaan bentuk tangga
FOKUS: Simetri sebuah kurva terhadap sumbu tegak, terhadap titik asal, dan terhadap sebuah garis tegak lain, serta pembacaan bentuk tangga yang muncul dari fungsi bernilai bilangan bulat
CAPAIAN: Pembaca dapat mengenali simetri dari sebuah gambar, memakainya untuk melukis separuh kurva lalu mencerminkannya, dan membaca tinggi serta letak tiap anak tangga pada sebuah grafik tangga
BATAS: Uji aljabar sifat genap dan ganjil beserta periodisitas sudah tuntas di Buku 01 Bab 14, sehingga yang digarap di sini hanyalah simetri sebagai alat bantu melukis dan pembacaan bentuk tangga
SUBBAB A: Simetri terhadap sumbu tegak dan cara mengenalinya dari gambar
SUBBAB B: Simetri terhadap titik asal dan akibatnya pada separuh kurva
SUBBAB C: Melukis separuh kurva lalu mencerminkannya dengan bantuan simetri
SUBBAB D: Membaca tinggi dan letak anak tangga pada sebuah grafik tangga
SUBBAB E: Kasus batas: kurva yang simetris terhadap garis tegak yang bukan sumbu
BAB 7
JUDUL: Pergeseran tegak: menambah konstanta pada keluaran
FOKUS: Pengaruh penambahan sebuah konstanta pada keluaran terhadap seluruh titik sebuah grafik, yaitu perpindahan tegak yang tidak mengubah bentuk kurva sama sekali
CAPAIAN: Pembaca dapat menggambar grafik yang digeser tegak tanpa menghitung ulang titiknya, menyatakan arah dan besar pergeserannya, dan membaca pergeseran itu dari dua gambar yang diberikan
BATAS: Operasi aljabar pada dua fungsi beserta domain irisannya sudah tuntas di Buku 01 Bab 13, sehingga yang digarap di sini hanyalah akibat geometris penambahan konstanta pada keluaran
SUBBAB A: Pengaruh penambahan konstanta pada setiap titik sebuah kurva
SUBBAB B: Arah dan besar pergeseran yang dibaca dari tanda konstantanya
SUBBAB C: Menggambar grafik yang digeser tanpa menghitung ulang titiknya
SUBBAB D: Membaca besar pergeseran dari dua gambar yang diberikan
SUBBAB E: Kasus batas: pergeseran tegak pada fungsi yang range-nya terbatas
BAB 8
JUDUL: Pergeseran mendatar: menambah konstanta pada masukan
FOKUS: Pengaruh penambahan sebuah konstanta pada masukan terhadap grafik, yaitu perpindahan mendatar yang arahnya berlawanan dengan tanda konstantanya dan karena itu sering dibaca terbalik
CAPAIAN: Pembaca dapat menentukan arah pergeseran mendatar dari bentuk rumusnya, menggambar hasilnya tanpa menghitung titik, dan menjelaskan mengapa tanda konstantanya tampak berlawanan arah
BATAS: Penyelesaian persamaan dan pertidaksamaan yang mendasari penggantian masukan sudah tuntas di Buku 01 Bab 2, sehingga yang digarap di sini hanyalah akibat geometris pada grafiknya
SUBBAB A: Pengaruh penggantian masukan terhadap letak tiap titik sebuah kurva
SUBBAB B: Alasan arah pergeseran berlawanan dengan tanda konstantanya
SUBBAB C: Menggambar grafik yang digeser mendatar dari grafik dasarnya
SUBBAB D: Pergeseran mendatar dan pergeseran tegak yang dipakai bersamaan
SUBBAB E: Kasus batas: pergeseran mendatar pada fungsi yang domainnya tidak utuh
BAB 9
JUDUL: Skala tegak: peregangan dan pemapatan grafik
FOKUS: Perkalian keluaran dengan sebuah faktor sehingga grafik meregang atau memampat ke arah tegak, beserta arti faktor yang besarnya kurang dari satu dan faktor yang bertanda negatif
CAPAIAN: Pembaca dapat membedakan peregangan dari pemapatan tegak, menggambar hasilnya dari sebuah grafik dasar, dan menyatakan faktor skalanya dari dua gambar yang diberikan kepadanya
BATAS: Sifat perkalian bilangan real dan operasi aljabar pada fungsi sudah tuntas di Buku 01 Bab 13, sehingga yang digarap di sini hanyalah akibat geometris perkalian pada keluaran
SUBBAB A: Perkalian keluaran dan akibatnya pada jarak tiap titik ke sumbu
SUBBAB B: Faktor lebih dari satu sebagai peregangan dan kurang dari satu sebagai pemapatan
SUBBAB C: Menggambar hasil skala tegak dari sebuah grafik dasar
SUBBAB D: Membaca faktor skala tegak dari dua gambar yang diberikan
SUBBAB E: Kasus batas: skala tegak dengan faktor nol yang meratakan seluruh kurva
BAB 10
JUDUL: Skala mendatar: peregangan dan pemapatan pada masukan
FOKUS: Perkalian masukan dengan sebuah faktor sehingga grafik meregang atau memampat ke arah mendatar dengan perbandingan yang terbalik terhadap besar faktor skalanya
CAPAIAN: Pembaca dapat menjelaskan perbandingan terbalik itu, menggambar hasil skala mendatar dari sebuah grafik dasar, dan tidak tertukar antara skala mendatar dan skala tegak
BATAS: Penggantian peubah pada sebuah persamaan beserta penyelesaiannya sudah tuntas di Buku 01 Bab 2, sehingga yang digarap di sini hanyalah akibat geometris perkalian pada masukan
SUBBAB A: Perkalian masukan dan perbandingan terbalik pada lebar sebuah kurva
SUBBAB B: Alasan faktor dua pada masukan memampatkan lebar menjadi separuhnya
SUBBAB C: Menggambar hasil skala mendatar dari sebuah grafik dasar
SUBBAB D: Membedakan skala mendatar dari skala tegak pada satu gambar
SUBBAB E: Kasus batas: skala mendatar dengan faktor negatif sebagai gabungan skala dan cermin
BAB 11
JUDUL: Gabungan transformasi dan urutan yang menentukan hasil
FOKUS: Beberapa transformasi yang dipasang sekaligus pada satu fungsi, dan kenyataan bahwa urutannya menentukan hasil akhir sehingga satu urutan baku wajib ditetapkan lebih dulu
CAPAIAN: Pembaca dapat menerapkan beberapa transformasi dengan urutan yang benar, menjelaskan mengapa dua urutan berbeda menghasilkan gambar berbeda, dan menguraikan sebuah gambar menjadi urutan transformasinya
BATAS: Dekomposisi sebuah fungsi menjadi komposisi dua fungsi sudah tuntas di Buku 01 Bab 13, sehingga yang digarap di sini hanyalah urutan penerapan transformasi grafik beserta akibatnya
SUBBAB A: Urutan baku penerapan beberapa transformasi sekaligus
SUBBAB B: Dua urutan yang memberi hasil berbeda beserta alasan perbedaannya
SUBBAB C: Menerapkan urutan baku pada sebuah grafik dasar
SUBBAB D: Menguraikan sebuah gambar menjadi urutan transformasinya
SUBBAB E: Kasus batas: dua transformasi yang dapat ditukar tanpa mengubah hasil
BAB 12
JUDUL: Komposisi fungsi dan pengulangan komposisi pada grafik
FOKUS: Komposisi sebagai penerapan berurutan dua aturan, akibatnya pada sebuah grafik, dan pengulangan komposisi sebuah fungsi terhadap dirinya sendiri sebagai sumber bentuk berulang
CAPAIAN: Pembaca dapat membaca grafik sebuah komposisi dari grafik penyusunnya, menentukan domain komposisi dari domain dan range penyusunnya, dan menggambar hasil pengulangan komposisi beberapa kali
BATAS: Operasi aljabar komposisi beserta dekomposisinya sudah tuntas di Buku 01 Bab 13, sedangkan pengulangan komposisi sebagai bentuk berulang yang nilainya didekati digarap di Buku 03 Bab 15
SUBBAB A: Komposisi sebagai penerapan dua aturan secara berurutan
SUBBAB B: Domain komposisi dari irisan domain dan range kedua penyusunnya
SUBBAB C: Membaca grafik komposisi dari grafik kedua penyusunnya
SUBBAB D: Pengulangan komposisi sebuah fungsi terhadap dirinya sendiri
SUBBAB E: Kasus batas: komposisi yang tidak dapat dibalik karena penyusunnya tidak satu-satu
BAB 13
JUDUL: Pencerminan grafik, nilai mutlak, dan titik sudut tajam
FOKUS: Pencerminan terhadap sumbu mendatar dan terhadap sumbu tegak sebagai sebuah transformasi, lalu dua peletakan nilai mutlak yang menghasilkan titik sudut tajam pada grafik
CAPAIAN: Pembaca dapat menggambar hasil pencerminan terhadap kedua sumbu, membedakan letak nilai mutlak pada keluaran dan pada masukan, serta menandai titik sudut tajam beserta alasan terbentuknya
BATAS: Sifat aljabar nilai mutlak sudah tuntas di Buku 01 Bab 2 dan penulisannya sebagai aturan sepotong sudah tuntas di Buku 01 Bab 18, sehingga yang digarap di sini hanyalah bentuk grafiknya
SUBBAB A: Pencerminan terhadap sumbu mendatar sebagai perkalian negatif pada keluaran
SUBBAB B: Pencerminan terhadap sumbu tegak sebagai penggantian tanda pada masukan
SUBBAB C: Nilai mutlak pada keluaran dan bagian kurva yang terlipat ke atas
SUBBAB D: Nilai mutlak pada masukan dan bagian kurva yang terlipat ke samping
SUBBAB E: Kasus batas: titik sudut tajam tempat dua bagian kurva bertemu
BAB 14
JUDUL: Transformasi grafik trigonometri: amplitudo, periode, dan fase
FOKUS: Tiga parameter pada grafik sinus dan kosinus yang masing-masing mengubah tinggi gelombang, lebar pengulangannya, dan letak awalnya, beserta urutan penerapan ketiganya
CAPAIAN: Pembaca dapat membaca amplitudo, periode, dan pergeseran fase dari sebuah gambar, menggambar gelombang dari ketiga parameternya, dan menyusun persamaan gelombang dari grafiknya
BATAS: Nilai fungsi trigonometri dalam radian sudah tuntas di Buku 01 Bab 15 dan seluruh identitas kerja kalkulus sudah tuntas di Buku 01 Bab 16, sehingga yang digarap di sini hanyalah transformasi grafiknya
SUBBAB A: Amplitudo sebagai skala tegak pada sebuah gelombang
SUBBAB B: Periode sebagai akibat skala mendatar pada argumen gelombangnya
SUBBAB C: Pergeseran fase sebagai pergeseran mendatar pada gelombangnya
SUBBAB D: Menyusun persamaan sebuah gelombang dari gambarnya
SUBBAB E: Kasus batas: gelombang yang diberi pergeseran tegak sehingga sumbu tengahnya berpindah
BAB 15
JUDUL: Membangun persamaan fungsi dari grafiknya
FOKUS: Arah kerja yang terbalik dari menggambar, yaitu membaca sebuah gambar lalu menuliskan aturan yang menghasilkannya dengan memilih sebuah fungsi dasar beserta transformasinya
CAPAIAN: Pembaca dapat memilih fungsi dasar yang bentuknya paling cocok, menentukan transformasi yang diperlukan dari titik-titik kuncinya, dan menguji aturan yang diperoleh pada titik yang tidak dipakai
BATAS: Perilaku grafik berupa akar, multiplisitas, dan ujung kurva sudah tuntas di Buku 01 Bab 20, sehingga yang digarap di sini hanyalah penyusunan aturan dari sebuah gambar lewat transformasi
SUBBAB A: Memilih fungsi dasar dari bentuk keseluruhan sebuah gambar
SUBBAB B: Titik kunci sebagai penentu besar tiap transformasi
SUBBAB C: Menyusun sebuah aturan dari fungsi dasar dan transformasinya
SUBBAB D: Menguji aturan yang diperoleh pada titik yang tidak dipakai
SUBBAB E: Kasus batas: dua aturan berbeda yang gambarnya sama pada selang terbatas
BAB 16
JUDUL: Menjumlahkan dan mengalikan grafik secara titik demi titik
FOKUS: Operasi aljabar pada dua fungsi yang dibaca langsung dari kedua grafiknya, yaitu menjumlahkan tinggi dan mengalikan tinggi pada tiap masukan yang sama
CAPAIAN: Pembaca dapat membuat sketsa jumlah dan hasil kali dua kurva tanpa rumusnya, mengenali titik tempat hasil kalinya nol, dan menentukan domain hasil operasi dari irisan kedua domainnya
BATAS: Operasi aljabar fungsi beserta dekomposisinya secara simbolik sudah tuntas di Buku 01 Bab 13, sehingga yang digarap di sini hanyalah pembacaan operasi itu langsung dari kedua gambarnya
SUBBAB A: Menjumlahkan tinggi dua kurva pada tiap masukan yang sama
SUBBAB B: Mengalikan tinggi dua kurva dan titik tempat hasilnya nol
SUBBAB C: Domain hasil operasi sebagai irisan kedua domain penyusunnya
SUBBAB D: Membuat sketsa hasil operasi tanpa menurunkan rumusnya
SUBBAB E: Kasus batas: hasil kali dua kurva yang keduanya menuju nol di titik yang sama
BAB 17
JUDUL: Membaca grafik fungsi berosilasi
FOKUS: Grafik yang nilainya berulang naik turun, cara membaca amplitudo dan kekerapan ulangannya, serta batas kesimpulan yang boleh ditarik dari sebuah gambar yang berosilasi
CAPAIAN: Pembaca dapat membaca puncak dan lembah beserta jarak antar-puncak, membedakan osilasi yang amplitudonya tetap dari yang mengecil, dan menyatakan apa yang tidak boleh disimpulkan dari gambar
BATAS: Keberadaan limit pada fungsi yang berosilasi beserta teorema apit yang mengatasinya sudah tuntas di Buku 03 Bab 6, dan perilaku osilasi tanpa redaman sudah tuntas di Buku 03 Bab 12
SUBBAB A: Puncak, lembah, dan jarak antar-puncak pada sebuah gelombang
SUBBAB B: Osilasi dengan amplitudo tetap dan osilasi yang amplitudonya mengecil
SUBBAB C: Membaca kekerapan pengulangan dari sebuah gambar
SUBBAB D: Kesimpulan yang tidak boleh ditarik dari sebuah grafik berosilasi
SUBBAB E: Kasus batas: osilasi yang semakin rapat ketika mendekati sebuah titik
BAB 18
JUDUL: Menandai lubang dan loncatan pada sebuah grafik
FOKUS: Dua cacat gambar yang wajib ditandai dengan benar, yaitu sebuah titik yang tidak termasuk grafiknya dan sebuah tempat grafiknya meloncat, beserta lambang yang membedakan keduanya
CAPAIAN: Pembaca dapat menandai titik yang dikecualikan dengan lingkaran terbuka, menandai loncatan dengan dua ujung yang terpisah, dan membaca kedua tanda itu dari gambar yang dibuat orang lain
BATAS: Titik lubang terhapuskan pada sebuah fungsi rasional sudah tuntas di Buku 01 Bab 21, sedangkan penggolongan jenis diskontinuitas digarap di Buku 03 Bab 9 dan Buku 03 Bab 10
SUBBAB A: Lingkaran terbuka sebagai tanda sebuah titik yang dikecualikan
SUBBAB B: Lingkaran penuh dan lingkaran terbuka yang bertemu pada satu masukan
SUBBAB C: Loncatan sebagai dua ujung kurva yang terpisah ke arah tegak
SUBBAB D: Membaca cacat sebuah gambar dari sketsa yang dibuat orang lain
SUBBAB E: Kasus batas: grafik dengan lubang dan loncatan sekaligus pada satu fungsi
BAB 19
JUDUL: Sketsa gabungan dari rumus ke gambar
FOKUS: Satu alur kerja utuh yang mengubah sebuah rumus menjadi sketsa yang dapat dipercaya, yaitu mengenali fungsi dasarnya, menerapkan transformasinya, lalu menandai titik-titik kuncinya
CAPAIAN: Pembaca dapat membuat sketsa sebuah fungsi majemuk tanpa tabel nilai, menyebut urutan transformasi yang dipakainya, dan memeriksa sketsa itu dengan beberapa titik uji terpilih
BATAS: Analisis kualitatif berupa kemonotonan, kecekungan, dan asimtot sebagai alat sketsa sudah tuntas di Buku 06 Bab 3 sampai Buku 06 Bab 8, sehingga yang digarap di sini hanyalah sketsa berbasis transformasi
SUBBAB A: Mengenali fungsi dasar di dalam sebuah rumus majemuk
SUBBAB B: Menyusun urutan transformasi dari bentuk rumusnya
SUBBAB C: Menandai titik kunci sebelum sebuah kurva dilukis
SUBBAB D: Memeriksa sebuah sketsa dengan beberapa titik uji terpilih
SUBBAB E: Kasus batas: rumus yang fungsi dasarnya tersamar oleh sebuah faktor sekutu
BAB 20
JUDUL: Grafik sebagai alat periksa hasil numerik dan aljabar
FOKUS: Pemakaian sebuah gambar sebagai pemeriksa silang atas hasil hitungan, yaitu membandingkan bentuk yang diharapkan dengan bentuk yang tergambar sebelum hasilnya dipercaya
CAPAIAN: Pembaca dapat memakai sketsa untuk memperkirakan tanda dan besaran sebuah hasil, menemukan galat penyederhanaan yang mengubah bentuk grafik, dan menyatakan kapan sebuah gambar tidak cukup
BATAS: Akibat galat penyederhanaan tanpa syarat domain pada sebuah pecahan aljabar sudah tuntas di Buku 01 Bab 7 dan pada titik lubang sudah tuntas di Buku 01 Bab 21, sehingga yang digarap di sini hanyalah pemakaian gambar sebagai pemeriksa silang
SUBBAB A: Bentuk yang diharapkan dari sebuah aturan sebelum dihitung
SUBBAB B: Memperkirakan tanda dan besaran sebuah hasil dari sketsanya
SUBBAB C: Galat penyederhanaan yang mengubah bentuk sebuah grafik
SUBBAB D: Batas sebuah gambar sebagai alat periksa dan kapan hitungan wajib dipakai
SUBBAB E: Kasus batas: hasil hitungan yang benar namun gambarnya menyesatkan karena pemotongan sumbu
BAB 21
JUDUL: Pencocokan bentuk grafik pada sebaran titik pengamatan
FOKUS: Pemilihan sebuah fungsi dasar beserta transformasinya agar bentuknya cocok dengan sekumpulan titik pengamatan, dan kesadaran bahwa kecocokan bentuk bukan sebuah bukti kesesuaian
CAPAIAN: Pembaca dapat memilih fungsi dasar dari sebuah sebaran titik, menentukan transformasi yang membuat bentuknya cocok, dan menyatakan batas keberlakuan kecocokan itu pada rentang datanya
BATAS: Penyusunan sebuah fungsi model dari kendala geometri atau fisis sudah tuntas di Buku 01 Bab 24, sedangkan pencocokan kuadrat terkecil beserta galat numeriknya tidak digarap di buku ini
SUBBAB A: Sebaran titik dan bentuk dasar yang paling mungkin mewakilinya
SUBBAB B: Menentukan pergeseran dan skala agar bentuknya cocok
SUBBAB C: Menilai kecocokan dari sisa yang tampak pada sebuah gambar
SUBBAB D: Batas keberlakuan sebuah kecocokan pada rentang datanya
SUBBAB E: Kasus batas: sebaran titik yang cocok di satu rentang dan melenceng di rentang lain
BAB 22
JUDUL: Sintesis: memilih transformasi dan menilai sebuah sketsa
FOKUS: Penyatuan seluruh alat buku ini dalam satu alur kerja, yaitu membaca sebuah gambar, memilih transformasi yang tepat, menyusun persamaannya, dan menilai sketsa milik orang lain
CAPAIAN: Pembaca dapat menangani seorang diri sebuah grafik yang belum pernah dilihat, menyusun aturan yang menghasilkannya, dan menunjuk kesalahan pada sebuah sketsa beserta alasan geometrinya
BATAS: Bab ini tidak menambah konsep baru dan tidak mengulang penurunan yang sudah ada; bahan latihannya disusun dari Bab 1 sampai Bab 21 buku ini dan dari seluruh alat baca grafik yang disediakan Buku 01
SUBBAB A: Peta keputusan memilih transformasi dari bentuk yang tampak
SUBBAB B: Menulis aturan sebuah grafik beserta syarat keberlakuannya
SUBBAB C: Satu fungsi ditelaah dari gambar sampai persamaan lalu kembali ke gambar
SUBBAB D: Sembilan sketsa keliru dan titik kegagalan masing-masing
SUBBAB E: Kasus batas: grafik yang seluruh transformasinya saling meniadakan

=== AKHIR INDEKS ===

## 5. Cara membangun spec dari blok ini

Perintah (dijalankan dari folder `WORKSPACE_EXECUTOR/`):

    python3 bangun_spec_b02.py

Sejak amar A-16 skrip itu menahan spec produksi selama status masih tunda: hasilnya dialihkan ke `calc_b2.json.TUNDA` dan ia keluar dengan kode 3. Status hanya dapat dinaikkan oleh `sahkan_struktur_b02.py`. Penanda lama `MENUNGGU PENGESAHAN AUDITOR` tidak
ada pada Bagian 1 berkas ini; jumlah bab bukan 22; jumlah subbab per bab bukan 5; label
META bukan persis sepuluh label yang dipakai Buku 01 dan Buku 03; ada baris `FOKUS`,
`CAPAIAN`, atau `BATAS` yang panjangnya di bawah 60 karakter; atau ada judul Subbab E yang
tidak diawali `Kasus batas:`. sha256 blok dicetak setiap kali dijalankan supaya perubahan
apa pun pada blok ini terlacak pada laporan ronde.

## 6. Yang wajib dikerjakan Auditor atas berkas ini

1.  Menilai struktur 22 bab pada **Lensa 6** dan menyatakan sah atau menetapkan ulang,
    sebab tidak ada indeks pembanding yang diterbitkan lebih dulu.
2.  Memeriksa delapan bab terkunci pada Bagian 2 terhadap rujukan yang benar-benar ada di
    `calc_b1.json` dan `calc_b3.json`, bukan terhadap tabel pada Bagian 2 saja.
3.  Memeriksa bahwa tidak ada baris `BATAS` yang menyerahkan materi Buku 02 kepada buku
    yang belum memiliki indeks, sebab nomor bab tujuan yang belum diterbitkan tidak boleh
    dikarang, mengikuti preseden `INDEKS_B03_PENETAPAN_ULANG_2.md` Bagian 6 angka 3.
4.  Memutuskan apakah Bab 21 boleh memakai kata "pengamatan" tanpa membahas metode
    pencocokan numerik, sebab metode itu milik buku aproksimasi numerik yang indeksnya
    belum diterbitkan.

## 7. Catatan pengesahan struktur (ditulis mesin oleh `sahkan_struktur_b02.py`)

Tanggal pengesahan: 2026-10-17. Dasar: `LAPORAN_AUDIT_6_LENSA_R12.md` T6-3 (DITERIMA
BERSYARAT), T6-4, amar A-16, dan putusan Operator atas perkara P-4 (struktur rancangan
Eksekutor dipakai, 19 bab berikutnya diisi).

Angka di bawah adalah keluaran gerbang yang dijalankan skrip ini pada saat pengesahan,
bukan prosa yang disalin (kaidah K-5):

- blok indeks: 231 baris, 25212 karakter, sha256 `2590c6e27e14a03eba4e667d33eb5a5a1960e60a992cf51010aaebd36cc886e4` — tidak berubah.
- `cek_field_b02.py`: kode keluar 0, tidak ada temuan, 1100 field diperiksa.
- `validate` atas `calc_b2.json`: 0 ERROR, 0 WARN, 163 INFO.
- struktur: 22 bab, 110 subbab, field terisi 1100 dari 1100.
- topik Subbab E: 22 dari 22 berawalan `Kasus batas:`, seluruhnya unik.
- `calc_b2.json.TUNDA` cocok struktur dengan `calc_b2.json` pada judul buku, label META,
  judul bab beserta fokus/capaian/batas, dan judul subbab.
- sha256 `calc_b2.json` saat pengesahan: `fc8cfd6f8f7eb9c871acdcf2901e49fbd3f2693e702112273108ccc89318f078`.
- sha256 `gabung_123.json` saat pengesahan: `b47db22040a7d5ec8d263d6c728d53268a10113c4f68b6a9c29209aa6d0418a2`.

Status ini BERSYARAT, bukan final. Yang masih mengikat sesudah pengesahan:

1.  syarat (ii) T6-3: rantai `bangun_spec_b02.py; suntik_b02.py; bangun_catatan_bab_b02.py;
    bangun_catatan_subbab.py; suntik_b02.py` wajib dijalankan ulang berurutan dan sha
    `calc_b2.json` + `gabung_123.json` yang baru dicatat pada ronde yang sama;
2.  19 bab yang strukturnya disahkan di sini adalah rancangan Eksekutor tanpa indeks
    Auditor (penyimpangan dari Bagian 8.E.3 panduan, atas perintah tegas Operator ronde 11
    dan dilaporkan Auditor di T6-5). Bila Operator mengembalikan urutan normal, indeks
    Auditor untuk Buku 02 ditulis lebih dulu dan bagian yang bertentangan dengannya
    direvisi pada buku yang merujuk, bukan dengan menghapus rujukan;
3.  Catatan bab (22) dan Catatan subbab (110) Buku 02 wajib sudah dibangun sebelum `run`
    dinyatakan menutup Buku 02; jumlah WARN di atas menyatakan berapa yang belum terisi
    pada saat pengesahan ini;
4.  pengesahan ini dapat dibatalkan Operator (T6-5 butir a), dan pembatalannya dicatat di
    bagian ini, bukan dengan menghapus catatan ini.
