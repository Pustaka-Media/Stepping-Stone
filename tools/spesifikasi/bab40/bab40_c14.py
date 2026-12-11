# -*- coding: utf-8 -*-
"""bab40_c14.py — Bab 14 Buku 40: Analisis Sensitivitas Model terhadap Parameter."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan laju perubahan relatif."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan sensitivitas."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Sensitivity Analysis*, turunan dan elastisitas."
S4 = "Paul's Online Math Notes, *Calculus — Related Rates*, gagasan laju perubahan relatif."

BAB = bab(
    "Analisis Sensitivitas Model terhadap Parameter",
    "Bab ini mengukur seberapa besar hasil model berubah ketika parameternya digeser, dengan sensitivitas dinyatakan lewat turunan "
    "atau elastisitas, serta membedakan data latih dari data pemeriksaan.",
    "Pembahasan dibatasi pada pergeseran satu parameter pada satu waktu. Analisis gabungan beberapa parameter tidak dibahas.",
    s(
        "Turunan sebagai ukuran sensitivitas",
        "Pembaca mampu memakai turunan sebagai ukuran sensitivitas.",
        ["Turunan terhadap parameter", "Satuan hasil per satuan parameter", "Tafsiran"],
        "Sensitivitas dapat diukur dari turunan hasil model terhadap parameter. Nilainya menyatakan tambahan hasil untuk satu "
        "satuan tambahan parameternya.",
        "Turunkan hasil modelnya terhadap parameter, hitung nilainya pada parameter terkalibrasi, lalu tafsirkan hasilnya.",
        "Contoh: model biaya 50 ditambah 3 kali jumlah memiliki sensitivitas 3 terhadap tarif dan 100 terhadap jumlah pada seratus "
        "satuan. Latihan: hitung sensitivitas model biaya Bab 10 terhadap jumlah pada dua ratus satuan.",
        "Pembahasan tidak membahas turunan kedua; sensitivitas orde pertama dipakai.",
        "Subbab ini melanjutkan kalibrasi Bab 9 dan menjadi ukuran pertama.",
        "Menghitung sensitivitas dengan membagi perubahan hasil tanpa menyebut besarnya pergeseran parameter.",
        S3,
    ),
    s(
        "Elastisitas dan perubahan relatif",
        "Pembaca mampu menghitung elastisitas hasil terhadap parameter.",
        ["Perbandingan relatif", "Tanpa satuan", "Pemakaian"],
        "Elastisitas membandingkan perubahan relatif hasil terhadap perubahan relatif parameter sehingga tidak bersatuan. Ukuran "
        "itu memudahkan perbandingan antarbesaran berbeda skala.",
        "Hitung turunannya, kalikan dengan nisbah parameter terhadap hasil, lalu tafsirkan nilainya.",
        "Contoh: biaya 350 pada seratus satuan dengan sensitivitas 3 memberi elastisitas sekitar 0,8571. Latihan: hitung "
        "elastisitas pada dua ratus satuan.",
        "Pembahasan tidak membahas elastisitas ekonomi secara khusus; rumus umumnya dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi ukuran kedua.",
        "Menukar nisbah parameter terhadap hasil sehingga elastisitasnya terbalik.",
        S1,
    ),
    s(
        "Pergeseran parameter dan rentang hasil",
        "Pembaca mampu menaksir rentang hasil akibat pergeseran parameter.",
        ["Pergeseran kecil", "Penaksiran linear", "Batas keberlakuan"],
        "Untuk pergeseran kecil, perubahan hasil dapat ditaksir dari sensitivitasnya dikali besar pergeseran. Taksiran linear itu "
        "melemah untuk pergeseran besar.",
        "Tentukan besar pergeseran, kalikan dengan sensitivitasnya, lalu periksa apakah pergeserannya masih kecil.",
        "Contoh: kenaikan tarif sebesar 0,3 pada model biaya menambah biaya sekitar 30 untuk seratus satuan. Latihan: taksir "
        "tambahan biaya bila tarif naik 0,5.",
        "Pembahasan tidak membahas taksiran orde kedua; taksiran linear dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi penerapan.",
        "Memakai taksiran linear untuk pergeseran besar sehingga galatnya tidak terkendali.",
        S4,
    ),
    s(
        "Data latih dan data pemeriksaan",
        "Pembaca mampu membedakan data latih dari data pemeriksaan.",
        ["Data kalibrasi", "Data uji", "Pemeriksaan kejujuran"],
        "Data latih dipakai mengkalibrasi parameter, sedangkan data pemeriksaan dipakai menguji model pada data yang belum pernah "
        "dipakai. Pembedaan itu mencegah model tampak cocok hanya karena sudah disesuaikan pada data itu.",
        "Pisahkan datanya, kalibrasi pada data latih, lalu uji pada data pemeriksaan dan bandingkan galatnya.",
        "Contoh: model yang galatnya kecil pada data latih tetapi besar pada data pemeriksaan menandakan penyesuaian berlebihan. "
        "Latihan: bagi lima data menjadi data latih dan data pemeriksaan.",
        "Pembahasan tidak membahas pembagian data secara acak; pembagian sederhana dipakai.",
        "Subbab ini melanjutkan Subbab A sampai C dan verifikasi Bab 7.",
        "Menguji model pada data yang sama dengan data kalibrasinya lalu menyimpulkan model cocok.",
        S2,
    ),
    s(
        "Menyusun laporan sensitivitas",
        "Pembaca mampu menyusun laporan sensitivitas singkat.",
        ["Parameter paling berpengaruh", "Rentang hasil", "Peringatan"],
        "Laporan sensitivitas menyebutkan parameter yang paling berpengaruh, rentang hasil yang mungkin, dan peringatan bagi "
        "parameter yang harus diukur dengan teliti.",
        "Hitung sensitivitas tiap parameter, urutkan hasilnya, lalu susun laporannya beserta peringatannya.",
        "Contoh: parameter dengan elastisitas di atas satu perlu diukur lebih teliti karena perubahannya sangat memengaruhi hasil. "
        "Latihan: susun laporan untuk model aliran Bab 11.",
        "Pembahasan tidak membahas penganggaran pengukuran; peringatan ketelitian dipakai.",
        "Subbab ini menutup Bab 14 dan menyambung ke iterasi perbaikan Bab 15.",
        "Menyebut parameter berpengaruh tanpa menunjukkan ukuran sensitivitasnya.",
        S3,
    ),
)
