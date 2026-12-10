# -*- coding: utf-8 -*-
"""bab28_c08.py — Bab 8 Buku 28: Neraca Permukaan dan Sumber."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 tafsir sumber."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 neraca aliran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Balance of Sources*."

BAB = bab(
    "Neraca Permukaan dan Sumber dalam Volume",
    "Bab ini membaca selisih aliran keluar-masuk sebagai indikasi sumber atau serapan di dalam volume.",
    "Tanpa pembahasan kesetimbangan dinamis aliran; medan dianggap tetap.",
    s(
        "Neraca aliran keluar dan masuk",
        "Pembaca mampu menyusun neraca, lalu menafsirkan selisihnya.",
        ["Fluks keluar dan masuk", "Selisih sebagai sumber bersih", "Contoh medan dengan sumber tetap"],
        "Neraca aliran membandingkan fluks keluar dan fluks masuk pada permukaan tertutup. Selisih keduanya menunjukkan besar sumber "
        "bersih di dalam volume.",
        "Pertama hitung fluks keluar, lalu fluks masuk, kemudian selisihkan keduanya, misalnya medan dengan sumber tetap.",
        "Contoh: medan ⟨2x, 2y, 2z⟩ memberi selisih 6 kali volume sehingga sumbernya tersebar merata. Latihan: hitung untuk medan "
        "⟨x, y, z⟩ pada volume 2.",
        "Pembahasan tidak membahas aliran yang berubah terhadap waktu; medan pada contoh tetap.",
        "Subbab ini memakai Subbab B Bab 2 dan tafsir divergensi Buku 23 Bab 3.",
        "Menjumlahkan fluks keluar dan masuk sehingga neracanya tidak bermakna.",
        S1,
    ),
    s(
        "Volume tanpa sumber bersih",
        "Pembaca mampu menjelaskan hasil nol, lalu memakai kesetimbangan sumber dan serapan.",
        ["Sumber dan serapan yang seimbang", "Fluks total nol", "Contoh medan campuran"],
        "Volume dengan sumber dan serapan yang seimbang memberi fluks total nol meski ada aliran di dalamnya. Kesetimbangan itu "
        "dibaca dari divergensi yang rata-ratanya nol.",
        "Pertama hitung divergensinya, lalu periksa keseimbangannya, kemudian hitung fluksnya, misalnya medan campuran.",
        "Contoh: medan ⟨x, −y, 0⟩ berdivergensi nol sehingga fluksnya nol pada volume apa pun. Latihan: periksa medan ⟨2x, −2y, 0⟩.",
        "Pembahasan tidak membahas kesetimbangan pada volume yang tidak simetris; contoh memakai bentuk simetris.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 2.",
        "Menyimpulkan tidak ada aliran karena fluks totalnya nol.",
        S2,
    ),
    s(
        "Sumber terlokalisasi di dalam volume",
        "Pembaca mampu menaksir letak sumber, lalu menjelaskan pengaruhnya pada fluks.",
        ["Sumber kecil dengan divergensi besar", "Fluks yang tidak bergantung letak", "Contoh sumber di tengah"],
        "Sumber terlokalisasi memberi fluks total yang hanya bergantung kekuatannya, bukan letaknya di dalam volume. Sifat itu memudahkan "
        "penaksiran letak sumber dari data permukaan.",
        "Pertama hitung fluks totalnya, lalu bandingkan dua letak sumber, kemudian simpulkan ketergantungannya, misalnya sumber di "
        "tengah.",
        "Contoh: sumber dengan divergensi 10 pada volume kecil 0,1 memberi fluks 1 di mana pun letaknya. Latihan: hitung fluks untuk "
        "sumber berdivergensi 4 pada volume 0,5.",
        "Pembahasan tidak membahas rekonstruksi letak sumber secara rinci; penaksiran dibatasi pada kekuatannya.",
        "Subbab ini memakai Subbab A dan Subbab B serta Subbab E Bab 2.",
        "Menganggap fluks bergantung letak sumber di dalam volume.",
        S3,
    ),
    s(
        "Neraca pada volume berbentuk lempeng",
        "Pembaca mampu menghitung neraca, lalu menghubungkannya dengan bentuk Green.",
        ["Lempeng tipis sebagai volume", "Neraca sisi atas dan bawah", "Contoh lempeng datar"],
        "Pada volume berbentuk lempeng tipis, neraca permukaan mengecil menjadi neraca bidang yang setara dengan bentuk fluks teorema "
        "Green. Hubungan itu memperlihatkan kesatuan kedua teorema.",
        "Pertama hitung neraca sisi atas dan bawahnya, lalu bandingkan dengan bentuk Green, kemudian simpulkan kesesuaiannya, misalnya "
        "lempeng datar.",
        "Contoh: lempeng tipis dengan sumber tetap memberi neraca yang mendekati bentuk Green bidangnya. Latihan: periksa untuk lempeng "
        "dengan sumber nol.",
        "Pembahasan tidak membahas limit ketebalan secara formal; kesesuaian dijelaskan geometris.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 2.",
        "Mengabaikan sisi samping lempeng pada neracanya.",
        S1,
    ),
    s(
        "Kasus batas: neraca yang menyesatkan pada medan bersingularitas",
        "Pembaca mampu memeriksa singularitas, lalu menyesuaikan neracanya.",
        ["Sumber titik di dalam volume", "Divergensi nol di luar titik", "Contoh medan kebalikan jarak"],
        "Medan dengan sumber titik memiliki divergensi nol di luar titik itu sehingga neraca divergensinya tampak nol. Fluks "
        "sesungguhnya tetap sebesar kekuatan sumber titiknya.",
        "Pertama periksa singularitasnya, lalu hitung fluks langsung, kemudian bandingkan dengan neraca divergensinya, misalnya medan "
        "kebalikan jarak.",
        "Contoh: medan r/r³ memberi fluks 4π meski divergensinya nol di luar titik asal. Latihan: hitung fluks pada bola berjari-jari 3.",
        "Pembahasan tidak membahas bentuk delta Dirac; sumber titik dijelaskan melalui fluks langsung.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian neraca.",
        "Menyimpulkan tidak ada sumber karena neraca divergensinya nol.",
        S2,
    ),
)
