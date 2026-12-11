# -*- coding: utf-8 -*-
"""bab28_c15.py — Bab 15 Buku 28: Latihan Pemilihan Teorema."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 latihan pemilihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 soal pemilihan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Choosing the Theorem*."

BAB = bab(
    "Latihan Pemilihan Green, Stokes, atau Gauss",
    "Bab ini melatih memilih teorema yang tepat dari bentuk masalah sebelum perhitungan dimulai.",
    "Tanpa soal yang memerlukan dua teorema sekaligus; bentuk itu dibahas pada latihan lintas topik berikutnya.",
    s(
        "Membaca wilayah soal sebelum menghitung",
        "Pembaca mampu membaca wilayah, lalu memilih teorema yang sesuai.",
        ["Wilayah bidang, permukaan, dan volume", "Batas yang menyertainya", "Contoh tiga bentuk soal"],
        "Pemilihan teorema dimulai dari pembacaan wilayah soal beserta batasnya. Langkah itu dijalankan sebelum menghitung apa pun.",
        "Pertama baca wilayahnya, lalu tentukan batasnya, kemudian pilih teoremanya, misalnya tiga bentuk soal.",
        "Contoh: wilayah bidang berbatas kurva memakai Green, permukaan berbatas kurva ruang memakai Stokes. Latihan: pilih teorema "
        "untuk volume berbatas bola.",
        "Pembahasan tidak membahas soal dengan wilayah tidak jelas; wilayah selalu dinyatakan.",
        "Subbab ini memakai Subbab A Bab 12 dan Subbab A Buku 27 Bab 15.",
        "Memilih teorema dari bentuk medannya saja tanpa membaca wilayahnya.",
        S1,
    ),
    s(
        "Membaca besaran yang ditanyakan",
        "Pembaca mampu membaca besaran, lalu menentukan bentuk teorema yang dipakai.",
        ["Sirkulasi dan fluks", "Kerja sepanjang lintasan", "Contoh tiga besaran"],
        "Besaran yang ditanyakan menentukan bentuk teorema: sirkulasi memakai curl, sedangkan fluks memakai divergensi. Pembacaan itu "
        "melengkapi pembacaan wilayah.",
        "Pertama kenali besarannya, lalu pilih bentuknya, kemudian susun integrannya, misalnya tiga besaran berbeda.",
        "Contoh: soal kerja pada lintasan terbuka tidak memerlukan teorema, sedangkan soal sirkulasi memerlukan bentuk curl. Latihan: "
        "tentukan bentuk untuk soal fluks keluar kubus.",
        "Pembahasan tidak membahas besaran lain seperti massa jenis; latihan dibatasi besaran vektor.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 2.",
        "Memakai bentuk curl untuk besaran fluks yang memerlukan divergensi.",
        S2,
    ),
    s(
        "Memeriksa kelayakan syarat teorema",
        "Pembaca mampu memeriksa syarat, lalu menolak teorema yang tidak layak.",
        ["Kontinuitas medan", "Ketertutupan atau kebukaan batas", "Contoh permukaan berlubang"],
        "Teorema yang dipilih harus layak menurut syaratnya. Pemeriksaan syarat mencegah pemilihan teorema yang tampak cocok tetapi "
        "tidak berlaku.",
        "Pertama periksa syaratnya, lalu putuskan kelayakannya, kemudian pilih alternatifnya, misalnya permukaan berlubang.",
        "Contoh: permukaan berlubang pada soal fluks memerlukan penutup tambahan lebih dulu. Latihan: periksa kelayakan soal pada "
        "cakram terbuka.",
        "Pembahasan tidak membahas penanganan syarat secara rinci; bentuknya ada pada Bab 6.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 5.",
        "Memakai teorema Gauss pada permukaan yang berlubang.",
        S3,
    ),
    s(
        "Peta pemilihan tiga tingkat",
        "Pembaca mampu menjalankan peta, lalu memutuskan teorema pada satu soal.",
        ["Wilayah, besaran, syarat", "Urutan pemeriksaan", "Contoh soal lengkap"],
        "Peta pemilihan memeriksa wilayah, lalu besaran, kemudian syarat. Urutan itu menghasilkan pilihan teorema yang dapat "
        "dipertanggungjawabkan.",
        "Pertama periksa wilayahnya, lalu besarannya, kemudian syaratnya, misalnya soal lengkap.",
        "Contoh: soal fluks pada kubus tertutup memenuhi ketiga tingkat sehingga teorema Gauss dipilih. Latihan: putuskan teorema untuk "
        "soal sirkulasi pada kurva ruang.",
        "Pembahasan tidak membahas penilaian beban hitung; pemilihan didasarkan pada kelayakan.",
        "Subbab ini memakai Subbab A sampai C dan peta Bab 12.",
        "Memeriksa syarat lebih dulu tanpa membaca besaran yang ditanyakan.",
        S1,
    ),
    s(
        "Kasus batas: soal yang tidak memerlukan teorema",
        "Pembaca mampu mengenali soal semacam itu, lalu menghitung langsung.",
        ["Lintasan terbuka pada medan sederhana", "Wilayah tanpa batas tertutup", "Contoh dua soal"],
        "Sebagian soal tidak memerlukan teorema karena lintasannya terbuka dan medannya sederhana. Soal semacam itu dihitung langsung "
        "agar tidak menambah pekerjaan.",
        "Pertama periksa wilayahnya, lalu nilai kesulitan langsungnya, kemudian putuskan pemakaian teorema, misalnya dua soal.",
        "Contoh: kerja pada ruas lurus dengan medan tetap dihitung langsung dengan hasil kali titik. Latihan: putuskan untuk medan "
        "⟨x, y, z⟩ pada ruas lurus.",
        "Pembahasan tidak membahas soal yang tampak sederhana tetapi wilayahnya rumit; bentuk itu dihitung dengan teorema.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan pemilihan.",
        "Memaksakan teorema pada soal yang lebih cepat dihitung langsung.",
        S2,
    ),
)
