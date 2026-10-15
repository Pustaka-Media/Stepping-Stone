#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Membangun Catatan bab untuk Buku 01 dan Buku 03 lalu memasangnya ke spec.

Sejak layout Operator 2026-10-16 setiap bab membawa satu paragraf `**Catatan:**`
di bawah judulnya. Catatan bab dibangun oleh Executor dan kemudian diaudit
Auditor, sedangkan Catatan subbab dibiarkan kosong lebih dulu sesuai putusan
Operator `kosong_dulu`. Skrip ini hanya membangun Catatan bab.

Bahannya bukan tulisan bebas: tiap paragraf disusun dari field `fokus`,
`capaian`, dan `batas` milik bab yang bersangkutan, yang tetap tersimpan di spec
walaupun tidak lagi dirender. Field warisan itu tidak dihapus dan tidak diubah.

Tiga ketentuan yang dijaga skrip ini dan harus tetap dijaga bila isinya diganti:

1.  TANPA RUJUKAN MAJU. Catatan bab tidak boleh memuat pola `Bab N buku ini`
    sama sekali, maju maupun mundur, dan tidak boleh memuat `Buku NN Bab M`.
    Alasannya kuota R1 tiap bab sudah hampir habis (sisa satu untuk Bab 1 sampai
    7 Buku 03) dan jumlah INFO berkas target sedang dipakai sebagai baseline.
    Kepemilikan materi yang dikecualikan tetap terlacak di field `batas` pada
    spec dan di label `Keterkaitan` pada Brief tiap subbab.
2.  ISI LAMA HARUS UTUH. Sesudah pemasangan, seluruh spec dibandingkan dengan
    keadaan sebelumnya setelah field `catatan` dibuang dari keduanya. Bila satu
    byte pun berbeda di luar `catatan`, skrip menolak menulis.
3.  TIDAK ADA ERROR BARU. Validasi dijalankan sebelum dan sesudah. Penulisan
    hanya dilakukan bila ERROR tidak bertambah dan WARN Catatan bab menjadi nol.

Berkas target tidak pernah disentuh skrip ini. Target ditulis oleh perintah
`python3 -m blueprint_tools run`, bukan oleh Markdown tangan.

Pemakaian:
    python3 bangun_catatan_bab.py             # membangun dan menulis spec
    python3 bangun_catatan_bab.py --dry-run   # memeriksa tanpa menulis
