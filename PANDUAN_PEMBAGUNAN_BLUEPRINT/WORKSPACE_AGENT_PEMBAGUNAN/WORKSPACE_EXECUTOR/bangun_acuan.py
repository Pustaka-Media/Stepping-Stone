# -*- coding: utf-8 -*-
"""bangun_acuan.py - membangun angka_acuan_b03.md dengan EKSTRAKSI dari berkas brief.

Dipakai: python3 bangun_acuan.py

MENGAPA DIEKSTRAKSI, BUKAN DITRANSKRIPSI
    angka_acuan_b03.md yang asli (§1-§14, 278 baris) hilang bersama scratch di luar repo
    pada 2026-10-15 dan tidak pernah di-commit. Menulisnya ulang dari ingatan berisiko
    menghasilkan angka yang berbeda dari angka yang benar-benar terpakai pada 300 field.
    Karena itu berkas ini membangun tabel acuan dengan MENGEMBARI 300 field yang keutuhannya
    sudah terbukti lewat checksum, sehingga setiap angka pada tabel pasti sama dengan angka
    yang tertulis pada field. Tabel ini REKONSTRUKSI, bukan pemulihan byte-per-byte, dan
    jumlah barisnya tidak sama dengan §1-§14 yang hilang.

ATURAN SUMBU YANG DIPAKAI MENCARI PASANGAN
    delta berpasangan dengan pusat pada sumbu MASUKAN, yaitu 'a ='.
    epsilon berpasangan dengan pusat pada sumbu KELUARAN, yaitu 'L ='.
    Sebuah selang juga dapat dikuasai oleh batas pada 'min(<angka>; ...)', bukan oleh
    delta atau epsilon yang disebut lebih dahulu.
    Ketiga aturan ini diperoleh dengan membaca teks fieldnya sendiri; dua versi pertama
    pengekstrak ini melanggar ketiganya dan menghasilkan pasangan palsu. Lihat
    riwayat_galat di bawah.

KELUARAN
    angka_acuan_b03.md        tabel acuan; jangan disunting tangan, jalankan ulang skrip
    kandidat_angka_b03.json   ruas yang diuji ulang oleh rehitung_b03.py
"""
import glob
import importlib.util
import json
import os
import re
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
KELUAR_MD = os.path.join(HERE, "angka_acuan_b03.md")
KELUAR_JSON = os.path.join(HERE, "kandidat_angka_b03.json")

ANGKA = re.compile(r"-?\d+(?:,\d+)?")
N = r"(-?\d+(?:,\d+)?)"
KATA_LEBAR = r"(?:=|menjadi|sebesar|sekecil|diperkecil menjadi|mengecil menjadi)"
DELTA = re.compile(r"[δΔ]\s*" + KATA_LEBAR + r"\s*" + N)
EPSILON = re.compile(r"[ε]\s*" + KATA_LEBAR + r"\s*" + N)
SELANG = re.compile(r"\(" + N + r";\s*" + N + r"\)")
PUSAT_A = re.compile(r"\ba\s*=\s*" + N)
PUSAT_L = re.compile(r"\bL\s*=\s*" + N)
CAP = re.compile(r"min\(" + N + r"\s*;")
# x = 1,09 menghasilkan 0,917431  ->  uji 1/x pada field yang memuat 1/x
HASILKAN = re.compile(r"x\s*=\s*" + N + r"\s*menghasilkan\s*" + N)

