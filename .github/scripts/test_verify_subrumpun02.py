"""Regresi pemeriksa tambahan. Jalankan: python3 -m unittest discover -s .github/scripts -v"""
from fractions import Fraction
import unittest

from verify_subrumpun02 import calculate, example_parts, normalized_example, numeric_equations, plain, roman_value, run, typed_claims, verify_key, words_value


class TextTests(unittest.TestCase):
    def test_bare_inequality_is_not_a_tag(self):
        self.assertEqual(plain('<p>−8 < −3 dan 5 > 2 &amp; 1</p>'), '−8 < −3 dan 5 > 2 & 1')

    def test_example_with_thousands(self):
        self.assertEqual(example_parts('<p>Contoh: baca 1.234. Pengerjaan: seribu dua ratus tiga puluh empat. Latihan: baca 2.345. Kunci: dua ribu tiga ratus empat puluh lima.</p>')[2], 'baca 2.345')


    def test_number_normalization_is_only_a_signal(self):
        self.assertEqual(normalized_example('hitung 2 + 3 = 5'), normalized_example('hitung 40 + 50 = 90'))
        self.assertNotEqual(normalized_example('hitung 2 + 3'), normalized_example('hitung 2 × 3'))
        self.assertEqual(normalized_example('bacalah dua', True), normalized_example('bacalah 2', True))


class ArithmeticTests(unittest.TestCase):
    def test_signed_chain(self):
        self.assertEqual(calculate('10 − −3'), 13)
        self.assertEqual(calculate('−3 + 7'), 4)

    def test_abs_and_order(self):
        self.assertEqual(calculate('|−7 − 2|'), 9)
        self.assertEqual(calculate('2 + 3 × (−4)'), -10)

    def test_indonesian_group_and_decimal(self):
        self.assertEqual(calculate('1.250 − 2.500'), -1250)
        self.assertEqual(calculate('2,5 × 10^3'), 2500)
        self.assertEqual(calculate('5 ÷ 2'), Fraction(5, 2))

    def test_no_code_execution(self):
        with self.assertRaises((ValueError, SyntaxError)):
            calculate('__import__("os").getcwd()')

    def test_equations_do_not_match_a_suffix(self):
        pairs = list(numeric_equations('25 + 50 − 25 = 50 poin; 4×100 + 2×10 + 4×1 = 424.'))
        self.assertEqual(len(pairs), 2)
        self.assertTrue(all(valid for _, valid, _ in pairs))

    def test_complete_chain(self):
        pairs = list(numeric_equations('10 − −3 = 10 + 3 = 13.'))
        self.assertEqual(len(pairs), 1)
        self.assertTrue(pairs[0][1])

    def test_actual_bad_equation_is_reported(self):
        pairs = list(numeric_equations('−3 + 7 = 10.'))
        self.assertEqual(len(pairs), 1)
        self.assertFalse(pairs[0][1])

    def test_wrong_student_example_does_not_hide_correction(self):
        pairs = list(numeric_equations('seorang siswa menulis −3 + 7 = 10; tunjukkan kesalahannya. Yang benar −3 + 7 = 4.'))
        self.assertEqual(len(pairs), 2)
        self.assertEqual(pairs[0][1:], (False, True))
        self.assertEqual(pairs[1][1:], (True, False))

    def test_remainder_is_not_an_exact_quotient(self):
        self.assertEqual(list(numeric_equations('627 ÷ 60 = 10 jam sisa 27 menit')), [])


class KeyTests(unittest.TestCase):
    def test_minute_remainder(self):
        self.assertEqual(verify_key('ubah 453 menit menjadi jam dan menit', '7 jam 33 menit'), ('jam-menit', True))
        self.assertEqual(verify_key('ubah 453 menit menjadi jam dan menit', '6 jam 93 menit'), ('jam-menit', False))

    def test_normalized_scientific_coefficient(self):
        self.assertEqual(verify_key('tuliskan 10.000 dalam notasi ilmiah', '10 × 10^3'), ('notasi ilmiah', False))
        self.assertEqual(verify_key('tuliskan 10.000 dalam notasi ilmiah', '1 × 10^4'), ('notasi ilmiah', True))

    def test_difference_is_nonnegative(self):
        self.assertEqual(verify_key('pada tabel tertulis 2.000 kg dan 3.000 kg; berapa selisihnya', '−1.000 kg'), ('selisih', False))

    def test_equal_temperatures_not_more_cold(self):
        self.assertEqual(verify_key('mana yang lebih dingin, −3°C atau −3°C', '−3°C'), ('suhu', False))

    def test_independent_indonesian_words(self):
        self.assertEqual(words_value('empat ribu lima ratus dua puluh tujuh'), 4527)
        self.assertEqual(words_value('dua ratus tiga puluh satu'), 231)
        self.assertEqual(words_value('sebelas juta seribu satu'), 11_001_001)

    def test_roman_constraints(self):
        self.assertEqual(roman_value('MCMXLIX'), 1949)
        for invalid in ('IIII', 'IL', '', 'VV'):
            with self.assertRaises(ValueError):
                roman_value(invalid)

    def test_zero_and_binary(self):
        self.assertEqual(verify_key('ubah 48 ke biner', '110000'), ('basis', True))
        self.assertEqual(verify_key('ubah 48 ke biner', '48'), ('basis', False))

    def test_unknown_question_is_not_a_pass(self):
        self.assertIsNone(verify_key('jelaskan sejarah bilangan', 'benar'))


