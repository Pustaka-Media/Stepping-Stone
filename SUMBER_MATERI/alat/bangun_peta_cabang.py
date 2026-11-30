#!/usr/bin/env python3
"""
Pembangun peta cabang & rumpun.

Membaca struktur nyata BLUEPRINT_PRODUKSI_EBOOK/ lalu menghasilkan
SUMBER_MATERI/00_registry/peta_cabang.json berisi 95 cabang dan 578 rumpun,
lengkap dengan kunci pencarian (query key) per cabang untuk dipakai n8n.

Jalankan dari akar repository:
    python3 SUMBER_MATERI/alat/bangun_peta_cabang.py

Sifat: idempoten. Menimpa keluaran lama. Tidak menyentuh BLUEPRINT_PRODUKSI_EBOOK/.
"""
import json
import os
import re
import sys

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SUMBER_BUKU = os.path.join(AKAR, "BLUEPRINT_PRODUKSI_EBOOK")
KELUARAN = os.path.join(AKAR, "SUMBER_MATERI", "00_registry", "peta_cabang.json")

# ---------------------------------------------------------------- LCC per bidang
LCC_BIDANG = {
    "01. MATEMATIKA": ["QA", "QA1-QA939"],
    "02. TEKNIK MESIN": ["TJ", "TJ1-TJ1570"],
    "03. FISIKA": ["QC", "QC1-QC999"],
    "04. KELISTRIKAN": ["TK", "TK1-TK9999"],
    "05. KEDOKTERAN DAN ILMU KESEHATAN": ["R", "R-RZ", "RT"],
    "06. BIOLOGI": ["QH", "QK", "QL", "QH301-QH705"],
    "07. KIMIA": ["QD", "QD1-QD999"],
    "08. ILMU KOMPUTER": ["QA76", "QA75.5-QA76.95"],
    "09. ILMU LINGKUNGAN": ["GE", "TD", "GE1-GE350", "TD1-TD1066"],
    "10. TEKNIK SIPIL": ["TA", "TC", "TE", "TG", "TA1-TA995"],
    "11. PENDIDIKAN": ["L", "L7-L999"],
    "12. PSIKOLOGI": ["BF", "BF1-BF990"],
}

