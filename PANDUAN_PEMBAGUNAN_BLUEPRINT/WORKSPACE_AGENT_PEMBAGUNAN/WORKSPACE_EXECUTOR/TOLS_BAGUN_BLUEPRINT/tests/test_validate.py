import unittest

from helpers import make_book, make_blueprint  # noqa: F401
from blueprint_tools import render as R
from blueprint_tools import rules
from blueprint_tools import validate as V
from blueprint_tools.model import Blueprint


def levels(issues):
    return [i.level for i in issues]


class ValidateTests(unittest.TestCase):
    def test_variable_chapter_and_subbab_counts_accepted(self):
        counts = [5, 6, 7, 8, 9, 5, 5, 6, 5, 7, 5, 5, 6, 5, 5, 5, 5]   # 17 bab, subbab bervariasi
        bp = make_blueprint([make_book(14, counts)])
        issues = V.check_spec(bp)
        self.assertEqual(V.errors(issues), [], [str(i) for i in V.errors(issues)])
        self.assertTrue(any(i.level == V.INFO and "8 subbab" in i.message for i in issues))

    def test_more_than_15_bab_is_allowed(self):
        bp = make_blueprint([make_book(2, [5] * 22)])
        self.assertEqual(V.errors(V.check_spec(bp)), [])

    def test_fewer_than_15_bab_rejected(self):
        bp = make_blueprint([make_book(2, [5] * 14)])
        self.assertTrue(any("minimum 15" in i.message for i in V.errors(V.check_spec(bp))))

    def test_fewer_than_5_subbab_rejected(self):
        bp = make_blueprint([make_book(2, [5] * 14 + [4])])
        self.assertTrue(any("minimum 5" in i.message for i in V.errors(V.check_spec(bp))))

    def test_missing_brief_label_rejected(self):
        book = make_book(2, [5] * 15)
        del book.bab[0].subbab[0].brief["Notasi"]
        msgs = [i.message for i in V.errors(V.check_spec(make_blueprint([book])))]
        self.assertTrue(any("kurang label" in m and "Notasi" in m for m in msgs))

    def test_ellipsis_and_template_rejected(self):
        book = make_book(2, [5] * 15)
        book.bab[1].subbab[2].brief["Tujuan"] = "Lanjutkan pembahasan dengan contoh..."
        book.bab[2].subbab[0].brief["Cakupan"] = "Definisikan objek dan domain yang benar-benar digunakan pada subtopik ini."
        msgs = " | ".join(i.message for i in V.errors(V.check_spec(make_blueprint([book]))))
        self.assertIn("tidak boleh", msgs)
        self.assertIn("frasa templat terlarang", msgs)

    def test_banned_sentence_rejected(self):
        book = make_book(2, [5] * 15)
        book.bab[0].subbab[0].brief["Tujuan"] = "Jelaskan konsep dasar."
        self.assertTrue(any("Larangan Brief" in i.message for i in V.errors(V.check_spec(make_blueprint([book])))))

    def test_self_reference_rejected(self):
        book = make_book(2, [5] * 15)
        book.bab[3].subbab[0].brief["Keterkaitan"] = "Bab 4 buku ini, Subbab B untuk konsep yang sama di sini."
        self.assertTrue(any("swa-rujuk" in i.message for i in V.errors(V.check_spec(make_blueprint([book])))))

    def test_reference_to_missing_chapter_rejected(self):
        book = make_book(2, [5] * 15)
        book.bab[0].subbab[0].brief["Keterkaitan"] = "Bab 16 buku ini, Subbab A untuk rujukan yang tidak ada."
        self.assertTrue(any("tidak ada" in i.message for i in V.errors(V.check_spec(make_blueprint([book])))))

    def test_cross_book_reference_checked_within_spec(self):
        a = make_book(2, [5] * 15)
        b = make_book(3, [5] * 15)
        a.bab[0].subbab[0].brief["Keterkaitan"] = "Buku 3 Bab 40 untuk rujukan lintas buku yang tidak ada."
        self.assertTrue(any("Buku 3 Bab 40" in i.message for i in V.errors(V.check_spec(make_blueprint([a, b])))))

    def test_fokus_equal_capaian_rejected(self):
        book = make_book(2, [5] * 15)
        book.bab[0].capaian = book.bab[0].fokus
        self.assertTrue(any("identik" in i.message for i in V.errors(V.check_spec(make_blueprint([book])))))

    def test_duplicate_brief_across_books_rejected(self):
        a = make_book(2, [5] * 15)
        b = make_book(3, [5] * 15)
        shared = "Kalimat yang sama persis dan cukup panjang untuk dicek sebagai duplikat."
        a.bab[0].subbab[0].brief["Notasi"] = shared
        b.bab[5].subbab[1].brief["Notasi"] = shared
        self.assertTrue(any("duplikat" in i.message for i in V.errors(V.check_spec(make_blueprint([a, b])))))

    def test_duplicate_batas_bab_rejected(self):
        a = make_book(2, [5] * 15)
        b = make_book(3, [5] * 15)
        b.bab[0].batas = a.bab[0].batas
        self.assertTrue(any("Batas bab tidak unik" in i.message for i in V.errors(V.check_spec(make_blueprint([a, b])))))

    def test_unfilled_scaffold_rejected(self):
        from blueprint_tools.pipeline import scaffold
        bp = scaffold(16, "Judul", 15, [5])
        msgs = [i.message for i in V.errors(V.check_spec(bp))]
        self.assertTrue(any("belum diisi" in m for m in msgs))

    def test_file_check_accepts_canonical_single_book_file(self):
        """Layout Operator 2026-10-16: satu berkas satu buku, judul berkas = judul buku.

        Pengganti `test_file_check_flags_noncanonical_and_reports_warn`, yang
        mengharapkan WARN "minimum 12 buku per file" (Pasal 5 lama) dan judul berkas
        "Uji" yang berbeda dari judul buku. Pada layout baru kedua keadaan itu justru
        ERROR: berkas satu buku tidak boleh memuat heading tingkat-2 dan judul berkas
        wajib sama dengan judul buku. Ambang 12 buku per file diuji terpisah di
        `test_min_buku_per_file_menunggu_putusan_operator_p2`.
        """
        book = make_book(2, [5] * 15)
        text = R.render_file(make_blueprint([book], file_title=book.title))
        issues, title = V.check_file_text(text, 2)
        self.assertEqual(title, book.title)
        self.assertEqual(V.errors(issues), [])
        # Catatan belum terisi pada data uji sintetis: WARN, bukan ERROR.
        self.assertTrue(any(i.level == V.WARN and "Catatan" in i.where for i in issues))

    def test_file_check_rejects_header_violations(self):
        """Aturan header yang benar-benar ditegakkan pada layout satu buku.

        Judul buku pada berkas satu buku diwarisi dari judul berkas, jadi "judul
        berkas berbeda dari judul buku" tidak teramati di sana; yang ditegakkan
        adalah tepat satu heading tingkat-1 dan judul berkas tidak kosong.
        """
        book = make_book(2, [5] * 15)
        text = R.render_file(make_blueprint([book], file_title=book.title))
        issues, _ = V.check_file_text("# Lain\n\n" + text, 2)
        self.assertTrue(any("tepat satu heading tingkat-1" in i.message for i in V.errors(issues)))

        isi = text[text.index("\n\n") + 2:]
        issues2, judul2 = V.check_file_text("#   \n\n" + isi, 2)
        self.assertEqual(judul2.strip(), "")
        self.assertTrue(any("judul berkas kosong" in i.message for i in V.errors(issues2)))

    def test_pasal_5_dicabut_tidak_ada_ambang_buku_per_file(self):
        """Putusan Operator atas perkara P-2 (2026-10-17): Pasal 5 DICABUT.

        Uji ini dulu di-skip tertulis selama P-2 terbuka. Sesudah Operator memutus
        "cabut", ia diaktifkan sebagai penegas dua arah: konstanta tidak boleh muncul
        lagi di `rules.py`, dan berkas satu buku yang kanonik tidak boleh membawa WARN
        tentang jumlah buku di bawah minimum. Teks normatifnya: panduan baris 153
        (Bagian 3A butir 15), baris 167 (banner pasal dicabut), dan butir checklist
        Pemeriksaan Struktural yang kini menyebut satu berkas satu buku.
        """
        self.assertFalse(hasattr(rules, "MIN_BUKU_PER_FILE"))
        self.assertFalse(hasattr(rules, "DAFTAR_HEADING"))
        book = make_book(2, [5] * 15)
        text = R.render_file(make_blueprint([book], file_title=book.title))
        issues, _ = V.check_file_text(text, 2)
        self.assertFalse(any("minimum 12" in i.message for i in issues))
        self.assertFalse(any("jumlah buku" in i.message and i.level == V.WARN for i in issues))
        self.assertEqual(V.errors(issues), [])

    def test_fokus_capaian_batas_mutu_ditegakkan_bila_terisi(self):
        """Amar A-17 (perkara P-3): penegakan yang sempat ditarik dipulihkan."""
        book = make_book(2, [5] * 15)
        book.bab[1].fokus = "Pendek."
        book.bab[2].capaian = "Capaian dengan elipsis..."
        book.bab[3].batas = book.bab[3].fokus
        msgs = " | ".join(i.message for i in V.errors(V.check_spec(make_blueprint([book]))))
        self.assertIn("terlalu pendek", msgs)
        self.assertIn("tidak boleh", msgs)
        self.assertIn("identik", msgs)

    def test_fokus_capaian_batas_kosong_hasil_parse_bukan_cacat(self):
        """Field itu tidak dirender lagi, jadi berkas hasil parse tidak boleh kena ERROR."""
        book = make_book(2, [5] * 15)
        text = R.render_file(make_blueprint([book], file_title=book.title))
        issues, _ = V.check_file_text(text, 2)
        self.assertEqual(V.errors(issues), [])
        self.assertFalse(any("Fokus bab" in i.where or "Capaian bab" in i.where
                             or "Batas bab" in i.where for i in issues))

    def test_fokus_capaian_batas_unik_lintas_buku_dalam_satu_spec(self):
        a = make_book(2, [5] * 15)
        b = make_book(3, [5] * 15)
        b.bab[4].fokus = a.bab[4].fokus
        b.bab[5].capaian = a.bab[5].capaian
        msgs = [i.message for i in V.errors(V.check_spec(make_blueprint([a, b])))]
        self.assertTrue(any("Fokus bab tidak unik" in m for m in msgs))
        self.assertTrue(any("Capaian bab tidak unik" in m for m in msgs))

    def test_file_check_detects_layout_drift(self):
        book = make_book(2, [5] * 15)
        text = R.render_file(make_blueprint([book]))
        drifted = text.replace("</details>\n\n<details>\n<summary><strong>Bab 2", "</details>\n<details>\n<summary><strong>Bab 2", 1)
        issues, _ = V.check_file_text(drifted)
        self.assertTrue(any(i.level == V.WARN and "menyimpang" in i.message for i in issues))

    def test_rules_constants_match_guide(self):
        """Konstanta yang tidak dipersengketakan (Pasal 6, Pasal 7, Pasal 8).

        `MIN_BUKU_PER_FILE` tidak diuji di sini: lihat
        `test_min_buku_per_file_menunggu_putusan_operator_p2` (perkara P-2).
        """
        self.assertEqual(rules.MIN_BAB_PER_BUKU, 15)
        self.assertEqual(rules.MIN_SUBBAB_PER_BAB, 5)
        self.assertEqual(rules.TARGET_SUBBAB_MAX, 7)
        self.assertEqual(rules.MAX_SUBBAB_PER_BAB, 26)
        self.assertEqual(rules.MIN_TEXT_LEN, 25)
        self.assertEqual(rules.MIN_DUP_LEN, 30)
        self.assertEqual(len(rules.BRIEF_LABELS), 10)
        self.assertEqual(rules.CATATAN_LABEL, "Catatan")
        self.assertFalse(hasattr(rules, "MIN_BUKU_PER_FILE"),
                         "Pasal 5 dicabut Operator 2026-10-16 dan ditegaskan putusan "
                         "P-2 2026-10-17; konstanta tidak boleh muncul lagi")


if __name__ == "__main__":
    unittest.main()