class ExtendedRegressionTests(unittest.TestCase):
    def test_typed_binary_equality(self):
        self.assertEqual(list(numeric_equations('dalam biner 20 = 10100; selesai.'))[0][1], True)
        self.assertEqual(list(numeric_equations('biner: 20 = 11000; selesai.'))[0][1], False)

    def test_thousands_comparison_not_suffix(self):
        claims = list(typed_claims('701.750 lebih kecil dari 707.250.'))
        self.assertEqual(len(claims), 1)
        self.assertTrue(claims[0][2])
        self.assertIn('701.750', claims[0][1])

    def test_equal_negative_numbers_not_strictly_ordered(self):
        self.assertFalse(list(typed_claims('−3 < −3'))[0][2])
        self.assertFalse(list(typed_claims('−8°C lebih dingin daripada −8°C'))[0][2])

    def test_misconception_not_presented_as_fact(self):
        claims = list(typed_claims('Jebakannya adalah menganggap −4 lebih besar daripada 0, padahal −4 lebih kecil dari 0.'))
        self.assertEqual(len(claims), 1)
        self.assertTrue(claims[0][2])

    def test_claimed_average_not_added_to_data(self):
        self.assertEqual(verify_key('seorang siswa menyebut rata-rata suhu −6°C, 2°C, dan 1°C adalah 1°C; periksa', 'keliru; rata-rata −1°C karena jumlah data −3 dan banyak data 3'), ('rata-rata', True))
        self.assertFalse(verify_key('hitung rata-rata suhu −6°C, 2°C, dan 1°C', '1°C')[1])

    def test_wrapped_arithmetic_and_distance(self):
        self.assertEqual(verify_key('Nia di warung ibu menjumpai keadaan serupa: hitung 8 − −8', '16'), ('aritmetika', True))
        self.assertEqual(verify_key('hitung jarak antara −9 dan 5 pada garis bilangan', '14'), ('jarak', True))

    def test_remainder_convention(self):
        q = 'tentukan hasil bagi bulat dan sisa dari −29 oleh 6 dengan sisa tak negatif'
        self.assertTrue(verify_key(q, 'q = −5 dan r = 1')[1])
        self.assertFalse(verify_key(q, 'q = −4 dan r = 5')[1])

    def test_small_scientific_number(self):
        q = 'tuliskan 0,00063 dalam notasi ilmiah'
        self.assertTrue(verify_key(q, '6,3 × 10^(−4)')[1])
        self.assertFalse(verify_key(q, '6,3 × 10^4')[1])

    def test_surface_domain_cannot_be_absolute_valued(self):
        q = 'laporan menyatakan penyelam dari −30 meter naik 35 meter dan tetap di bawah permukaan; apakah laporan konsisten'
        self.assertTrue(verify_key(q, 'tidak; posisi formal +5 meter di atas permukaan, sehingga asumsi tetap di air dilanggar')[1])
        self.assertFalse(verify_key(q, 'ya; kedalamannya 5 meter di bawah permukaan')[1])

    def test_binary_shift_direction_and_value(self):
        q = 'seorang siswa mengalikan 10 yang ditulis 1010 biner dengan dua dan memperoleh 10100 biner; periksa'
        self.assertTrue(verify_key(q, 'benar; geser ke kiri memberi 10100 biner yang bernilai 20 desimal')[1])
        self.assertFalse(verify_key(q, 'benar; geser ke kanan memberi 10100 biner yang bernilai 20 desimal')[1])

    def test_correct_student_claim_not_automatically_wrong(self):
        q = 'seorang siswa menulis −7 + 5 = −2; periksa tanpa menganggapnya pasti salah'
        self.assertTrue(verify_key(q, 'benar; −2 − 5 = −7')[1])
        self.assertFalse(verify_key(q, 'keliru; −2 − 5 = −7')[1])

    def test_thermometer_and_mayan_places(self):
        q = 'Nia melihat penunjuk termometer lima selang di bawah nol; tiap selang bernilai 2 derajat Celsius; berapa suhu terbaca'
        self.assertTrue(verify_key(q, '−10°C')[1])
        self.assertFalse(verify_key(q, '−5°C')[1])
        self.assertTrue(verify_key('dua tingkat Maya ditransliterasikan (3, 4); berapa nilainya', '64 desimal')[1])
        self.assertFalse(verify_key('dua tingkat Maya ditransliterasikan (3, 4); berapa nilainya', '34 desimal')[1])

    def test_round_each_term_not_the_total(self):
        q = 'percetakan menerima pesanan 5.480 dan 3.490 lembar; taksir total dengan membulatkan setiap pesanan ke ribuan'
        self.assertTrue(verify_key(q, '8.000 lembar')[1])
        self.assertFalse(verify_key(q, '9.000 lembar')[1])

    def test_current_document_regression(self):
        report = run()
        self.assertEqual(report['jumlah_error'], 0, report['error'])
        self.assertEqual(report['hitungan']['brief'], 424)
        self.assertEqual(report['hitungan']['kutipan_butir2'], 424)
        self.assertEqual(report['hitungan']['sumber_terpisah'], 424)
        self.assertEqual(report['duplikasi_terselubung']['angka_saja']['kelompok'], 45)
        self.assertEqual(report['duplikasi_terselubung']['angka_saja']['brief'], 169)
        self.assertEqual(report['duplikasi_terselubung']['angka_dan_kata_bilangan']['kelompok'], 50)
        self.assertEqual(report['duplikasi_terselubung']['angka_dan_kata_bilangan']['brief'], 187)
        self.assertGreaterEqual(report['hitungan']['kunci_terhitung'], 419)
        self.assertLessEqual(set(report['kunci_belum_diperiksa']), {'B07-12C', 'B08-17E', 'B09-01E', 'B09-13E', 'B09-15E'})


if __name__ == '__main__':
    unittest.main()
