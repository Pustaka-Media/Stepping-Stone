# -*- coding: utf-8 -*-
"""bab22_c12.py — Bab 12 Buku 22: Gradien sebagai Medan Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 gradien sebagai medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 medan gradien."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Gradient Fields*."

BAB = bab(
    "Gradien sebagai Medan Vektor (Tinjauan Buku 17)",
    "Bab ini mengulang gradien sebagai contoh medan yang berasal dari fungsi skalar.",
    "Tanpa uji konservatif dan tanpa potensial skalar sebagai topik utama; keduanya ada pada Buku 25.",
    s(
        "Pembentukan medan gradien",
        "Pembaca mampu membentuk medan gradien, lalu menyebutkan fungsi pembangkitnya.",
        ["∇f = ⟨f_x, f_y, f_z⟩", "Fungsi skalar pembangkit", "Contoh f = x² y + z"],
        "Medan gradien dibentuk dengan menyusun ketiga turunan parsial fungsi skalarnya. Fungsi skalar itu disebut pembangkit "
        "medan gradien.",
        "Pertama hitung turunan parsial terhadap x, y, dan z, lalu susun vektornya, kemudian periksa peubahnya, misalnya "
        "f = x² y + z.",
        "Contoh: f = x² y + z menghasilkan ∇f = ⟨2x y, x², 1⟩. Latihan: bentuk medan gradien f = x y z.",
        "Pembahasan tidak membahas gradien pada koordinat lengkung; bentuknya selalu komponen kartesius.",
        "Subbab ini memakai gradien Buku 17 Bab 2 dan komponen medan Bab 11.",
        "Menurunkan terhadap peubah yang salah, sehingga komponen medan tertukar.",
        S1,
    ),
    s(
        "Gradien tegak lurus kurva aras",
        "Pembaca mampu menunjukkan ketegaklurusan gradien terhadap kurva aras, lalu memakainya untuk menentukan normal.",
        ["Kurva aras f = k", "Gradien sebagai normal kurva aras", "Contoh f = x² + y²"],
        "Gradien di setiap titik tegak lurus kurva aras yang melalui titik itu. Karena itu gradien dapat dipakai sebagai vektor "
        "normal kurva aras.",
        "Pertama pilih satu kurva arasnya, lalu hitung gradien pada satu titik di kurva itu, kemudian periksa ketegaklurusannya "
        "terhadap garis singgungnya, misalnya f = x² + y².",
        "Contoh: f = x² + y² pada (1, 1) memberi gradien ⟨2, 2⟩ yang tegak lurus kurva aras x + y = 2. Latihan: tentukan normal "
        "kurva aras f = x y di titik (2, 1).",
        "Pembahasan tidak membahas normal permukaan aras tiga dimensi secara rinci; bentuk itu muncul pada Buku 17 Bab 4.",
        "Subbab ini memakai Subbab A dan garis singgung Buku 16 Bab 5.",
        "Memakai gradien sebagai arah garis singgung, padahal arahnya tegak lurus.",
        S2,
    ),
    s(
        "Arah kenaikan dan penurunan terbesar",
        "Pembaca mampu menentukan arah kenaikan terbesar, lalu menghitung laju perubahannya.",
        ["Arah gradien sebagai kenaikan terbesar", "Laju perubahan sebesar ‖∇f‖", "Contoh f = x² + y²"],
        "Fungsi skalar naik paling cepat pada arah gradiennya dengan laju sebesar panjang gradien. Arah sebaliknya memberi "
        "penurunan terbesar.",
        "Pertama hitung gradiennya, lalu tentukan arahnya, kemudian hitung panjangnya sebagai laju, misalnya f = x² + y² pada "
        "(1, 2).",
        "Contoh: f = x² + y² pada (1, 2) memberi gradien ⟨2, 4⟩ dengan laju kenaikan 4,47 per satuan panjang. Latihan: tentukan "
        "arah penurunan terbesar di titik yang sama.",
        "Pembahasan tidak membahas arah turunan berarah pada sudut sembarang; bentuk itu ada pada Buku 17 Bab 3.",
        "Subbab ini memakai Subbab A dan panjang vektor Bab 1.",
        "Menganggap arah penurunan terbesar tegak lurus gradien, padahal arahnya berlawanan.",
        S3,
    ),
    s(
        "Medan gradien yang seragam dan yang berputar",
        "Pembaca mampu membedakan medan gradien seragam dari medan gradien berputar, lalu memberi contoh masing-masing.",
        ["Gradien fungsi linear memberi medan tetap", "Gradien fungsi kuadrat memberi medan berpusat", "Contoh dua fungsi"],
        "Gradien fungsi linear berupa medan tetap, sedangkan gradien fungsi kuadrat berpusat berupa medan radial. Bentuk medan "
        "gradien mengikuti bentuk fungsi pembangkitnya.",
        "Pertama kenali derajat fungsi pembangkitnya, lalu hitung gradiennya, kemudian periksa pola medannya, misalnya f = 2x + 3y "
        "dan f = x² + y².",
        "Contoh: f = 2x + 3y memberi medan tetap ⟨2, 3⟩, sedangkan f = x² + y² memberi medan radial ⟨2x, 2y⟩. Latihan: tentukan "
        "pola medan gradien f = x² − y².",
        "Pembahasan tidak membahas fungsi pembangkit berderajat tinggi; contoh dibatasi derajat satu dan dua.",
        "Subbab ini memakai Subbab A dan medan radial Bab 11.",
        "Menganggap setiap medan berpusat pasti medan gradien tanpa memeriksa fungsinya.",
        S1,
    ),
    s(
        "Kasus batas: medan yang tampak gradien tetapi bukan",
        "Pembaca mampu memeriksa calon medan gradien, lalu menolaknya dengan uji silang turunan.",
        ["Uji turunan silang", "Medan berputar yang gagal uji", "Contoh F = ⟨−y, x⟩"],
        "Medan yang tampak sederhana belum tentu medan gradien. Uji turunan silang memeriksa kesamaan turunan campuran, dan medan "
        "berputar biasanya gagal pada uji itu.",
        "Pertama anggap medan itu gradien, lalu samakan komponennya dengan turunan parsial, kemudian uji kesamaan turunan "
        "silangnya, misalnya F = ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ gagal uji karena turunan P terhadap y bernilai −1 sedangkan turunan Q terhadap x bernilai 1. Latihan: "
        "uji F = ⟨2x y, x²⟩.",
        "Pembahasan tidak membahas uji pada daerah berlubang; syarat daerah terhubung sederhana dibahas pada Buku 25.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian gradien.",
        "Menerima medan sebagai gradien hanya karena komponennya tampak rapi.",
        S2,
    ),
)