# --------------------------------------------------- nama Inggris per cabang (95)
INGGRIS = {
    "Aljabar": "algebra",
    "Aritmatika": "arithmetic",
    "Calculus": "calculus",
    "Geometri": "geometry",
    "Logika Matematika": "mathematical logic",
    "Matematika Diskrit": "discrete mathematics",
    "Matematika Keuangan": "financial mathematics",
    "Matematika Terapan": "applied mathematics",
    "Persamaan Diferensial": "differential equations",
    "Probabilitas": "probability theory",
    "Statistika": "statistics",
    "Teori Bilangan": "number theory",
    "Topologi": "topology",
    "Trigonometri": "trigonometry",
    "Konstruksi dan Perancangan Mekanikal": "machine design and mechanical construction",
    "Kontrol Mekatronika dan Robotika": "mechatronics control and robotics",
    "Konversi Energi dan Termofluida": "energy conversion and thermofluids",
    "Material dan Metalurgi": "materials science and metallurgy",
    "Rekayasa Terapan dan Keandalan": "applied engineering and reliability engineering",
    "Teknik Produksi dan Manufaktur": "production engineering and manufacturing",
    "Astrofisika, Kosmologi, dan Relativitas": "astrophysics, cosmology and relativity",
    "Elektromagnetisme": "electromagnetism",
    "Fisika Atom, Molekul, dan Optik": "atomic, molecular and optical physics",
    "Fisika Kuantum": "quantum physics",
    "Fisika Nuklir dan Partikel": "nuclear and particle physics",
    "Fisika Zat Padat dan Material": "solid state physics and materials",
    "Landasan dan Metode Fisika": "foundations and methods of physics",
    "Mekanika Klasik": "classical mechanics",
    "Termodinamika dan Fisika Statistik": "thermodynamics and statistical physics",
    "Elektronika, Semikonduktor, dan Mikroelektronika": "electronics, semiconductors and microelectronics",
    "Instalasi, Proteksi, dan Keselamatan Listrik": "electrical installation, protection and safety",
    "Mesin Listrik, Motor, dan Transformator": "electrical machines, motors and transformers",
    "Rangkaian Listrik dan Elektromagnetik": "electric circuits and electromagnetics",
    "Sistem Kendali dan Instrumentasi": "control systems and instrumentation",
    "Sistem Tenaga, Pembangkit, dan Distribusi": "power systems, generation and distribution",
    "Telekomunikasi, Jaringan, dan Pengolahan Sinyal": "telecommunications, networks and signal processing",
    "Bedah, Anestesi, dan Pencitraan Diagnostik": "surgery, anesthesiology and diagnostic imaging",
    "Farmakologi dan Farmasi": "pharmacology and pharmacy",
    "Ilmu Dasar Kedokteran": "basic medical sciences",
    "Kedokteran Gigi": "dentistry",
    "Kedokteran Klinis dan Penyakit Dalam": "clinical medicine and internal medicine",
    "Keperawatan": "nursing",
    "Kesehatan Masyarakat, Administrasi, dan Profesi Kesehatan": "public health, health administration and health professions",
    "Psikiatri dan Kesehatan Mental": "psychiatry and mental health",
    "Anatomi dan Fisiologi Makhluk Hidup": "anatomy and physiology",
    "Biologi Sel dan Molekuler": "cell and molecular biology",
    "Bioteknologi dan Bioinformatika": "biotechnology and bioinformatics",
    "Botani dan Dunia Tumbuhan": "botany and plant science",
    "Ekologi dan Konservasi": "ecology and conservation biology",
    "Genetika dan Evolusi": "genetics and evolution",
    "Mikrobiologi": "microbiology",
    "Zoologi dan Dunia Hewan": "zoology and animal science",
    "Biokimia": "biochemistry",
    "Kimia Analitik": "analytical chemistry",
    "Kimia Anorganik": "inorganic chemistry",
    "Kimia Fisik dan Teoritis": "physical and theoretical chemistry",
    "Kimia Organik": "organic chemistry",
    "Kimia Polimer dan Material": "polymer and materials chemistry",
    "Kimia Terapan, Industri, dan Lingkungan": "applied, industrial and environmental chemistry",
    "Algoritma dan Struktur Data": "algorithms and data structures",
    "Basis Data dan Sains Data": "database systems and data science",
    "Grafika, Antarmuka, dan Multimedia": "computer graphics, human computer interaction and multimedia",
    "Jaringan Komputer dan Keamanan Siber": "computer networks and cybersecurity",
    "Kecerdasan Artifisial dan Pembelajaran Mesin": "artificial intelligence and machine learning",
    "Pemrograman dan Bahasa Pemrograman": "programming and programming languages",
    "Rekayasa Perangkat Lunak": "software engineering",
    "Sistem Operasi dan Arsitektur Komputer": "operating systems and computer architecture",
    "Energi, Limbah, dan Daur Ulang": "energy, waste management and recycling",
    "Hidrologi dan Sumber Daya Air": "hydrology and water resources",
    "Iklim, Atmosfer, dan Cuaca": "climate, atmosphere and weather",
    "Ilmu Kebumian dan Mitigasi Bencana": "earth science and disaster mitigation",
    "Kebijakan Lingkungan, AMDAL, dan Keberlanjutan": "environmental policy, environmental impact assessment and sustainability",
    "Konservasi dan Sumber Daya Alam": "nature conservation and natural resources",
    "Sains Lingkungan dan Pengendalian Pencemaran": "environmental science and pollution control",
    "Air Bersih, Sanitasi, dan Drainase": "water supply, sanitation and drainage engineering",
    "Geoteknik, Fondasi, dan Terowongan": "geotechnical engineering, foundations and tunneling",
    "Konstruksi, Material, dan Manajemen Proyek": "construction, building materials and project management",
    "Survei, Pemetaan, dan Geomatika": "surveying, mapping and geomatics",
    "Teknik Keairan, Bendungan, dan Irigasi": "water resources engineering, dams and irrigation",
    "Teknik Struktur dan Jembatan": "structural engineering and bridge engineering",
    "Transportasi, Jalan Raya, dan Lalu Lintas": "transportation, highway and traffic engineering",
    "Evaluasi dan Asesmen Pendidikan": "educational assessment and evaluation",
    "Kurikulum dan Pembelajaran": "curriculum and instruction",
    "Pendidikan Anak Usia Dini dan Dasar": "early childhood and primary education",
    "Pendidikan Khusus dan Inklusif": "special and inclusive education",
    "Teknologi, Manajemen, dan Kebijakan Pendidikan": "educational technology, management and policy",
    "Teori dan Filosofi Pendidikan": "educational theory and philosophy",
    "Konseling dan Psikoterapi": "counseling and psychotherapy",
    "Psikologi Industri dan Organisasi": "industrial and organizational psychology",
    "Psikologi Klinis dan Psikopatologi": "clinical psychology and psychopathology",
    "Psikologi Kognitif dan Neuropsikologi": "cognitive psychology and neuropsychology",
    "Psikologi Perkembangan": "developmental psychology",
    "Psikologi Sosial dan Kepribadian": "social and personality psychology",
    "Psikologi Umum dan Eksperimental": "general and experimental psychology",
    "Psikometri dan Pengukuran Psikologi": "psychometrics and psychological measurement",
}

