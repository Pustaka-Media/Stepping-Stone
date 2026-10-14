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

    def test_file_check_flags_noncanonical_and_reports_warn(self):
        book = make_book(2, [5] * 15)
        text = R.render_file(make_blueprint([book]))
        issues, title = V.check_file_text(text)
        self.assertEqual(title, "Uji")
        self.assertTrue(any(i.level == V.WARN and "minimum 12" in i.message for i in issues))
        self.assertEqual(V.errors(issues), [])

    def test_file_check_detects_layout_drift(self):
        book = make_book(2, [5] * 15)
        text = R.render_file(make_blueprint([book]))
        drifted = text.replace("</details>\n\n<details>\n<summary><strong>Bab 2", "</details>\n<details>\n<summary><strong>Bab 2", 1)
        issues, _ = V.check_file_text(drifted)
        self.assertTrue(any(i.level == V.WARN and "menyimpang" in i.message for i in issues))

    def test_rules_constants_match_guide(self):
        self.assertEqual(rules.MIN_BUKU_PER_FILE, 12)
        self.assertEqual(rules.MIN_BAB_PER_BUKU, 15)
        self.assertEqual(rules.MIN_SUBBAB_PER_BAB, 5)
        self.assertEqual(len(rules.BRIEF_LABELS), 10)


if __name__ == "__main__":
    unittest.main()
