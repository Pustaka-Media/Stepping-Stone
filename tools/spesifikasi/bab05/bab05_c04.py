# -*- coding: utf-8 -*-
"""bab05_c04.py — Bab 4 Buku 05: Optimasi pada Interval Tertutup."""

from _umum import bab, s
from bab05.bab05_x_a3 import A3_C4

BAB = bab(
    "Optimasi pada Interval Tertutup",
    "Bab ini menyusun prosedur baku yang paling banyak dipakai dalam soal optimasi: nilai "
    "fungsi dibandingkan di titik kritis interior dan di kedua ujung selang, sehingga "
    "jawaban akhir adalah yang terbesar atau terkecil di antara semua calon. Analisis "
    "perilaku ujung selang tak berhingga dan bentuk kurva tidak digarap di sini karena "
    "menjadi milik Buku 06 Bab 16.",
    s(
        "Prosedur membandingkan nilai di titik kritis dan titik ujung",
        "Pembaca mampu menjalankan prosedur tiga langkah secara lengkap, yaitu mendaftar "
        "calon, menghitung nilai fungsi, dan memilih nilai terbesar atau terkecil beserta "
        "titiknya.",
        [
            "Langkah satu: daftar titik kritis interior beserta titik ujung selang",
            "Langkah dua: hitung f di setiap calon secara terpisah dan catat satuannya",
            "Langkah tiga: pilih nilai terbesar dan terkecil, lalu sebutkan titik tempat nilai "
            "itu dicapai",
        ],
        "Metode selang tertutup adalah prosedur mencari nilai maksimum dan minimum global "
        "fungsi kontinu pada selang tertutup dengan membandingkan nilai fungsi di titik "
        "kritis dan di kedua titik ujung.",
        "Pertama pastikan f kontinu pada [a, b], lalu susun daftar calon yang berisi a, b, "
        "dan seluruh titik kritis di (a, b), kemudian hitung nilai fungsi di tiap calon dan "
        "pilih yang terbesar serta terkecil, misalnya f(x) = x³ − 3x pada [−2, 3] menghasilkan "
        "daftar calon −2, −1, 1, 3 dengan nilai −2, 2, −2, 18 sehingga maksimum global 18 di "
        "x = 3 dan minimum global −2 di x = −2 dan x = 1.",
        "Contoh: f(x) = x³ − 3x pada [−2, 3] memberi maksimum 18 di x = 3 dan minimum −2 di "
        "x = −2 serta x = 1. Latihan: cari nilai maksimum dan minimum f(x) = x² − 4x + 3 "
        "pada [0, 3], yang memberi f′(x) = 2x − 4 dengan calon x = 2, sehingga nilai di 0, 2, "
        "dan 3 berturut-turut 3, −1, dan 0.",
        "Prosedur ini terbatas pada selang tertutup dan fungsi yang kontinu di sana; selang "
        "terbuka dan selang tak berhingga memerlukan pemeriksaan ujung yang menjadi isi "
        "Subbab C dan D, sedangkan analisis limit di ujung tak hingga menjadi milik Buku 06 "
        "Bab 16.",
        "Prosedur ini merangkum alat Bab 2 dan Bab 3 dan menjadi tulang punggung seluruh "
        "penerapan Bab 7 sampai Bab 13; syarat keberadaannya dijamin oleh teorema pada Bab 1 "
        "Subbab D.",
        "Membandingkan hanya titik kritis lalu melupakan titik ujung, sehingga jawaban "
        "terbesar pada selang tertutup sering tidak ditemukan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.1 metode selang tertutup.",
    ),
    s(
        "Menyusun fungsi sasaran satu peubah dari kendala soal cerita",
        "Pembaca mampu mengubah soal cerita berselang tertutup menjadi fungsi satu peubah "
        "beserta selang tertutupnya, dengan memakai hubungan kendala untuk menghapus peubah "
        "yang berlebih.",
        [
            "Pemilihan peubah keputusan dan penulisan kendala sebagai persamaan",
            "Penghapusan peubah kedua melalui substitusi kendala ke dalam fungsi sasaran",
            "Penetapan selang tertutup dari batas fisis soal, misalnya panjang tidak negatif",
        ],
        "Fungsi sasaran satu peubah adalah fungsi yang seluruhnya dinyatakan dalam satu "
        "lambang saja setelah kendala dipakai. Selang tertutup soal adalah batas nilai yang "
        "masih masuk akal secara fisis maupun geometris.",
        "Pertama tulis fungsi sasaran dua peubah beserta persamaan kendalanya, lalu nyatakan "
        "satu peubah dari kendala dan substitusikan sehingga fungsi sasaran tinggal satu "
        "peubah, kemudian tetapkan batas peubah dari keadaan fisis, misalnya pagar keliling "
        "40 m memberi L(x) = x(20 − x) dengan 0 ≤ x ≤ 20.",
        "Contoh: selembar karton 12 cm × 12 cm dipotong persegi bersisi x cm di keempat "
        "sudutnya lalu dilipat menjadi kotak, sehingga V(x) = x(12 − 2x)² dengan "
        "0 ≤ x ≤ 6. Latihan: sebuah tabung tanpa tutup bervolume 1.000 cm³; tuliskan luas "
        "bahannya sebagai fungsi jari-jari r, yaitu A(r) = πr² + 2000/r dengan r > 0.",
        "Penyusunan berhenti pada fungsi dan selangnya; penyelesaiannya dikerjakan pada "
        "Subbab C dan pada Bab 7 buku ini, sedangkan kendala yang tidak dapat dihapus menjadi "
        "isi Bab 14 dan Bab 15.",
        "Kemampuan menyusun fungsi ini melanjutkan Bab 1 Subbab A dan menjadi prasyarat "
        "seluruh soal terapan Bab 7 sampai Bab 13.",
        "Menetapkan selang yang terlalu lebar sehingga memuat nilai yang tidak mungkin "
        "secara geometris, misalnya x = 7 pada karton 12 cm yang hanya menyisakan sisi "
        "negatif.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 penyusunan fungsi "
        "sasaran.",
    ),
    s(
        "Optimasi pada selang setengah terbuka dan terbuka",
        "Pembaca mampu menangani selang yang salah satu atau kedua ujungnya tidak termasuk, "
        "dengan memeriksa nilai limit di ujung itu sebagai pembanding.",
        [
            "Perlakuan ujung terbuka: nilai fungsi di ujung tidak boleh diambil, hanya "
            "limitnya",
            "Contoh kotak bervolume dengan syarat x > 0 yang ujungnya tidak boleh dipakai",
            "Penentuan ada tidaknya nilai ekstrem pada selang terbuka",
        ],
        "Selang setengah terbuka adalah selang yang salah satu ujungnya tidak termasuk, "
        "misalnya (0, 6]. Pada selang semacam itu ekstrem global dapat tidak ada walaupun "
        "fungsi kontinu di seluruh titiknya.",
        "Pertama hitung titik kritis interior seperti biasa, lalu hitung limit fungsi di ujung "
        "yang terbuka, kemudian simpulkan nilai terbaik hanya bila nilai itu tercapai di titik "
        "kritis interior, misalnya V(x) = x(12 − 2x)² pada 0 < x < 6 mencapai maksimum "
        "V(2) = 128 di dalam selang sehingga kesimpulannya sah.",
        "Contoh: V(x) = x(12 − 2x)² pada 0 ≤ x ≤ 6 memberi maksimum 128 cm³ di x = 2; bila "
        "syaratnya diubah menjadi 0 < x < 6, maksimum tetap ada karena tercapai di dalam. "
        "Latihan: tentukan maksimum f(x) = x(10 − x) pada 0 < x < 10 dan jelaskan mengapa "
        "jawabannya sah.",
        "Pemeriksaan ujung terbuka di sini memakai limit hingga; perilaku menuju tak hingga "
        "pada selang tak berbatas diserahkan ke Subbab D dan ke Buku 06 Bab 16.",
        "Subbab ini melengkapi prosedur Subbab A untuk selang yang tidak tertutup, dan "
        "keterampilan menghitung limit di ujung sudah dibangun pada Buku 03 Bab 12.",
        "Mengambil nilai fungsi di ujung terbuka sebagai jawaban, padahal titik itu bukan "
        "anggota domain.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.1 catatan tentang selang buka.",
    ),
    s(
        "Perilaku ujung selang tak berhingga dalam soal optimasi",
        "Pembaca mampu memutuskan ada tidaknya nilai ekstrem pada selang tak berhingga dengan "
        "membandingkan nilai di titik kritis terhadap kecenderungan fungsi di ujung, tanpa "
        "menggambar kurvanya lebih dahulu.",
        [
            "Perbandingan nilai titik kritis dengan kecenderungan nilai fungsi di ujung, "
            "misalnya menuju nol atau menuju tak hingga",
            "Contoh fungsi yang punya maksimum global tanpa batas domain, yaitu "
            "f(x) = x e^{−x}",
            "Pernyataan kesimpulan yang menyebut alasan tidak adanya nilai ekstrem",
        ],
        "Selang tak berhingga adalah selang yang salah satu ujungnya berupa ∞ atau −∞. Pada "
        "selang semacam itu nilai ekstrem global hanya ada bila fungsi tidak melampaui nilai "
        "di titik kritisnya ketika x menjauh.",
        "Pertama cari titik kritis dan nilainya, lalu periksa kecenderungan f(x) ketika x "
        "menuju ∞ dan −∞, kemudian simpulkan nilai terbesar hanya bila kecenderungan itu tidak "
        "melampaui nilai titik kritis, misalnya f(x) = x e^{−x} pada x ≥ 0 memberi "
        "f′(x) = e^{−x}(1 − x) sehingga maksimum f(1) = e^{−1} ≈ 0,368.",
        "Contoh: f(x) = x e^{−x} pada x ≥ 0 mencapai maksimum 0,368 di x = 1 dan nilai di "
        "ujung kanan menuju 0, sedangkan f(x) = x³ tidak punya maksimum karena nilainya "
        "membesar tanpa batas. Latihan: tentukan ada tidaknya nilai maksimum f(x) = ln x / x "
        "pada x > 0.",
        "Pembandingan di sini berhenti pada kecenderungan yang sudah dikenal; penentuan "
        "asimtot dan analisis limit secara sistematis menjadi milik Buku 06 Bab 6 sampai "
        "Bab 8.",
        "Subbab ini menjembatani prosedur selang tertutup ke Bab 6, dan bahan limit di tak "
        "hingga yang dipakai sudah dibangun pada Buku 03 Bab 12.",
        "Menyimpulkan bahwa titik kritis selalu menjadi maksimum global pada selang tak "
        "berhingga, padahal fungsi seperti x³ tidak punya maksimum.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.3 optimasi global.",
    ),
    s(
        "Kasus batas: titik kritis di luar selang yang diberikan",
        "Pembaca mampu mengenali bahwa titik kritis dapat jatuh di luar selang soal, sehingga "
        "jawaban hanya ditentukan oleh titik ujung dan titik kritis di dalam selang.",
        [
            "Pemeriksaan keanggotaan titik kritis pada selang sebelum nilainya dihitung",
            "Contoh fungsi yang titik kritisnya di luar selang sehingga nilainya monoton",
            "Akibatnya pada penyusunan kalimat jawaban: hanya calon yang sah boleh dilaporkan",
        ],
        "Titik kritis di luar selang adalah bilangan c dengan f′(c) = 0 tetapi c bukan anggota "
        "[a, b]. Titik semacam itu tidak boleh dipakai sebagai calon jawaban karena fungsi "
        "tidak pernah dinilai di sana.",
        "Pertama cari seluruh titik kritis fungsi, lalu saring yang terletak di dalam [a, b] "
        "saja, kemudian hitung nilai fungsi di calon yang tersisa bersama kedua ujung, "
        "misalnya f(x) = x³ − 12x pada [1, 3] memberi f′(x) = 3(x − 2)(x + 2) sehingga hanya "
        "x = 2 yang masuk selang.",
        "Contoh: f(x) = x³ − 12x pada [1, 3] mempunyai calon 1, 2, 3 dengan nilai −11, −16, "
        "−9 sehingga minimum −16 di x = 2 dan maksimum −9 di x = 3. Latihan: cari nilai "
        "maksimum dan minimum f(x) = x³ − 3x pada [2, 4] dan perhatikan bahwa titik kritis "
        "−1 serta 1 tidak dapat dipakai.",
        "Penyaringan ini hanya menolak calon di luar selang; perilaku fungsi di luar selang "
        "tetap tidak dibahas, dan pembacaannya sebagai grafik menjadi milik Buku 06.",
        "Subbab ini menutup Bab 4 dengan menegaskan bahwa daerah layak yang benar adalah "
        "setengah pekerjaan, sebagaimana sudah dirumuskan pada Bab 1 Subbab A.",
        "Menghitung nilai fungsi di titik kritis luar selang lalu membandingkannya, sehingga "
        "jawaban yang dilaporkan bukan nilai pada daerah soal.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 langkah metode selang "
        "tertutup.",
    ),
    A3_C4,
)
