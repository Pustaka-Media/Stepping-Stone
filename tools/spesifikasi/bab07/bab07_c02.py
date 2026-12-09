# -*- coding: utf-8 -*-
"""bab07_c02.py — Bab 2 Buku 07: Restriksi Domain, Syarat Kebalikan Fungsi, dan Pengantar Invers."""

from _umum import bab, s

BAB = bab(
    "Restriksi Domain, Syarat Kebalikan Fungsi, dan Pengantar Invers",
    "Bab ini menyiapkan jalan menuju turunan fungsi invers dengan menetapkan lebih dahulu kapan sebuah "
    "fungsi memiliki invers. Pemeriksaan itu bertumpu pada satu sifat, yaitu tidak ada dua nilai "
    "masukan yang menghasilkan keluaran sama, dan pada penyesuaian domain yang membuat sifat tersebut "
    "terpenuhi.",
    s(
        "Syarat fungsi memiliki invers",
        "Pembaca mampu memeriksa apakah sebuah fungsi memiliki invers dengan menetapkan bahwa tidak ada "
        "dua masukan berbeda yang menghasilkan keluaran sama.",
        [
            "Syarat satu-satu sebagai syarat perlu dan cukup adanya invers",
            "Pemeriksaan melalui grafik: setiap garis mendatar memotong paling banyak sekali",
            "Contoh y = x² yang gagal dan y = x³ yang berhasil",
        ],
        "Fungsi satu-satu adalah fungsi yang memenuhi: bila f(a) = f(b) maka a = b. Hanya fungsi satu-satu "
        "yang memiliki invers pada seluruh domainnya, karena invers harus memberi satu jawaban untuk "
        "setiap keluaran.",
        "Pertama ambil sebarang dua masukan a dan b dengan f(a) = f(b), lalu buktikan a = b, kemudian "
        "periksa hasilnya pada grafik dengan uji garis mendatar, misalnya y = x² gagal karena f(−2) = "
        "f(2) = 4.",
        "Contoh: f(x) = x³ satu-satu sehingga mempunyai invers, sedangkan g(x) = x² tidak satu-satu pada "
        "seluruh garis bilangan. Latihan: periksa apakah h(x) = 2x + 5 satu-satu.",
        "Pembahasan tidak mengulang pengertian fungsi dan komposisi yang sudah dibangun pada Buku 01; di "
        "sini yang ditetapkan hanya syarat satu-satu sebagai pintu masuk invers.",
        "Subbab ini memakai pengertian fungsi Buku 01 Bab 15 dan menjadi dasar Subbab B sampai E.",
        "Menyimpulkan fungsi memiliki invers hanya karena grafiknya terlihat naik pada satu bagian, "
        "padahal bagian lain mungkin mendatar atau berbalik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 syarat "
        "fungsi satu-satu.",
    ),
    s(
        "Restriksi domain agar fungsi memiliki invers",
        "Pembaca mampu memilih restriksi domain yang membuat fungsi tidak satu-satu menjadi satu-satu, "
        "lalu menuliskan domain dan rentang hasil restriksinya.",
        [
            "Restriksi y = x² pada [0, ∞) atau pada (−∞, 0]",
            "Restriksi fungsi trigonometri pada satu periode atau setengah periode",
            "Penulisan domain dan rentang hasil restriksi secara berpasangan",
        ],
        "Restriksi domain adalah pembatasan daerah asal agar fungsi menjadi satu-satu. Setelah dibatasi, "
        "fungsi itu memiliki invers pada daerah hasil yang bersesuaian.",
        "Pertama tentukan selang tempat fungsi monoton, lalu pilih satu selang sebagai domain baru, "
        "kemudian hitung daerah hasilnya, misalnya y = x² pada [0, ∞) mempunyai invers y = √x dengan "
        "daerah hasil [0, ∞).",
        "Contoh: y = x² pada [0, ∞) memberi invers √x, sedangkan pada (−∞, 0] memberi invers −√x. Latihan: "
        "tentukan restriksi domain y = x² − 4x + 3 agar memiliki invers.",
        "Pembahasan berhenti pada pemilihan restriksi; pengaruh restriksi pada bentuk grafik sudah "
        "dibahas pada Buku 02 dan tidak diulang, sedangkan pemilihan cabang invers trigonometri menjadi "
        "isi Bab 8.",
        "Subbab ini memakai kemonotonan Buku 06 Bab 3 untuk menentukan selang yang layak dibatasi.",
        "Membatasi domain pada selang yang masih memuat dua nilai dengan keluaran sama, sehingga fungsi "
        "hasil restriksinya tetap tidak satu-satu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 restriksi domain fungsi kuadrat.",
    ),
    s(
        "Sifat cermin grafik fungsi dan inversnya",
        "Pembaca mampu menjelaskan hubungan grafik fungsi dan inversnya sebagai pencerminan terhadap garis "
        "y = x, lalu memakainya untuk memeriksa hasil.",
        [
            "Hubungan titik (a, b) pada grafik f dan titik (b, a) pada grafik inversnya",
            "Pencerminan terhadap garis y = x sebagai akibat pertukaran peran peubah",
            "Contoh grafik y = x² pada [0, ∞) dan y = √x",
        ],
        "Sifat cermin adalah sifat grafik invers yang diperoleh dengan menukar koordinat setiap titik. "
        "Pencerminannya terhadap garis y = x karena peran masukan dan keluaran bertukar.",
        "Pertama ambil beberapa titik pada grafik asal, lalu tukar koordinatnya, kemudian gambar "
        "titik-titik hasilnya, misalnya (2, 4) pada y = x² berpadanan dengan (4, 2) pada y = √x.",
        "Contoh: grafik y = √x adalah cermin y = x² pada [0, ∞) terhadap garis y = x, dan keduanya "
        "berpotongan di titik (0, 0) serta (1, 1). Latihan: gambar grafik invers y = x³ beserta cerminnya.",
        "Pembahasan tidak mengulang transformasi grafik yang sudah dibahas pada Buku 02; sifat cermin di "
        "sini dipakai sebagai alat pemeriksaan hasil.",
        "Subbab ini memakai pencerminan Buku 02 Bab 8 dan menjadi bahan pemeriksaan Bab 21.",
        "Mencerminkan grafik terhadap sumbu x atau sumbu y, sehingga gambar inversnya menjadi salah "
        "walaupun titiknya benar.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.3 grafik fungsi invers sebagai "
        "cerminan.",
    ),
    s(
        "Domain dan daerah hasil invers",
        "Pembaca mampu menentukan domain dan daerah hasil fungsi invers dengan menukar keduanya dari "
        "fungsi asal, lalu memeriksa batasnya.",
        [
            "Pertukaran domain dan daerah hasil antara f dan f⁻¹",
            "Pemeriksaan batas yang muncul, misalnya akar yang menuntut masukan tak negatif",
            "Contoh f(x) = √(x − 3) dengan domain [3, ∞) dan daerah hasil [0, ∞)",
        ],
        "Domain invers adalah daerah hasil fungsi asal, dan daerah hasil invers adalah domain fungsi asal. "
        "Karena itu batas yang tadinya membatasi keluaran berubah menjadi batas masukan.",
        "Pertama tentukan domain dan daerah hasil f, lalu tukar keduanya untuk f⁻¹, kemudian periksa "
        "apakah rumus inversnya memang hanya terdefinisi pada daerah hasil itu, misalnya f(x) = √(x − 3) "
        "berdomain [3, ∞) dan berdaerah hasil [0, ∞) sehingga f⁻¹(x) = x² + 3 berdomain [0, ∞).",
        "Contoh: f(x) = √(x − 3) mempunyai invers x² + 3 yang hanya sah untuk x ≥ 0, bukan untuk seluruh "
        "garis bilangan. Latihan: tentukan domain dan daerah hasil invers f(x) = 1/(x − 2).",
        "Pembahasan tidak membahas notasi f⁻¹ yang sering tertukar dengan 1/f secara panjang; "
        "pembedaan itu sudah dibahas pada Buku 01 Bab 16.",
        "Subbab ini memakai penetapan domain Buku 01 Bab 12 dan menjadi bahan pemeriksaan Bab 19.",
        "Menuliskan invers f(x) = √(x − 3) sebagai x² + 3 tanpa batas, sehingga grafiknya memuat cabang "
        "yang tidak sah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 domain "
        "dan daerah hasil invers.",
    ),
    s(
        "Kasus batas: fungsi yang tidak memiliki invers pada domain manapun yang wajar",
        "Pembaca mampu menunjukkan fungsi yang tetap tidak satu-satu walaupun domainnya dibatasi secara "
        "wajar, lalu menjelaskan akibatnya pada pemilihan cabang.",
        [
            "Contoh fungsi periodik yang selalu berulang pada setiap selang cukup lebar",
            "Contoh fungsi dengan dua puncak berdekatan yang sulit dipisahkan",
            "Kesimpulan bahwa inversnya hanya dapat didefinisikan per cabang",
        ],
        "Fungsi tanpa invers wajar adalah fungsi yang tetap tidak satu-satunya walaupun domainnya dibatasi "
        "pada selang yang masuk akal. Pada fungsi semacam itu invers hanya didefinisikan per cabang, "
        "dengan menyebut cabangnya secara tegas.",
        "Pertama periksa apakah ada selang tempat fungsi monoton, lalu bila tidak ada tetapkan bahwa "
        "inversnya hanya berlaku per cabang, kemudian sebut cabangnya pada setiap pemakaian, misalnya "
        "sin x hanya terbalikkan pada selang selebar setengah periode.",
        "Contoh: sin x tidak mempunyai invers pada seluruh garis bilangan dan hanya dapat dibalik pada "
        "selang seperti [−π/2, π/2]; fungsi dengan dua puncak berdekatan hanya terbalikkan pada salah satu "
        "lengkungnya. Latihan: tentukan dua cabang yang mungkin untuk invers cos x.",
        "Pembahasan berhenti pada penetapan keberadaan cabang; pemilihan cabang utama untuk fungsi invers "
        "trigonometri dibahas pada Bab 8.",
        "Subbab ini menutup Bab 2 dan menyiapkan Bab 8 serta Bab 9.",
        "Menyimpulkan fungsi periodik memiliki invers pada satu periode penuh, padahal di dalamnya masih "
        "ada dua nilai dengan keluaran sama.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 fungsi periodik dan pembatasan "
        "cabang.",
    ),
)