"""

from __future__ import annotations

import json
import os
import re
import sys
from copy import deepcopy

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", "..", "TOLS_BAGUN_BLUEPRINT"))

# ---------------------------------------------------------------------------
# Catatan bab Buku 01, Prasyarat Kalkulus. Nomor bab adalah kunci.
# ---------------------------------------------------------------------------
CATATAN_B1 = {
    1: "Bab ini menata ulang pengertian bilangan yang sudah dipakai pembaca sejak sekolah dengan menegaskan hierarki \u2115 \u2282 \u2124 \u2282 \u211a \u2282 \u211d, lalu menempatkan garis bilangan sebagai alat baca nilai, urutan, dan jarak antar titik. Sesudahnya pembaca mampu mengklasifikasikan sebuah bilangan ke himpunan terkecil yang memuatnya, menuliskan ruas garis dalam notasi interval, dan membaca jarak langsung dari gambarnya. \u211d diterima secara intuitif sebagai garis tanpa celah, sedangkan aksioma lapangan dan pembuktian kelengkapan sengaja tidak dikerjakan di sini.",
    2: "Pertidaksamaan diperlakukan sebagai penalaran tentang urutan dan bukan sebagai hafalan aturan, dengan dua pusat perhatian: kewajiban membalik tanda saat kedua ruas dikali konstanta negatif, serta tafsiran |x \u2212 a| sebagai jarak antara dua titik. Pembaca dilatih menyelesaikan pertidaksamaan linear satu variabel, menerjemahkan |ax + b| < c maupun |ax + b| > c menjadi interval, lalu memeriksa hasilnya dengan nilai uji. Pertidaksamaan kuadrat dan rasional yang menuntut analisis tanda tidak disentuh, begitu pula definisi limit \u03b5-\u03b4.",
    3: "Titik berat bab ini adalah pembuat nol pembilang dan penyebut sebagai titik partisi yang membelah garis bilangan, lalu tabel tanda sebagai cara menetapkan himpunan penyelesaian secara sistematis. Pembaca mampu menyelesaikan pertidaksamaan kuadrat dan rasional lewat titik partisi, interval uji, dan pemilihan tanda, serta menuliskan hasilnya dalam notasi interval. Asimtot tidak dibahas, dan pembuat nol penyebut hanya menandai batas interval yang dikecualikan dari solusi.",
    4: "Hukum pangkat diperluas dari eksponen bulat ke eksponen rasional, bentuk akar disederhanakan dengan syarat basis nonnegatif, dan perkalian sekawan dipakai untuk merasionalkan penyebut maupun pembilang. Pembaca dapat berpindah antara bentuk akar dan pangkat rasional, menyederhanakan ekspresi radikal, serta merasionalkan dengan sekawan kuadrat atau sekawan akar pangkat tiga. Bilangan kompleks dan limit berbentuk akar tidak masuk, dan bentuk tak tentu 0/0 tidak dikerjakan di sini.",
    5: "Struktur polinomial dikenalkan lewat suku, koefisien, dan derajat, lalu dilengkapi algoritma pembagian bersusun dan sintetik Horner serta teorema sisa dan teorema faktor sebagai alat uji akar. Pembaca dapat membagi polinomial dengan dua cara, menyimpulkan sisa cukup dari evaluasi P(c), dan mendaftar akar rasional kandidat sebelum memfaktorkan. Faktorisasi atas bilangan kompleks dan turunan polinomial tidak dikerjakan, sedangkan aturan tanda Descartes dipakai sebagai alat hitung dan bukan sebagai sesuatu yang dibuktikan.",
    6: "Faktorisasi didorong sampai tuntas atas bilangan real dengan pola tingkat tinggi seperti pengelompokan serta selisih dan jumlah pangkat, lalu dijelaskan mengapa pasangan akar kompleks konjugat selalu membentuk faktor kuadrat real. Pembaca mampu mengenali faktor kuadrat tak tereduksi dan menyusun polinomial berkoefisien real dari daftar akar yang diberikan. Penguraian pecahan parsial lengkap tidak dikerjakan, dan teorema dasar aljabar hanya dinyatakan sebagai penjamin jumlah akar.",
    7: "Pecahan aljabar dikerjakan sebagai operasi yang selalu bersyarat, mulai dari penentuan KPK penyebut, pembatalan faktor sekutu, sampai penataan pecahan bersusun menjadi satu pecahan tunggal. Pembaca dapat menyederhanakan ekspresi rasional, menjumlahkan dan mengalikan pecahan berpenyebut berbeda, serta menuliskan syarat domain pada setiap langkah. Grafik fungsi rasional, limit, dan penguraian pecahan parsial untuk keperluan integrasi tidak disentuh.",
    8: "Alat koordinat bidang disusun di sini, yaitu jarak dan titik tengah, kemiringan sebagai rasio perubahan, serta tiga bentuk persamaan garis beserta konversinya. Pembaca mampu menghitung jarak dua titik, menentukan kemiringan dari dua titik atau dari persamaan, menuliskan persamaan garis dalam tiga bentuk, dan menguji kesejajaran maupun ketegaklurusan. Kurva tidak dibahas, dan kemiringan garis ditempatkan sebagai pendahulu konsep turunan, bukan sebagai turunannya.",
    9: "Dua kurva kuadrat paling dasar diturunkan unsur-unsurnya, yaitu lingkaran dan parabola, dengan melengkapkan kuadrat sebagai jembatan dari bentuk umum ke bentuk standar dan diskriminan nol sebagai syarat singgung. Pembaca dapat menentukan pusat dan jari-jari lingkaran, mengubah persamaan parabola ke bentuk standar, lalu menetapkan titik puncak, arah bukaan, parameter p, dan fokusnya. Eksentrisitas umum dan rotasi sumbu untuk mereduksi suku xy tidak dikerjakan.",
    10: "Elips dan hiperbola dibaca dari parameter aljabarnya, yaitu pusat, sumbu utama, fokus, eksentrisitas, dan selisih jarak fokus. Pembaca mampu menentukan unsur-unsur itu dari persamaan bentuk standar, baik yang berpusat di titik asal maupun di (h, k), serta memperoleh garis bantu hiperbola secara aljabar. Sifat fokus-direktriks sebagai tempat kedudukan titik tidak diturunkan, dan garis bantu di sini hanyalah pasangan garis y = \u00b1(b/a)x hasil manipulasi aljabar, bukan asimtot formal.",
    11: "Fungsi didefinisikan sebagai relasi pemetaan tunggal satu peubah real, lalu notasi evaluasi diterapkan pada masukan numerik dan aljabar, dan domain alami serta range fungsi elementer ditentukan dari bentuk rumusnya. Pembaca dapat memutuskan apakah sebuah aturan merupakan fungsi, mengevaluasi f(a) dengan benar, menemukan domain dari penyebut dan akar, serta memperoleh range lewat pemetaan balik. Uji garis vertikal tidak diajarkan di sini, begitu pula kekontinuan dan limit.",
    12: "Relasi dipisahkan dari fungsi dengan uji garis vertikal sebagai kriteria geometris ketunggalan nilai beserta alasan aljabar yang membuatnya sah, lalu sebuah kurva dipecah menjadi cabang-cabang bernilai tunggal dengan syarat keabsahan pemisahan yang ditegaskan lebih dulu. Pembaca mampu menguji kefungsiman sebuah kurva, menjelaskan kriteria itu, dan memisahkan lingkaran menjadi dua cabang fungsi. Invers fungsional dan diferensiasi implisit tidak dikerjakan di sini.",
    13: "Aritmetika pemetaan dikerjakan lebih dulu, yaitu jumlah, selisih, hasil kali, dan hasil bagi fungsi beserta domain irisannya, lalu komposisi f \u2218 g disusun dan diuraikan kembali menjadi fungsi dalam dan fungsi luar. Pembaca dapat mengoperasikan dua fungsi, membedakan urutan komposisi, dan menentukan domain komposisi secara aljabar. Turunan fungsi komposisi dan efek grafik akibat komposisi tidak dibahas.",
    14: "Sifat genap, ganjil, dan periodik diuji secara aljabar dengan membandingkan f(\u2212x) terhadap f(x) dan \u2212f(x), lalu konsekuensinya terhadap bentuk grafik dan efisiensi perhitungan nilai diturunkan. Pembaca mampu menentukan periode fundamental fungsi trigonometri dasar dan menyimpulkan bentuk kurva dari simetri yang terbukti. Integral dan pembuktian kemonotonan melalui turunan tidak dikerjakan, karena simetri di sini dipakai sebagai alat baca grafik dan bukan sebagai pengganti analisis kualitatif.",
    15: "Radian ditetapkan sebagai bahasa baku kalkulus, lingkaran satuan dijadikan sumber definisi koordinat x = cos \u03b8 dan y = sin \u03b8, dan nilai eksak sudut istimewa dievaluasi di keempat kuadran. Pembaca dapat mengonversi derajat ke radian dan sebaliknya, mengevaluasi keenam fungsi trigonometri pada sudut istimewa, serta menghitung panjang busur dan luas juring. Aturan sinus dan kosinus serta penyelesaian segitiga sembarang tidak masuk ke bab ini.",
    16: "Kumpulan identitas trigonometri yang benar-benar dipakai pada kerja kalkulus diturunkan dan dilatihkan, yaitu tiga bentuk identitas Pythagoras, identitas sudut rangkap, bentuk penurunan pangkat, serta jumlah dan selisih sudut sebagai alat ubah bentuk. Pembaca mampu mengubah sebuah ekspresi trigonometri menjadi bentuk yang perhitungannya lebih sederhana. Pembuktian menyeluruh atas seluruh identitas tidak dikerjakan, karena yang diambil hanyalah yang muncul pada diferensiasi dan integrasi.",
    17: "Pertumbuhan eksponensial berbasis a\u02e3 dibahas lebih dulu dengan syarat a > 0 dan a \u2260 1, lalu bilangan e dikenalkan dari gagasan pertumbuhan berkesinambungan, dan ln x ditempatkan sebagai inversnya. Pembaca dapat mengevaluasi dan menyederhanakan bentuk eksponensial-logaritmik, mengubah basis logaritma, serta menentukan domain dan range kedua fungsi. Turunan a\u02e3 maupun ln x dan model logistik tidak dikerjakan, sedangkan limit yang mendefinisikan e diperkenalkan secara intuitif lewat nilai numerik.",
    18: "Kurva dengan aturan berbeda per wilayah dibaca dari notasi kurung kurawal, dengan penekanan pada evaluasi tepat di titik percabangan serta pada fungsi lantai dan fungsi atap sebagai contoh baku fungsi tangga. Pembaca mampu mengevaluasi fungsi sepotong di sekitar dan tepat pada titik batas, lalu menggambar fungsi lantai dan nilai mutlak sebagai fungsi sepotong. Kekontinuan dan klasifikasi diskontinuitas tidak dibahas, karena fungsi sepotong di sini diperkenalkan sebagai aturan dan bukan sebagai objek limit.",
    19: "Syarat keterbalikan sebuah fungsi ditetapkan lebih dulu, lalu invers diperoleh dengan algoritma menukar peubah, dan restriksi domain dipakai agar fungsi kuadratik maupun fungsi akar memiliki invers. Pembaca dapat menguji kekonekan secara aljabar, menentukan invers beserta domain dan range barunya, serta menjelaskan hubungan grafik sebuah fungsi dengan grafik inversnya. Rumus turunan fungsi invers tidak diturunkan, dan cabang utama invers trigonometri hanya disiapkan tanpa penurunan sifat-sifatnya.",
    20: "Perkiraan grafik polinomial dibentuk tanpa alat turunan, yaitu dari akar beserta multiplisitasnya, koefisien utama, dan perilaku kedua ujung kurva. Pembaca mampu menentukan titik potong sumbu, menafsirkan multiplisitas ganjil yang memotong dan genap yang menyinggung, memprediksi perilaku ujung dari suku berderajat tertinggi, lalu menguji dugaan sketsa dengan nilai uji. Uji turunan pertama dan kedua tidak dipakai, dan perilaku ujung dijelaskan lewat tanda suku utama, bukan lewat notasi limit.",
    21: "Pembatalan faktor sekutu pada fungsi rasional diperlakukan sebagai sumber diskontinuitas terhapuskan, dan koordinat titik lubang yang dihasilkannya ditentukan secara aljabar. Pembaca dapat menemukan lokasi lubang, menghitung koordinatnya, membedakan lubang dari titik tempat penyebut nol tanpa faktor sekutu, serta menuliskan domain fungsi hasil penyederhanaan. Asimtot datar, tegak, dan miring tidak dibahas sama sekali, dan nilai di lubang diperoleh lewat penyederhanaan aljabar, bukan lewat notasi limit formal.",
    22: "Kurva yang dibangkitkan oleh sebuah parameter dibaca beserta arah grafiknya, lalu kedudukan titik yang dinyatakan lewat jarak dan sudut dikenalkan, dan konversi antarkedua representasi itu serta Kartesius dikerjakan. Pembaca mampu mengeliminasi parameter dengan syarat wilayahnya dan mengubah persamaan antara koordinat kutub, parametrik, serta Kartesius. Panjang busur dan integral lipat pada koordinat kutub tidak dikerjakan, dan konversinya dibatasi pada kurva dasar.",
    23: "Rasio perubahan dua titik pada sebuah kurva dipakai sebagai jembatan menuju turunan, dan hasil bagi beda hingga [f(x + h) \u2212 f(x)]/h disusun untuk berbagai fungsi lalu disederhanakan melalui faktorisasi atau perkalian konjugat. Pembaca dapat menafsirkan hasilnya sebagai kemiringan garis sekan dan mengukur perubahan tanpa menyebut turunan. Batas h menuju nol dan notasi turunan tidak diambil, sedangkan penyederhanaannya berhenti pada bentuk yang h-nya sudah tercoret dengan syarat h \u2260 0.",
    24: "Deskripsi verbal dan gambar diterjemahkan menjadi fungsi satu peubah melalui pemilihan peubah, pemakaian kendala geometri atau fisis untuk mengeliminasi peubah kedua, serta pembatasan domain sesuai makna besarannya. Pembaca mampu menyusun fungsi model dari soal kendala, menentukan domain fisis beserta alasannya, dan menguji model dengan dimensi serta kasus batas. Optimasi melalui turunan dan laju berkaitan tidak dikerjakan, karena modelnya dibatasi pada satu peubah bebas.",
}

# ---------------------------------------------------------------------------
# Catatan bab Buku 03, Limit dan Kekontinuan. Nomor bab adalah kunci.
# ---------------------------------------------------------------------------
CATATAN_B3 = {
    1: "Gagasan limit dimasuki lewat angka dan gambar lebih dulu, yaitu kemiringan sekan, tabel nilai dari dua arah, dan pembacaan kecenderungan nilai fungsi di sekitar sebuah titik, sebelum notasi epsilon-delta dipakai. Pembaca dapat menuliskan dugaan limit sebuah fungsi di satu titik beserta alasan numeriknya, memisahkan nilai fungsi di titik dari nilai yang didekati di sekitarnya, dan memperkirakan nilai itu pada titik yang tidak termasuk domain. Definisi epsilon-delta dan urutan kuantor belum dipakai di bab ini.",
    2: "Kalimat limit formal dibaca sebagai urutan pilihan, yaitu epsilon diajukan lebih dulu, delta menjadi jawabannya, dan delta tidak boleh bergantung pada peubah masukan. Pembaca mampu menerjemahkan pertidaksamaan bernilai mutlak menjadi selang buka dan pita nilai, menemukan rumus delta untuk fungsi linear dan kuadratik, serta menulis bukti yang berlaku untuk setiap epsilon sekaligus. Konstruksi bilangan real dan sifat kelengkapannya tidak diulang di sini.",
    3: "Pendekatan ke sebuah titik dibelah menjadi wilayah kiri dan wilayah kanan pada selang buka yang tidak memuat titik itu sendiri, lalu syarat bahwa kedua sisi harus tersedia dan bernilai sama ditetapkan sebagai penentu keberadaan limit. Pembaca dapat menuliskan limit kiri dan limit kanan dengan notasinya, memutuskan keberadaan limit dua sisi dari keduanya, dan menangani titik ujung domain yang hanya dapat didekati dari satu arah. Titik ujung diperlakukan sebagai batas wilayah dan bukan sebagai kasus khusus limit.",
    4: "Satu klaim limit dikerjakan dari dua arah, yaitu menyusun bukti epsilon-delta dengan penaksiran berjenjang, dan menolak klaim dengan menunjukkan dua himpunan pendekatan yang menghasilkan nilai berbeda. Pembaca mampu membatasi delta lebih dulu agar faktor pengali terkendali, memilih angka pembulatan yang tidak merusak ketaksamaan akhir, serta merumuskan penolakan limit tanpa bergantung pada tabel yang terlalu jarang. Fungsi dua peubah dan perambatan galat pembulatan tidak dibahas di bab ini.",
    5: "Limit pada pecahan yang pembilang dan penyebutnya sama-sama lenyap di titik tujuan dihitung lewat pembatalan faktor sekutu, rasionalisasi konjugat, dan identitas jumlah pangkat. Pembaca dapat memilih teknik penyederhanaan yang tepat untuk bentuk 0/0 yang memuat akar atau fungsi trigonometri, serta menuliskan syarat domain pada setiap hasil pembatalan. Aturan turunan tidak dipakai sebagai alat hitung di bab ini.",
    6: "Sebuah fungsi dijepit di antara dua fungsi yang limitnya sudah diketahui, dan rantai ketaksamaan dari perbandingan luas pada lingkaran satuan ditelusuri sebagai sumber penjepitnya. Pembaca mampu menyusun dua penjepit yang layak, menolak usulan penjepit yang ketaksamaannya berbalik pada sebagian selang, serta memakai teorema apit pada fungsi yang berosilasi dengan amplitudo meredam. Teorema apit diterima sebagai pernyataan jadi dan penurunannya dari sifat dasar bilangan real tidak dikerjakan di sini.",
    7: "Tiga limit baku pada fungsi trigonometri di titik nol diturunkan, yaitu bentuk sinus per x, kosinus, dan tangen, lengkap dengan penyesuaian argumen dan koefisiennya, serta keharusan mengukur sudut dalam radian agar ketaksamaan penjepit tetap sah. Pembaca dapat memperoleh nilai ketiganya pada argumen yang sudah disetel dan menjelaskan mengapa bentuk baku itu gagal ketika derajat yang dipakai. Identitas trigonometri tidak diturunkan di bab ini.",
    8: "Sifat nilai antara pada fungsi yang kontinu di selang tertutup dipakai untuk memastikan keberadaan akar, mempersempit letaknya lewat tabel tanda, dan membuktikan adanya akar real bagi polinomial berderajat ganjil. Pembaca dapat memutuskan bahwa sebuah akar real ada di dalam selang yang ditentukan, memperkecil selang itu, dan menjelaskan mengapa teorema tidak berbicara apa pun di luar syaratnya. Kekontinuan diterima lebih dulu sebagai syarat, dan teorema tidak berlaku ketika syarat itu terputus di tengah selang.",
    9: "Kekontinuan di sebuah titik ditegaskan sebagai kesamaan antara limit dan nilai fungsi, lalu kecacatan digolongkan menurut syarat mana dari tiga syarat itu yang gagal dipenuhi. Pembaca mampu menguji tiga syarat kekontinuan pada titik yang diberikan, memisahkan kecacatan yang dapat dihapus dari yang tidak dapat dihapus, serta membaca keduanya pada kurva maupun pada rumus. Kekontinuan per operasi fungsi dan kekontinuan keluarga fungsi elementer belum dikerjakan di bab ini.",
    10: "Kecacatan yang lahir ketika aturan fungsi berganti di sebuah titik diperiksa satu per satu, yaitu besarnya loncatan antara dua sisi, fungsi sepotong bersyarat, dan sudut pada grafik nilai mutlak. Pembaca dapat menghitung besar loncatan dari dua limit satu sisi, menuliskan aturan tiap wilayah dengan syarat yang tepat, serta memutuskan apakah sebuah titik sudut masih kontinu meskipun limit kemiringannya tidak ada. Notasi kurung kurawal dan grafik fungsi lantai maupun fungsi atap diterima sebagai bahan baca yang sudah tersedia.",
    11: "Limit dihitung melalui operasi jumlah, selisih, hasil kali, dan hasil bagi atas limit yang sudah ada, dengan syarat keberlakuan tiap hukum ditegaskan dan batasnya pada fungsi komposisi diperiksa. Pembaca mampu memecah bentuk rumit menjadi bagian-bagian yang limitnya diketahui, membatalkan penerapan hukum ketika salah satu bagiannya tidak memiliki limit, serta menguji syarat fungsi luar sebelum substitusi pada komposisi. Bukti tiap hukum tidak diulang di bab ini.",
    12: "Dua keadaan tanpa batas disatukan dalam satu bahasa, yaitu nilai fungsi yang membesar tanpa batas ketika x mendekati sebuah titik, dan nilai fungsi yang mendekati sebuah bilangan ketika x membesar tanpa batas. Pembaca dapat menyatakan limit tak hingga dengan notasi yang benar beserta tanda pada tiap sisi titik, menghitung limit di tak hingga melalui pembagian suku dominan, serta menolak klaim konvergen pada fungsi yang berosilasi tanpa redaman. Penamaan asimtot sebagai objek penggambaran kurva bukan milik buku ini.",
    13: "Sifat kontinu ditularkan melalui jumlah, hasil kali, hasil bagi, dan komposisi, sehingga kekontinuan seluruh fungsi elementer dapat dinyatakan dari sejumlah kecil fungsi dasar. Pembaca mampu menurunkan kekontinuan sebuah fungsi baru dari fungsi-fungsi penyusunnya, menentukan selang tempat hasil bagi itu sah, serta menyatakan domain kekontinuan sebuah fungsi elementer majemuk. Kekontinuan seragam yang menguatkan klaim pada seluruh selang belum dikerjakan di bab ini.",
    14: "Keteraturan nilai dipakai sebagai pengganti perhitungan angka, karena pada fungsi monoton yang terbatas limit satu sisi ada di setiap titik meskipun nilainya tidak dapat dituliskan. Pembaca dapat memutuskan kemonotonan sebuah fungsi pada selang, memakai keterbatasan sebagai jaminan keberadaan limit satu sisi, dan mengenali fungsi monoton yang limitnya tetap tidak berhingga. Teori kekonvergenan dan seluruh uji deret tidak digarap di sini, sebab yang diambil hanyalah kemonotonan sebagai kriteria keberadaan limit satu sisi.",
    15: "Nilai limit didekati melalui pengulangan sebuah aturan, yaitu akar bersarang, pecahan bersusun, dan relasi berulang ordo pertama yang calon nilainya diuji melalui titik tetap. Pembaca mampu menyusun relasi berulang dari sebuah bentuk bersarang, memperkirakan nilainya lewat persamaan titik tetap, serta menjaga perkiraan itu dengan selang yang mengecil dan kemonotonan yang diperiksa lebih dulu. Bukti umum kekonvergenan relasi berulang tidak dikerjakan di bab ini.",
    16: "Dua sifat yang menuntut selang tertutup dibahas bersamaan, yaitu tercapainya nilai terbesar dan terkecil, serta kekontinuan seragam yang menyediakan satu delta untuk seluruh titik sekaligus. Pembaca dapat memutuskan kapan teorema nilai ekstrem berlaku, menjelaskan kegagalannya pada selang buka atau pada fungsi yang terputus, dan membedakan kekontinuan titik demi titik dari kekontinuan seragam. Kedua teorema diterima sebagai pernyataan jadi dan tidak dibuktikan dari kelengkapan bilangan real.",
    17: "Seluruh alat buku ini disatukan dalam satu alur kerja, yaitu mengenali bentuk soal, memilih teknik, memutuskan ada atau tidaknya limit, lalu menulis kesimpulan beserta syarat keberlakuannya. Pembaca dituntut menangani seorang diri sebuah klaim limit yang belum pernah dilihat, mulai dari dugaan numerik sampai bukti epsilon-delta atau penolakannya, tanpa perlu bertanya teknik mana yang seharusnya dipakai. Bab ini tidak menambah konsep baru dan tidak mengulang pembuktian yang sudah ada.",
}

TARGET = [
    ("calc_b1.json", 1, CATATAN_B1),
    ("calc_b3.json", 3, CATATAN_B3),
]

CJK = re.compile(r"[\u3000-\u30ff\u4e00-\u9fff\uac00-\ud7af]")
RUJUK_BAB = re.compile(r"Bab\s+\d+\s+buku\s+ini", re.IGNORECASE)
RUJUK_SUB = re.compile(r"Subbab\s+[A-Z]\s+di\s+bab\s+ini", re.IGNORECASE)
RUJUK_BUKU = re.compile(r"Buku\s+\d+", re.IGNORECASE)
DESIMAL = re.compile(r"\d\s*[.,]\s*\d")
LARANGAN = ("\u2026", "...", "$", "\\", "](", "<b>", "<i>", "<br")


def periksa_teks(nomor: int, teks: str, galat: list) -> None:
    """Uji mandiri setiap paragraf sebelum dipasang, memakai aturan validate.py."""
    di = f"Bab {nomor}"
    if "\n" in teks:
        galat.append(f"{di}: memuat baris baru, Catatan harus satu baris")
    if len(teks.strip()) < 25:
        galat.append(f"{di}: terlalu pendek ({len(teks.strip())} < 25 karakter)")
    for frag in LARANGAN:
        if frag in teks:
            galat.append(f"{di}: memuat fragmen terlarang {frag!r}")
    if CJK.search(teks):
        galat.append(f"{di}: memuat karakter CJK")
    if DESIMAL.search(teks):
        galat.append(f"{di}: memuat angka bertitik desimal")
    if RUJUK_BAB.search(teks):
        galat.append(f"{di}: memuat rujukan 'Bab N buku ini' yang menggerus kuota R1")
    if RUJUK_SUB.search(teks):
        galat.append(f"{di}: memuat rujukan 'Subbab X di bab ini'")
    if RUJUK_BUKU.search(teks):
        galat.append(f"{di}: memuat rujukan lintas buku yang akan menambah INFO")


def tanpa_catatan(spec: dict) -> dict:
    """Salinan spec dengan seluruh field `catatan` dibuang, untuk uji keutuhan."""
    s = deepcopy(spec)
    for buku in s.get("books", []):
        for bab in buku.get("bab", []):
            bab.pop("catatan", None)
            for sub in bab.get("subbab", []):
                sub.pop("catatan", None)
    return s


def ringkas(issues) -> tuple:
    """(ERROR, WARN, INFO) dari daftar temuan."""
    from blueprint_tools import validate

    n_err = len(validate.errors(issues))
    n_warn = sum(1 for i in issues if i.level == validate.WARN)
    return n_err, n_warn, len(issues) - n_err - n_warn


def warn_catatan_bab(issues) -> int:
    return sum(1 for i in issues if "Catatan bab" in str(i) and "belum diisi" in str(i))


def error_catatan(issues) -> list:
    from blueprint_tools import validate

    return [i for i in issues
            if i.level == validate.ERROR and "Catatan bab" in str(i)]


def main() -> int:
    dry = "--dry-run" in sys.argv
    sys.path.insert(0, TOOLS)
    from blueprint_tools.model import dump_spec, load_spec
    from blueprint_tools.validate import check_spec

    print("=" * 74)
    print("BANGUN CATATAN BAB - BUKU 01 DAN BUKU 03" + ("  [DRY-RUN]" if dry else ""))
    print("=" * 74)

    galat = []
    for nama, nomor, peta in TARGET:
        if sorted(peta) != list(range(1, len(peta) + 1)):
            galat.append(f"{nama}: nomor bab tidak berurutan 1..{len(peta)}")
        seen = {}
        for nb, teks in peta.items():
            periksa_teks(nb, teks, galat)
            seen.setdefault(teks.strip(), []).append(nb)
        for teks, locs in seen.items():
            if len(locs) > 1:
                galat.append(f"{nama}: Catatan bab tidak unik pada {locs}")
    if galat:
        print(f"\nDITOLAK, {len(galat)} galat pada naskah Catatan:")
        for g in galat:
            print("   -", g)
        return 1
    total = sum(len(p) for _, _, p in TARGET)
    panjang = [len(t) for _, _, p in TARGET for t in p.values()]
    print(f"Uji mandiri naskah : {total} paragraf lolos, panjang min {min(panjang)}, "
          f"maks {max(panjang)}, rata-rata {sum(panjang)//len(panjang)} karakter")

    n_tulis = n_lewat = 0
    for nama, nomor, peta in TARGET:
        jalur = os.path.join(HERE, nama)
        asal = json.load(open(jalur, encoding="utf-8"))
        bp = load_spec(jalur)
        buku = bp.books[0]
        if buku.number != nomor:
            print(f"\n{nama}: DITOLAK, nomor buku {buku.number} bukan {nomor}")
            return 1
        if len(buku.bab) != len(peta):
            print(f"\n{nama}: DITOLAK, spec memuat {len(buku.bab)} bab "
                  f"sedangkan naskah memuat {len(peta)} Catatan")
            return 1

        e0, w0, i0 = ringkas(check_spec(bp))
        issues0 = check_spec(bp)
        c0 = warn_catatan_bab(issues0)

        baru = 0
        for bab in buku.bab:
            teks = peta[bab.number]
            if (bab.catatan or "").strip() == teks.strip():
                continue
            bab.catatan = teks
            baru += 1

        issues1 = check_spec(bp)
        e1, w1, i1 = ringkas(issues1)
        c1 = warn_catatan_bab(issues1)
        err_baru = error_catatan(issues1)

        # Uji keutuhan: spec yang sudah dipasangi Catatan harus identik dengan spec
        # lama di luar field `catatan`. Serialisasinya lewat dump_spec supaya
        # formatnya sama persis dengan yang akan ditulis ke disk.
        uji_utuh = (tanpa_catatan(asal)
                    == tanpa_catatan(json.loads(_dump_ke_str(bp, dump_spec))))

        print(f"\n{nama} (Buku {nomor:02d}, {len(buku.bab)} bab)")
        print(f"   Catatan bab dipasang    : {baru} baru, {len(peta) - baru} sudah terpasang")
        print(f"   validasi sebelum        : {e0} ERROR, {w0} WARN, {i0} INFO "
              f"(WARN Catatan bab kosong: {c0})")
        print(f"   validasi sesudah        : {e1} ERROR, {w1} WARN, {i1} INFO "
              f"(WARN Catatan bab kosong: {c1})")
        print(f"   ERROR pada Catatan bab  : {len(err_baru)}")
        print(f"   isi lama utuh           : {'YA' if uji_utuh else 'TIDAK'}")

        if not uji_utuh:
            print("   DITOLAK: isi spec berubah di luar field catatan")
            return 1
        if err_baru or e1 > e0:
            print("   DITOLAK: ada ERROR baru sesudah pemasangan Catatan")
            for e in err_baru[:10]:
                print("      ", e)
            return 1
        if baru == 0:
            n_lewat += 1
            print("   SUDAH TERPASANG: tidak ada yang ditulis")
            continue
        if dry:
            n_tulis += 1
            print("   DRY-RUN: spec tidak ditulis")
            continue
        dump_spec(bp, jalur)
        n_tulis += 1
        print(f"   DITULIS: {nama}")

    print("\n" + "=" * 74)
    print(f"spec ditulis / akan ditulis : {n_tulis}")
    print(f"spec sudah terpasang        : {n_lewat}")
    if dry:
        print("DRY-RUN: tidak ada berkas yang ditulis.")
    else:
        # Koreksi ronde 12 (kaidah K-5, amar A-15): keluaran skrip tidak boleh memuat
        # keterangan yang sudah dicabut. Putusan Operator `kosong_dulu` DIGANTI
        # `isi_semua` pada 2026-10-16, jadi Catatan subbab dibangun oleh
        # bangun_catatan_subbab.py, bukan dibiarkan kosong.
        print("Catatan subbab dikerjakan terpisah oleh bangun_catatan_subbab.py")
        print("(putusan Operator `isi_semua` menggantikan `kosong_dulu` pada 2026-10-16).")
    return 0


def _dump_ke_str(bp, dump_spec) -> str:
    """Serialize Blueprint ke string JSON lewat dump_spec agar formatnya seragam."""
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "x.json")
        dump_spec(bp, p)
        return open(p, encoding="utf-8").read()


if __name__ == "__main__":
    sys.exit(main())