RIWAYAT_GALAT = [
    "Versi 1: pemenggalan kalimat pada titik koma memotong notasi selang (1,9; 2) tepat di "
    "tengahnya, sehingga tidak ada satu pun kandidat yang tertangkap (0 dari 1123 kejadian "
    "angka). Diganti pencarian berbasis ruas.",
    "Versi 2: jendela tetap 200 karakter memasangkan delta dengan selang milik delta "
    "berikutnya. Pada Bab 3 Subbab A, delta 0,1 dipasangkan dengan selang (1,95; 2) yang "
    "sebenarnya milik delta 0,05. Menghasilkan 14 pasangan palsu. Diganti pencarian "
    "bersegmen: ruas dibatasi dari satu kemunculan delta sampai kemunculan berikutnya.",
    "Versi 2: pola delta hanya menangkap 'delta = <angka>' padahal field menulis 'perkecil "
    "delta menjadi 0,05'. Batas segmen tidak terdeteksi. Pola diperluas.",
    "Versi 3: pusat dicari dari 'a =' dan 'L =' tanpa membedakan sumbu, sehingga pita "
    "keluaran (4,9; 5,1) di sekitar L = 5 dipasangkan dengan a = 1 dari contoh sebelumnya. "
    "Sekarang delta hanya berpasangan dengan 'a =' dan epsilon hanya dengan 'L ='.",
    "Versi 3: batas pada 'min(0,5; epsilon/2)' diabaikan, sehingga selang (0,5; 1,5) "
    "dipasangkan dengan delta 0,05 padahal lebarnya dikuasai 0,5. Batas min kini ikut diuji.",
]