# ------------------------------------------------- kunci pembeda manual (prioritas)
MANUAL = {
    "Aljabar": {
        "kunci_pembeda": ["algebra", "aljabar", "grup", "ring", "field", "modul", "polinomial", "ruang vektor", "transformasi linear"],
        "kunci_pengecualian": ["aritmetika sekolah dasar", "kalkulus", "trigonometri", "statistika"],
        "saudara_kembar": ["Aritmatika", "Teori Bilangan", "Trigonometri"],
        "sumber_utama": ["openstax_github", "openalex", "crossref", "doaj", "wikibooks_id"],
    },
    "Aritmatika": {
        "kunci_pembeda": ["aritmetika", "arithmetic", "bilangan", "pecahan", "faktor persekutuan", "kelipatan", "operasi dasar"],
        "kunci_pengecualian": ["struktur aljabar", "grup", "ring", "kalkulus"],
        "saudara_kembar": ["Aljabar", "Teori Bilangan"],
        "sumber_utama": ["openstax_github", "openalex", "doaj", "wikibooks_id"],
    },
    "Calculus": {
        "kunci_pembeda": ["kalkulus", "calculus", "limit", "turunan", "integral", "deret", "diferensial"],
        "kunci_pengecualian": ["persamaan diferensial", "aljabar elementer", "geometri analitik"],
        "saudara_kembar": ["Persamaan Diferensial", "Matematika Terapan"],
        "sumber_utama": ["openstax_github", "openalex", "arxiv", "doaj"],
    },
    "Geometri": {
        "kunci_pembeda": ["geometri", "geometry", "bidang", "bangun ruang", "transformasi geometri", "kekongruenan", "kesebangunan"],
        "kunci_pengecualian": ["trigonometri", "topologi", "geometri diferensial"],
        "saudara_kembar": ["Trigonometri", "Topologi"],
        "sumber_utama": ["openstax_github", "openalex", "doaj", "wikibooks_id"],
    },
    "Logika Matematika": {
        "kunci_pembeda": ["logika matematika", "mathematical logic", "proposisi", "predikat", "pembuktian", "inferensi", "kebenaran"],
        "kunci_pengecualian": ["logika pemrograman", "filsafat logika", "matematika diskrit terapan"],
        "saudara_kembar": ["Matematika Diskrit"],
        "sumber_utama": ["openalex", "doaj", "arxiv", "wikibooks_id"],
    },
    "Matematika Diskrit": {
        "kunci_pembeda": ["matematika diskrit", "discrete mathematics", "kombinatorika", "graf", "relasi", "rekursi", "pencacahan"],
        "kunci_pengecualian": ["logika proposisional murni", "algoritma pemrograman", "struktur data"],
        "saudara_kembar": ["Logika Matematika", "Algoritma dan Struktur Data"],
        "sumber_utama": ["openalex", "doaj", "arxiv", "openstax_github"],
    },
    "Matematika Keuangan": {
        "kunci_pembeda": ["matematika keuangan", "financial mathematics", "bunga", "anuitas", "nilai waktu uang", "obligasi", "amortisasi"],
        "kunci_pengecualian": ["akuntansi", "manajemen keuangan", "investasi portofolio"],
        "saudara_kembar": ["Probabilitas", "Statistika"],
        "sumber_utama": ["openalex", "crossref", "doaj"],
    },
    "Matematika Terapan": {
        "kunci_pembeda": ["matematika terapan", "applied mathematics", "pemodelan matematis", "optimasi", "metode numerik"],
        "kunci_pengecualian": ["matematika murni", "fisika matematis"],
        "saudara_kembar": ["Calculus", "Persamaan Diferensial"],
        "sumber_utama": ["openalex", "arxiv", "doaj"],
    },
    "Persamaan Diferensial": {
        "kunci_pembeda": ["persamaan diferensial", "differential equations", "persamaan diferensial biasa", "persamaan diferensial parsial", "masalah nilai awal"],
        "kunci_pengecualian": ["kalkulus dasar", "turunan fungsi elementer"],
        "saudara_kembar": ["Calculus", "Matematika Terapan"],
        "sumber_utama": ["openalex", "arxiv", "doaj", "openstax_github"],
    },
    "Probabilitas": {
        "kunci_pembeda": ["probabilitas", "probability", "peluang", "variabel acak", "distribusi peluang", "teorema bayes"],
        "kunci_pengecualian": ["statistika inferensial", "statistika deskriptif", "matematika keuangan"],
        "saudara_kembar": ["Statistika", "Matematika Keuangan"],
        "sumber_utama": ["openalex", "doaj", "openstax_github"],
    },
    "Statistika": {
        "kunci_pembeda": ["statistika", "statistics", "uji hipotesis", "regresi", "anova", "estimasi", "sampling"],
        "kunci_pengecualian": ["teori peluang murni", "pembelajaran mesin", "ekonometrika"],
        "saudara_kembar": ["Probabilitas", "Basis Data dan Sains Data"],
        "sumber_utama": ["openalex", "doaj", "crossref", "openstax_github"],
    },
    "Teori Bilangan": {
        "kunci_pembeda": ["teori bilangan", "number theory", "keterbagian", "bilangan prima", "kongruensi", "modulo", "diofantin"],
        "kunci_pengecualian": ["aritmetika sekolah", "aljabar abstrak umum"],
        "saudara_kembar": ["Aritmatika", "Aljabar"],
        "sumber_utama": ["openalex", "arxiv", "doaj", "wikibooks_id"],
    },
    "Topologi": {
        "kunci_pembeda": ["topologi", "topology", "ruang topologi", "keterhubungan", "kekompakan", "homeomorfisme"],
        "kunci_pengecualian": ["topologi jaringan komputer", "geometri elementer"],
        "saudara_kembar": ["Geometri", "Aljabar"],
        "sumber_utama": ["openalex", "arxiv", "doaj"],
    },
    "Trigonometri": {
        "kunci_pembeda": ["trigonometri", "trigonometry", "sinus", "kosinus", "tangen", "identitas trigonometri", "segitiga"],
        "kunci_pengecualian": ["geometri bidang umum", "deret fourier", "kalkulus"],
        "saudara_kembar": ["Geometri", "Aljabar"],
        "sumber_utama": ["openstax_github", "openalex", "doaj", "wikibooks_id"],
    },
    # --- sampel lintas bidang; sisanya otomatis, dinaikkan statusnya pada ronde penajaman
    "Keperawatan": {
        "kunci_pembeda": ["keperawatan", "nursing", "asuhan keperawatan", "diagnosis keperawatan", "intervensi keperawatan"],
        "kunci_pengecualian": ["kedokteran klinis", "farmakologi murni", "kebidanan"],
        "saudara_kembar": ["Kedokteran Klinis dan Penyakit Dalam", "Kesehatan Masyarakat, Administrasi, dan Profesi Kesehatan"],
        "sumber_utama": ["europe_pmc", "openalex", "doaj", "crossref"],
    },
}


