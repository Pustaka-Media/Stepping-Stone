# -*- coding: utf-8 -*-
"""bab06_c01.py — Bab 1 Buku 06: Pengantar Analisis Kualitatif Fungsi dan Kerangka Sketsa."""

from _umum import bab, s

BAB = bab(
    "Pengantar Analisis Kualitatif Fungsi dan Kerangka Sketsa",
    "Bab ini menetapkan kerangka kerja yang dipakai sepanjang buku: mengumpulkan seluruh titik "
    "penting sebuah fungsi lebih dahulu, lalu membaca tingkah lakunya di antara titik-titik itu. "
    "Kumpulan titik penting itu disebut titik penanda sketsa, dan daftar langkahnya menjadi "
    "pegangan Bab 5 serta Bab 20.",
    s(
        "Analisis kualitatif: membaca sifat fungsi tanpa menghitung semua nilai",
        "Pembaca mampu membedakan analisis kualitatif dari analisis kuantitatif dan menyebutkan "
        "jenis pertanyaan yang dijawab masing-masing.",
        [
            "Pertanyaan kualitatif: di mana naik, di mana turun, di mana melengkung, ke mana menuju",
            "Pertanyaan kuantitatif: berapa nilai fungsi dan berapa nilai turunannya di satu titik",
            "Alasan analisis kualitatif lebih murah untuk fungsi berderajat tinggi dan transenden",
        ],
        "Analisis kualitatif adalah pembacaan sifat fungsi, yaitu arah, kelengkungan, dan "
        "kecenderungan nilainya, tanpa menghitung nilai di semua titik. Analisis kuantitatif "
        "adalah penghitungan nilai tertentu secara tepat.",
        "Pertama tuliskan pertanyaan yang diajukan soal, lalu tentukan apakah pertanyaannya tentang "
        "sifat atau tentang nilai, kemudian pilih alat yang sesuai, misalnya pertanyaan tentang "
        "selang naik f(x) = x⁵ − 5x memakai analisis kualitatif karena tidak memerlukan nilai "
        "fungsi di ratusan titik.",
        "Contoh: pada f(x) = x⁵ − 5x, pertanyaan \u201cpada selang mana fungsi naik\u201d bersifat "
        "kualitatif, sedangkan \u201cberapa f(0,3)\u201d bersifat kuantitatif; keduanya memerlukan "
        "alat yang berbeda. Latihan: golongkan lima pertanyaan berikut menjadi kualitatif atau "
        "kuantitatif, misalnya \u201cberapa nilai maksimumnya\u201d dan \u201cbagaimana ujung "
        "kirinya\u201d.",
        "Pembedaan ini hanya menetapkan sudut pandang; alat hitung untuk pertanyaan kuantitatif "
        "sudah dibangun pada Buku 04 dan tidak diulang, sedangkan pencarian nilai terbaik menjadi "
        "milik Buku 05.",
        "Subbab ini memakai kosakata turunan dari Buku 04 Bab 4 dan menjadi dasar seluruh bab "
        "berikutnya.",
        "Menjawab pertanyaan kualitatif dengan menghitung nilai fungsi di banyak titik lalu "
        "menebak polanya, padahal tanda turunan sudah menjawabnya dengan satu perhitungan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "langkah-langkah sketsa kurva.",
    ),
    s(
        "Titik penanda sketsa: daftar yang wajib dicari",
        "Pembaca mampu mendaftar seluruh jenis titik penanda sketsa sebuah fungsi dan menyebutkan "
        "alat yang dipakai mencari masing-masing.",
        [
            "Enam penanda: titik potong sumbu, titik kritis, titik belok, asimtot, titik ujung "
            "domain, dan titik lubang",
            "Alat pencari tiap penanda: penyelesaian f = 0, f′ = 0, f″ = 0, dan pemeriksaan domain",
            "Urutan pencarian yang menghindarkan pekerjaan berulang",
        ],
        "Titik penanda sketsa adalah titik yang mengubah bentuk atau arah kurva, sehingga wajib "
        "diketahui sebelum kurva digambar. Titik itu meliputi titik potong sumbu, titik kritis, "
        "titik belok, asimtot, titik ujung domain, dan titik lubang.",
        "Pertama tetapkan domain dan titik terlarangnya, lalu cari titik potong sumbu dengan "
        "menyelesaikan f(x) = 0 dan f(0), kemudian cari titik kritis dari f′ = 0, titik belok dari "
        "f″ = 0, dan asimtot dari pemeriksaan limit, misalnya f(x) = x³ − 3x memberi penanda di "
        "x = 0, ±1, dan ±√3.",
        "Contoh: f(x) = x³ − 3x mempunyai titik potong sumbu di x = 0 dan x = ±√3, titik kritis di "
        "x = ±1, serta titik belok di x = 0. Latihan: daftarkan titik penanda f(x) = x⁴ − 4x² "
        "beserta alat yang dipakai mencarinya.",
        "Pendaftaran ini menghasilkan daftar, bukan gambar; penggabungan seluruh penanda menjadi "
        "kurva dikerjakan pada Bab 5, dan pencarian asimtot secara rinci menjadi isi Bab 6 sampai "
        "Bab 8.",
        "Daftar ini menetapkan urutan kerja Bab 2 sampai Bab 4 dan dipakai kembali pada kerangka "
        "Bab 5 serta verifikasi Bab 20.",
        "Mencari titik potong sumbu lebih dahulu untuk fungsi rasional, sehingga menghabiskan waktu "
        "pada persamaan yang tidak perlu karena domainnya belum ditetapkan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 daftar penanda pada "
        "sketsa kurva.",
    ),
    s(
        "Domain, titik terlarang, dan pengaruhnya pada gambar",
        "Pembaca mampu menetapkan domain sebuah fungsi lebih dahulu dan menandai titik terlarang "
        "sebagai batas yang tidak boleh dilewati kurva.",
        [
            "Penetapan domain dari penyebut, akar, dan logaritma",
            "Penandaan titik terlarang sebagai garis putus-putus pada kerangka gambar",
            "Akibat titik terlarang pada kesimpulan tentang kemonotonan dan ekstrem",
        ],
        "Titik terlarang adalah bilangan yang tidak termasuk domain, misalnya penyebut nol, isi akar "
        "genap negatif, atau argumen logaritma tak positif. Titik itu digambarkan sebagai garis "
        "bantu putus-putus, bukan sebagai bagian kurva.",
        "Pertama periksa penyebut, isi akar, dan argumen logaritma, lalu tulis domain sebagai "
        "gabungan selang, kemudian tandai titik terlarang pada kerangka gambar, misalnya "
        "f(x) = ln(x − 2) berdomain x > 2 sehingga garis x = 2 menjadi batas kiri gambar.",
        "Contoh: f(x) = (x + 1)/(x − 3) berdomain x ≠ 3 sehingga garis putus-putus di x = 3 menjadi "
        "batas yang tidak pernah dilewati kurva. Latihan: tentukan domain f(x) = √(4 − x²) + "
        "1/(x − 1) dan tandai titik terlarangnya.",
        "Penetapan domain di sini hanya dipakai sebagai kerangka gambar; pembacaan perilaku fungsi "
        "di dekat titik terlarang secara rinci menjadi isi Bab 8.",
        "Domain ini sudah dibangun pada Buku 01 Bab 11 dan dipakai ulang pada Bab 9 serta Bab 14.",
        "Menggambar kurva melewati garis titik terlarang karena titik itu tidak ditandai lebih "
        "dahulu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "penetapan domain pada sketsa.",
    ),
    s(
        "Menyusun tabel tanda gabungan f′ dan f″",
        "Pembaca mampu menyusun satu tabel yang memuat selang, tanda f′, tanda f″, dan bentuk ruas "
        "kurva pada tiap selang, lalu memakainya sebagai rencana gambar.",
        [
            "Susunan kolom tabel: selang, titik uji, tanda f′, tanda f″, bentuk ruas",
            "Empat kemungkinan bentuk ruas: naik cekung ke atas, naik cekung ke bawah, turun "
            "cekung ke atas, turun cekung ke bawah",
            "Pembacaan tabel sebagai rencana gambar sebelum satu pun ruas digambar",
        ],
        "Tabel tanda gabungan adalah tabel yang memuat tanda f′ dan f″ pada setiap selang di antara "
        "titik penanda. Kombinasi kedua tanda menetapkan bentuk ruas kurva: naik atau turun, "
        "sekaligus cekung ke atas atau ke bawah.",
        "Pertama susun seluruh titik penanda secara menaik, lalu bentuk selang di antaranya, "
        "kemudian isi tanda f′ dan f″ di tiap selang, dan terakhir terjemahkan pasangan tanda itu "
        "menjadi bentuk ruas, misalnya f(x) = x³ − 3x memberi selang (−∞, −1) naik cekung ke bawah.",
        "Contoh: untuk f(x) = x³ − 3x, tabelnya memuat selang (−∞, −1) naik cekung ke bawah, "
        "(−1, 0) turun cekung ke bawah, (0, 1) turun cekung ke atas, dan (1, ∞) naik cekung ke "
        "atas. Latihan: susun tabel tanda untuk f(x) = x⁴ − 4x².",
        "Tabel ini hanya memuat tanda dan bentuk ruas; penggabungannya menjadi kurva utuh dikerjakan "
        "pada Bab 5, dan penentuan titik belok secara rinci menjadi isi Bab 4 serta Bab 12.",
        "Tabel gabungan menjadi alat utama Bab 5 dan Bab 20, dan memakai tanda f′ dari Bab 3 serta "
        "tanda f″ dari Bab 4.",
        "Mengisi tabel hanya dengan tanda f′ lalu menebak kelengkungan dari gambar yang sudah "
        "terbentuk lebih dahulu, padahal kedua tanda itu saling bebas.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.2 tabel tanda pada "
        "analisis bentuk grafik.",
    ),
    s(
        "Membaca fungsi dari grafik turunannya",
        "Pembaca mampu menyimpulkan letak ekstrem dan selang kemonotonan sebuah fungsi hanya dari "
        "grafik turunannya, tanpa mengetahui rumus fungsinya.",
        [
            "Pembacaan titik potong grafik f′ dengan sumbu x sebagai titik kritis f",
            "Pembacaan tanda f′ di atas dan di bawah sumbu x sebagai arah fungsi f",
            "Pembacaan puncak grafik f′ sebagai titik belok f",
        ],
        "Grafik turunan adalah gambar f′ terhadap x. Titik potongnya dengan sumbu x menandai tempat "
        "f mendatar, tandanya menandai arah f, dan nilai ekstremnya menandai tempat f berbelok "
        "kelengkungannya.",
        "Pertama tandai titik potong grafik f′ dengan sumbu x, lalu baca tandanya di antara titik "
        "itu, kemudian cari puncak dan lembah grafik f′ sebagai calon titik belok f, misalnya grafik "
        "f′ yang positif di (−2, 1) dan negatif di luar selang itu menunjukkan f naik pada (−2, 1).",
        "Contoh: bila grafik f′ memotong sumbu x di x = −2 dan x = 1 dengan puncak di x = 0, maka f "
        "mempunyai maksimum di x = 1, minimum di x = −2, dan titik belok di x = 0. Latihan: dari "
        "grafik f′ yang selalu positif, simpulkan bentuk f dan sebutkan ada tidaknya ekstrem.",
        "Pembacaan ini berhenti pada sifat f; nilai f sendiri tidak dapat dibaca dari grafik f′ "
        "karena penambahan konstanta tidak mengubah turunannya, dan bahan integral yang menjelaskan "
        "hal itu berada di luar rumpun ini.",
        "Subbab ini memakai keterampilan membaca grafik Buku 02 Bab 2 dan menjadi latihan pertama "
        "membalik arah pembacaan.",
        "Menyimpulkan nilai maksimum f dari puncak grafik f′, padahal puncak f′ hanya menandai titik "
        "belok f, bukan nilai terbesarnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 membaca grafik turunan.",
    ),
)