# Bagian ini INPUT MANUAL penulis, bukan hasil ekstraksi. Setiap baris memenuhi syarat
# ketertelusuran Auditor (amar 4.3): rumus, input, keluaran, dan dipakai di Bab N Subbab X.
# §15 ditambahkan LEBIH DAHULU sebelum field 5E ditulis ulang, sesuai amar N-1.
BAGIAN_PENULIS = [
    ("§15", "Pengganti contoh Bab 5 Subbab E sesuai amar N-1", [
        ("P(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3))",
         "penyebut difaktorkan menjadi (x − 1)(x + 1)(x − 3)",
         "domain P adalah ℝ tanpa {−1, 1, 3}, yaitu tiga titik",
         "dipakai di Bab 5 Subbab E"),
        ("Q(x) = (x + 2)/(x − 3)",
         "faktor sekutu (x² − 1) dibatalkan",
         "domain Q adalah ℝ tanpa {3}, yaitu satu titik",
         "dipakai di Bab 5 Subbab E"),
        ("titik berbeda = domain Q dikurangi domain P",
         "{−1, 1, 3} dibandingkan dengan {3}",
         "{−1, 1} sehingga ada 2 titik terhapus, bukan 1",
         "dipakai di Bab 5 Subbab E"),
        ("Q(1) = (1 + 2)/(1 − 3)", "x = 1", "3/(−2) = −1,5", "dipakai di Bab 5 Subbab E"),
        ("Q(−1) = (−1 + 2)/(−1 − 3)", "x = −1", "1/(−4) = −0,25", "dipakai di Bab 5 Subbab E"),
        ("Q(1,01) = 3,01/(−1,99)", "x = 1,01 mendekati 1 dari kanan",
         "−1,512563", "dipakai di Bab 5 Subbab E"),
        ("Q(0,99) = 2,99/(−2,01)", "x = 0,99 mendekati 1 dari kiri",
         "−1,487562", "dipakai di Bab 5 Subbab E"),
        ("Q(−1,01) = 0,99/(−4,01)", "x = −1,01 mendekati −1 dari kiri",
         "−0,246883", "dipakai di Bab 5 Subbab E"),
        ("Q(−0,99) = 1,01/(−3,99)", "x = −0,99 mendekati −1 dari kanan",
         "−0,253133", "dipakai di Bab 5 Subbab E"),
        ("limit P di x = 1", "P tidak terdefinisi di 1 tetapi Q terdefinisi",
         "−1,5", "dipakai di Bab 5 Subbab E"),
        ("limit P di x = −1", "P tidak terdefinisi di −1 tetapi Q terdefinisi",
         "−0,25", "dipakai di Bab 5 Subbab E"),
    ]),
    # §16 ditambahkan ketika 50 field Bab 7 ditulis. Setiap barisnya dihitung ulang oleh
    # uji_trig_b07.py langsung dari math.sin, math.cos, math.tan, dan math.pi, sehingga
    # tabel ini bukan salinan tulisan tangan melainkan rekaman uji yang dapat dijalankan.
    ("§16", "Angka trigonometri Bab 7 beserta sumber perhitungannya", [
        ("cos(0,05)", "x = 0,05 radian, ujung kiri penjepit", "0,99875026",
         "dipakai di Bab 7 Subbab A"),
        ("sin(0,05)/0,05", "x = 0,05 radian, fungsi tengah penjepit", "0,99958339",
         "dipakai di Bab 7 Subbab A"),
        ("1 − cos(0,05)", "jarak kedua ujung penjepit di x = 0,05", "0,00124974",
         "dipakai di Bab 7 Subbab A"),
        ("sin(−0,2)/(−0,2)", "x = −0,2 radian, uji kegenapan fungsi", "0,99334665",
         "dipakai di Bab 7 Subbab A"),
        ("(1 − cos(0,1))/0,1²", "x = 0,1 radian pada bentuk orde dua", "0,49958347",
         "dipakai di Bab 7 Subbab B"),
        ("1/2 − 0,49958347", "jarak hasil itu ke nilai tujuannya", "0,00041653",
         "dipakai di Bab 7 Subbab B"),
        ("(1 − cos(0,02))/0,02²", "x = 0,02 radian, masukan diperkecil", "0,49998333",
         "dipakai di Bab 7 Subbab B"),
        ("1 − cos x = 2 sin²(x/2)", "identitas sudut paruh diuji sebagai kesamaan",
         "cocok pada x = 0,1 dan 0,02 dan 0,5 dan 1", "dipakai di Bab 7 Subbab B"),
        ("tan(0,05)", "x = 0,05 radian, nilai tangennya sendiri", "0,05004171",
         "dipakai di Bab 7 Subbab C"),
        ("1/cos(0,05)", "faktor kedua pada penguraian tangen", "1,00125130",
         "dipakai di Bab 7 Subbab C"),
        ("tan(0,05)/0,05", "hasil kali kedua faktor itu", "1,00083417",
         "dipakai di Bab 7 Subbab C"),
        ("π/2", "titik luar domain pertama bagi tangen", "1,57079633",
         "dipakai di Bab 7 Subbab C"),
        ("tan(1,57)", "x = 1,57 sangat dekat dengan π/2", "1255,7656",
         "dipakai di Bab 7 Subbab C"),
        ("sin(0,3)/0,2", "bentuk sin 3x/(2x) pada x = 0,1", "1,47760103",
         "dipakai di Bab 7 Subbab D"),
        ("3/2", "nilai tujuan bentuk sin 3x/(2x)", "1,5", "dipakai di Bab 7 Subbab D"),
        ("(1 − cos(0,2))/0,05²", "bentuk (1 − cos 4x)/x² pada x = 0,05", "7,97336886",
         "dipakai di Bab 7 Subbab D"),
        ("sin(0,1 kali π/180)/0,1", "sudut 0,1 yang dibaca dalam derajat", "0,01745328",
         "dipakai di Bab 7 Subbab D"),
        ("π/180", "nilai tujuan bentuk baku bila satuan derajat dipakai", "0,01745329",
         "dipakai di Bab 7 Subbab D"),
        ("1 − sin(0,2)/0,2", "galat sinc terhadap nilai pengganti di x = 0,2", "0,00665335",
         "dipakai di Bab 7 Subbab E"),
        ("sin(0,02)/0,02", "nilai sinc pada x = 0,02", "0,99993333",
         "dipakai di Bab 7 Subbab E"),
        ("1 − sin(0,02)/0,02", "galat sinc yang mengecil di x = 0,02", "0,00006667",
         "dipakai di Bab 7 Subbab E"),
        ("π", "nol pertama fungsi sinc setelah titik asal", "3,14159265",
         "dipakai di Bab 7 Subbab E"),
    ]),
]

RALAT_AMAR = [
    "Amar N-1 menulis Q(0,99) = 2,99/(−4,01). Penyebut yang benar adalah −2,01 karena "
    "0,99 − 3 = −2,01. Nilai akhirnya −1,487562 tetap benar, jadi yang keliru hanya "
    "langkah antaranya. Baris di atas memakai penyebut yang benar.",
]

def ke_float(s):
    return float(s.replace(",", "."))