def kunci_dari_nama(nama: str) -> list:
    """Pecah nama cabang menjadi kunci pencarian kasar (fallback otomatis)."""
    bersih = re.sub(r"[^0-9A-Za-zÀ-ÿ ]+", " ", nama).strip()
    bagian = [b.strip().lower() for b in re.split(r",| dan |&", bersih) if b.strip()]
    kunci = []
    for b in bagian:
        if len(b) > 2 and b not in kunci:
            kunci.append(b)
    inggris = INGGRIS.get(nama)
    if inggris:
        kunci.append(inggris)
    return kunci


def hitung_buku(daftar_berkas):
    return len([f for f in daftar_berkas if f.startswith("Blueprint Buku") and f.endswith(".md")])


def slug(teks: str) -> str:
    """Ubah nama menjadi pengenal pendek yang stabil, contoh 'Aljabar' -> 'aljabar'."""
    teks = re.sub(r"^\d+\.\s*", "", teks.strip().lower())
    teks = re.sub(r"[^a-z0-9]+", "-", teks).strip("-")
    return teks


def hitung_isi(jalur_rumpun):
    """Hitung bab dan Brief pada satu rumpun untuk menandai mana yang sudah berbahan."""
    bab = 0
    brief = 0
    for nama in os.listdir(jalur_rumpun):
        if not (nama.startswith("Blueprint Buku") and nama.endswith(".md")):
            continue
        try:
            with open(os.path.join(jalur_rumpun, nama), "r", encoding="utf-8", errors="ignore") as f:
                isi = f.read()
        except OSError:
            continue
        bab += isi.count("<summary><strong>Bab ")
        brief += isi.count("**Brief:**")
    return bab, brief