def muat_brief():
    gabung = OrderedDict()
    for p in sorted(glob.glob(os.path.join(HERE, "b03_brief_*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for nb, sm in mod.BRIEF.items():
            gabung.setdefault(nb, OrderedDict())
            for huruf in sorted(sm):
                gabung[nb][huruf] = sm[huruf]
    return gabung


def jendela(teks, i, j, lebar=34):
    a = max(0, teks.rfind(" ", 0, max(0, i - lebar)))
    b = teks.find(" ", min(len(teks), j + lebar))
    if b == -1:
        b = min(len(teks), j + lebar)
    return teks[a:b].strip()


def cari_kandidat(nb, huruf, label, teks):
    """Kembalikan daftar ruas aritmetika yang dapat diuji ulang dari satu field."""
    hasil = []
    semua = sorted([(m.start(), m.end(), m, "delta") for m in DELTA.finditer(teks)]
                   + [(m.start(), m.end(), m, "epsilon") for m in EPSILON.finditer(teks)])
    for i, (awal, akhir, d, macam) in enumerate(semua):
        lebar = ke_float(d.group(1))
        batas = semua[i + 1][0] if i + 1 < len(semua) else len(teks)
        ruas = teks[akhir:batas]
        pola = PUSAT_A if macam == "delta" else PUSAT_L
        sumbu = "masukan" if macam == "delta" else "keluaran"
        pusat = pusat_txt = None
        for pm in pola.finditer(teks[:awal]):
            pusat, pusat_txt = ke_float(pm.group(1)), pm.group(1)
        if pusat is None:
            continue
        cap = [(ke_float(c.group(1)), c.group(1)) for c in CAP.finditer(teks[:batas])]
        for s in SELANG.finditer(ruas):
            ujung = [ke_float(s.group(1)), ke_float(s.group(2))]
            if abs(ujung[1] - ujung[0]) < 1e-12:
                continue
            pilihan = [(lebar, d.group(1), "delta atau epsilon yang disebut")]
            pilihan += [(w, wt, f"batas min {wt}") for w, wt in cap]
            cocok = None
            for w, wt, asal in pilihan:
                if abs(ujung[0] - (pusat - w)) < 1e-9 and abs(ujung[1] - pusat) < 1e-9:
                    cocok = ("kiri", w, wt, asal)
                elif abs(ujung[0] - pusat) < 1e-9 and abs(ujung[1] - (pusat + w)) < 1e-9:
                    cocok = ("kanan", w, wt, asal)
                elif (abs(ujung[0] - (pusat - w)) < 1e-9
                      and abs(ujung[1] - (pusat + w)) < 1e-9):
                    cocok = ("dua sisi", w, wt, asal)
                if cocok:
                    break
            if cocok:
                jenis, w, wt, asal = cocok
            else:
                jenis, w, wt, asal = "perlu ditelaah", lebar, d.group(1), "-"
            hasil.append({
                "bab": nb, "subbab": huruf, "label": label, "macam": macam,
                "sumbu": sumbu, "pusat": pusat, "pusat_txt": pusat_txt,
                "lebar": w, "lebar_txt": wt, "asal_lebar": asal,
                "ujung": ujung, "ujung_txt": [s.group(1), s.group(2)],
                "jenis": jenis,
                "konteks": ruas[max(0, s.start() - 70):s.end() + 24].strip(),
            })
    for m in HASILKAN.finditer(teks):
        if "1/x" in teks:
            hasil.append({
                "bab": nb, "subbab": huruf, "label": label, "macam": "hasil bagi",
                "sumbu": "keluaran", "pusat": None, "pusat_txt": None,
                "lebar": None, "lebar_txt": None,
                "asal_lebar": "kebalikan 1/x",
                "ujung": [ke_float(m.group(1)), ke_float(m.group(2))],
                "ujung_txt": [m.group(1), m.group(2)],
                "jenis": "kebalikan",
                "konteks": teks[max(0, m.start() - 50):m.end() + 10].strip(),
            })
    seen, unik = set(), []
    for h in hasil:
        k = (h["bab"], h["subbab"], h["macam"], h["pusat"], h["lebar"],
             tuple(h["ujung"]), h["jenis"])
        if k not in seen:
            seen.add(k)
            unik.append(h)
    return unik


# --- A-8 (laporan audit ronde 12): ledger klausa hasil ---------------------
# Amar 4.1 lama ("setiap token bilangan wajib muncul di rehitung") diamandemen Auditor
# menjadi K-4: setiap KLAUSA HASIL wajib tercatat lalu direhitung. Ekstraksinya murni
# struktural, bukan penyaringan kata kunci: satu klausa dicatat bila memuat sedikitnya
# satu angka dan sedikitnya satu tanda relasi. Tidak ada kata seperti "memberi" atau
# "sehingga" yang dipakai sebagai saringan, karena penyaringan kata kunci terbukti
# menghasilkan metrik yang mengukur pengekstraknya, bukan isinya (T4-2).
KELUAR_KLAUSA = os.path.join(HERE, "klausa_hasil_b03.json")
LABEL_KLAUSA = ("Contoh penerapan", "Persamaan atau metode", "Kesalahan umum")
RELASI_KLAUSA = "=<>≤≥→≠"


def pecah_klausa(teks):
    """Pecah teks pada ';' dan '.' yang berada DI LUAR tanda kurung atau siku.

    RIWAYAT_GALAT: pemecahan naif merusak notasi selang seperti `(1,9; 2)` dan `[1; 3]`
    sehingga satu butir pecah menjadi dua butir pendek; karena itu isi kurung dilindungi
    lebih dulu dengan penanda sementara dan dipulihkan sesudah pemecahan.
    """
    lindung = []

    def simpan(m):
        lindung.append(m.group(0))
        return "\x00%d\x00" % (len(lindung) - 1)

    terlindung = re.sub(r"[\(\[][ ^\)\]]*[\)\]]", simpan, teks)
    for bagian in re.split(r";\s*|\.\s+|\.$", terlindung):
        for i, asli in enumerate(lindung):
            bagian = bagian.replace("\x00%d\x00" % i, asli)
        bagian = bagian.strip()
        if bagian:
            yield bagian


def klausa_hasil(brief):
    """Satu catatan per klausa hasil pada tiga label yang disebut amar A-8."""
    catatan = []
    for nb in sorted(brief):
        for huruf in sorted(brief[nb]):
            for label in LABEL_KLAUSA:
                teks = brief[nb][huruf].get(label, "")
                if not teks.strip():
                    continue
                for urut, kl in enumerate(pecah_klausa(teks), 1):
                    angka = ANGKA.findall(kl)
                    relasi = [c for c in RELASI_KLAUSA if c in kl]
                    if not angka or not relasi:
                        continue
                    catatan.append({
                        "id": "B3/%d%s [%s]#%d" % (nb, huruf, label, urut),
                        "bab": nb, "subbab": huruf, "label": label,
                        "klausa": kl, "angka": angka, "relasi": relasi,
                        "status": "PERLU_EKSPRESI",
                        "dihitung_oleh": None,
                    })
    return catatan


def kumpulkan(brief):
    per_bab = OrderedDict()
    kandidat = []
    for nb, sm in brief.items():
        baris = OrderedDict()
        for huruf, field in sm.items():
            angka_unik, lokasi = [], []
            for label, teks in field.items():
                for m in ANGKA.finditer(teks):
                    if m.group(0) not in angka_unik:
                        angka_unik.append(m.group(0))
                    lokasi.append((label, m.group(0), jendela(teks, m.start(), m.end())))
                kandidat.extend(cari_kandidat(nb, huruf, label, teks))
            baris[huruf] = {"unik": angka_unik, "lokasi": lokasi, "jumlah": len(lokasi)}
        per_bab[nb] = baris
    return per_bab, kandidat


def tulis_md(per_bab, kandidat):
    total_kejadian = sum(v["jumlah"] for b in per_bab.values() for v in b.values())
    total_unik = len({x for b in per_bab.values() for v in b.values() for x in v["unik"]})
    out = []
    A = out.append
    A("# ANGKA ACUAN BUKU 03 - REKONSTRUKSI DENGAN EKSTRAKSI")
    A("")
    A("Dihasilkan oleh `bangun_acuan.py`. **Jangan disunting tangan**; jalankan ulang skripnya.")
    A("")
    A("## Status berkas ini")
    A("")
    A("Berkas `angka_acuan_b03.md` yang asli (§1-§14, 278 baris) **hilang permanen** bersama")
    A("scratch di luar repo pada 2026-10-15 dan tidak pernah di-commit. Berkas ini **bukan**")
    A("pemulihan byte-per-byte, melainkan rekonstruksi: isinya dikumpulkan dengan mengembari")
    A("300 field Brief yang keutuhannya sudah terbukti lewat checksum, sehingga setiap angka")
    A("di sini pasti sama dengan angka yang benar-benar tertulis pada field. Konsekuensinya:")
    A("penomoran §1-§14 yang lama tidak dipakai lagi dan jumlah barisnya berbeda.")
    A("")
    A("## Ringkasan")
    A("")
    A(f"- Bab yang tercakup: {len(per_bab)} (Bab {min(per_bab)} sampai {max(per_bab)})")
    A(f"- Subbab yang tercakup: {sum(len(b) for b in per_bab.values())}")
    A(f"- Kejadian angka pada field: {total_kejadian}")
    A(f"- Nilai angka berbeda: {total_unik}")
    A(f"- Ruas yang dapat diuji ulang otomatis: {len(kandidat)}")
    A("")
    A("## Tabel per bab")
    A("")
    for nb, baris in per_bab.items():
        A(f"### Bab {nb}")
        A("")
        A("| Subbab | Kejadian angka | Nilai berbeda, urutan kemunculan |")
        A("| --- | ---: | --- |")
        for huruf, v in baris.items():
            unik = ", ".join(v["unik"]) if v["unik"] else "(tidak ada angka)"
            A(f"| {huruf} | {v['jumlah']} | {unik} |")
        A("")
    A("## Kandidat uji ulang aritmetika")
    A("")
    A("Kolom `Asal lebar` menyatakan angka mana yang menguasai selang itu: delta atau epsilon")
    A("yang disebut lebih dahulu, atau batas pada `min(...)`. Kolom `Sumbu` membedakan pusat")
    A("masukan `a` dari pusat keluaran `L`.")
    A("")
    if not kandidat:
        A("(tidak ada ruas yang memenuhi pola)")
    else:
        A("| Bab | Sub | Label | Macam | Sumbu | Pusat | Lebar | Ujung | Jenis | Asal lebar |")
        A("| ---: | --- | --- | --- | --- | ---: | ---: | --- | --- | --- |")
        for k in kandidat:
            pusat = k["pusat_txt"] if k["pusat_txt"] else "-"
            A(f"| {k['bab']} | {k['subbab']} | {k['label']} | {k['macam']} | {k['sumbu']} | "
              f"{pusat} | {k['lebar_txt'] or '-'} | ({k['ujung_txt'][0]}; {k['ujung_txt'][1]}) | "
              f"{k['jenis']} | {k['asal_lebar']} |")
    A("")
    A("## Bagian penulis: masukan manual yang bukan hasil ekstraksi")
    A("")
    A("Bagian ini ditulis tangan oleh Executor dan menjadi sumber angka bagi field yang")
    A("memakainya. Setiap baris memuat rumus, input, keluaran, dan tempat pemakaiannya,")
    A("sesuai syarat ketertelusuran Auditor pada amar 4.3.")
    A("")
    for nomor, judul, baris in BAGIAN_PENULIS:
        A(f"### {nomor} - {judul}")
        A("")
        A("| Rumus | Input | Keluaran | Dipakai di |")
        A("| --- | --- | --- | --- |")
        for r, i, k, d in baris:
            A(f"| {r} | {i} | {k} | {d} |")
        A("")
    if RALAT_AMAR:
        A("### Ralat atas amar Auditor yang dipakai pada bagian ini")
        A("")
        for i, r in enumerate(RALAT_AMAR, 1):
            A(f"{i}. {r}")
        A("")
    A("## Lokasi tiap angka: label dan konteksnya")
    A("")
    for nb, baris in per_bab.items():
        A(f"### Bab {nb}")
        A("")
        for huruf, v in baris.items():
            if not v["lokasi"]:
                continue
            A(f"**Subbab {huruf}** - {v['jumlah']} kejadian")
            A("")
            for label, val, ctx in v["lokasi"]:
                A(f"- `{val}` [{label}] … {ctx} …")
            A("")
    A("## Riwayat galat pengekstrak")
    A("")
    A("Dicatat supaya Agent lain tidak mengulangi dan supaya hasil `perlu ditelaah` dibaca")
    A("sebagai dugaan galat pengekstrak lebih dahulu, sebelum dicurigai fieldnya.")
    A("")
    for i, g in enumerate(RIWAYAT_GALAT, 1):
        A(f"{i}. {g}")
    A("")
    A("## Yang TIDAK dapat direkonstruksi oleh skrip ini")
    A("")
    A("1. Penurunan angka yang tidak tertulis pada field, misalnya alasan memilih delta 0,1.")
    A("2. Angka pada baris indeks Bagian 3, fokus dan capaian serta batas, karena baris")
    A("   indeksnya hilang dan belum dikirim ulang oleh Auditor.")
    A("3. Angka untuk Bab 7 sampai 17 karena fieldnya belum ditulis.")
    A("4. Rumus umum per subbab yang dulu menjadi isi §1 sampai §12.")
    A("")
    A("Butir 1 dan 4 hanya dapat diisi ulang oleh penulisnya. Butir 2 dan 3 menunggu indeks")
    A("dari Auditor. Sesuai Pasal 39 huruf D.3 angka 3, berkas ini di-commit pada ronde yang")
    A("sama saat ia dibuat agar tidak hilang untuk ketiga kalinya.")
    A("")
    open(KELUAR_MD, "w", encoding="utf-8").write("\n".join(out))
    json.dump(kandidat, open(KELUAR_JSON, "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    return total_kejadian, total_unik, len(out)


def main():
    brief = muat_brief()
    per_bab, kandidat = kumpulkan(brief)
    kj, un, baris = tulis_md(per_bab, kandidat)
    jenis = {}
    for k in kandidat:
        jenis[k["jenis"]] = jenis.get(k["jenis"], 0) + 1
    print(f"bab={len(per_bab)} subbab={sum(len(b) for b in per_bab.values())} "
          f"kejadian_angka={kj} nilai_berbeda={un} kandidat_uji={len(kandidat)}")
    print("rincian jenis:", jenis or "(kosong)")
    print(f"angka_acuan_b03.md ditulis: {baris} baris")
    print(f"kandidat_angka_b03.json ditulis: {len(kandidat)} ruas")

    klausa = klausa_hasil(brief)
    per_bab_klausa = OrderedDict()
    for c in klausa:
        per_bab_klausa[c["bab"]] = per_bab_klausa.get(c["bab"], 0) + 1
    with open(KELUAR_KLAUSA, "w", encoding="utf-8") as fh:
        json.dump({"dibangun_oleh": "bangun_acuan.py (amar A-8, kaidah K-4)",
                   "sumber": "b03_brief_*.py, tiga label: " + ", ".join(LABEL_KLAUSA),
                   "kaidah_ekstraksi": "satu catatan per klausa yang memuat >=1 angka dan "
                                       ">=1 tanda relasi " + RELASI_KLAUSA +
                                       "; tanpa penyaringan kata kunci",
                   "jumlah": len(klausa),
                   "per_bab": {str(k): v for k, v in sorted(per_bab_klausa.items())},
                   "catatan": klausa}, fh, ensure_ascii=False, indent=2)
    print(f"klausa_hasil_b03.json ditulis: {len(klausa)} catatan pada "
          f"{len(per_bab_klausa)} bab")
    print("  per bab: " + ", ".join(f"{k}:{v}" for k, v in sorted(per_bab_klausa.items())))


if __name__ == "__main__":
    main()