def main():
    if not os.path.isdir(SUMBER_BUKU):
        sys.exit(f"Tidak menemukan folder {SUMBER_BUKU}")

    cabang_keluar = []
    total_buku = 0
    for bidang in sorted(os.listdir(SUMBER_BUKU)):
        jalur_bidang = os.path.join(SUMBER_BUKU, bidang)
        if not os.path.isdir(jalur_bidang):
            continue
        for cabang in sorted(os.listdir(jalur_bidang)):
            jalur_cabang = os.path.join(jalur_bidang, cabang)
            if not os.path.isdir(jalur_cabang):
                continue
            daftar_rumpun = []
            buku_cabang = 0
            bab_cabang = 0
            brief_cabang = 0
            for rumpun in sorted(os.listdir(jalur_cabang)):
                jalur_rumpun = os.path.join(jalur_cabang, rumpun)
                if not os.path.isdir(jalur_rumpun):
                    continue
                berkas = os.listdir(jalur_rumpun)
                n = hitung_buku(berkas)
                buku_cabang += n
                n_bab, n_brief = hitung_isi(jalur_rumpun)
                bab_cabang += n_bab
                brief_cabang += n_brief
                daftar_rumpun.append(
                    {
                        "nama_rumpun": rumpun,
                        "jumlah_buku": n,
                        "jumlah_bab_terisi": n_bab,
                        "jumlah_brief_terisi": n_brief,
                        "sudah_berbahan": n_brief > 0,
                        "kunci_query": kunci_dari_nama(re.sub(r"^\d+\.\s*", "", rumpun)),
                    }
                )
            total_buku += buku_cabang
            manual = MANUAL.get(cabang, {})
            cabang_keluar.append(
                {
                    "id_cabang": f"{bidang.split('.')[0]}-{slug(cabang)}",
                    "bidang": bidang,
                    "cabang": cabang,
                    "nama_inggris": INGGRIS.get(cabang, cabang.lower()),
                    "path": os.path.relpath(jalur_cabang, AKAR).replace(os.sep, "/"),
                    "lcc": LCC_BIDANG.get(bidang, []),
                    "jumlah_rumpun": len(daftar_rumpun),
                    "jumlah_buku": buku_cabang,
                    "jumlah_bab_terisi": bab_cabang,
                    "jumlah_brief_terisi": brief_cabang,
                    "kunci_pembeda": manual.get("kunci_pembeda", kunci_dari_nama(cabang)),
                    "kunci_pengecualian": manual.get("kunci_pengecualian", []),
                    "saudara_kembar": manual.get("saudara_kembar", []),
                    "sumber_utama": manual.get(
                        "sumber_utama", ["openalex", "crossref", "doaj", "wikibooks_id"]
                    ),
                    "status_pemetaan": "manual" if manual else "otomatis",
                    "rumpun": daftar_rumpun,
                }
            )

    keluaran = {
        "schema_version": "1.0.0",
        "dibangun_oleh": "SUMBER_MATERI/alat/bangun_peta_cabang.py",
        "sumber_kebenaran": "struktur folder BLUEPRINT_PRODUKSI_EBOOK/",
        "jumlah_bidang": len({c["bidang"] for c in cabang_keluar}),
        "jumlah_cabang": len(cabang_keluar),
        "jumlah_rumpun": sum(c["jumlah_rumpun"] for c in cabang_keluar),
        "jumlah_buku": total_buku,
        "jumlah_rumpun_sudah_berbahan": sum(
            1 for c in cabang_keluar for r in c["rumpun"] if r["sudah_berbahan"]
        ),
        "jumlah_cabang_pemetaan_manual": len([c for c in cabang_keluar if c["status_pemetaan"] == "manual"]),
        "catatan": (
            "Entri berstatus 'otomatis' memakai nama cabang sebagai kunci pencarian; "
            "wajib dinaikkan ke 'manual' sebelum cabang tersebut masuk antrean produksi, "
            "supaya tidak menghasilkan korpus yang tumpang tindih dengan cabang saudara."
        ),
        "cabang": cabang_keluar,
    }

    os.makedirs(os.path.dirname(KELUARAN), exist_ok=True)
    with open(KELUARAN, "w", encoding="utf-8") as f:
        json.dump(keluaran, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"bidang={keluaran['jumlah_bidang']} cabang={keluaran['jumlah_cabang']} "
          f"rumpun={keluaran['jumlah_rumpun']} buku={keluaran['jumlah_buku']} "
          f"rumpun_berbahan={keluaran['jumlah_rumpun_sudah_berbahan']} "
          f"manual={keluaran['jumlah_cabang_pemetaan_manual']}")
    print(f"keluaran: {os.path.relpath(KELUARAN, AKAR)}")


if __name__ == "__main__":
    main()
