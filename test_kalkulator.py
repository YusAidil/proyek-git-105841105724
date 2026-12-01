from contextlib import redirect_stdout
from io import StringIO
import unittest
from unittest.mock import patch

from kalkulator import hitung, main


class HitungTests(unittest.TestCase):
    def test_tambah(self):
        self.assertEqual(hitung("1", 2, 3), 5)

    def test_tambah_desimal(self):
        self.assertAlmostEqual(hitung("1", 1.25, 2.5), 3.75)

    def test_kurang(self):
        self.assertEqual(hitung("2", 7, 4), 3)

    def test_kali(self):
        self.assertEqual(hitung("3", 6, 7), 42)

    def test_bagi(self):
        self.assertEqual(hitung("4", 8, 2), 4)

    def test_bagi_hasil_pecahan(self):
        self.assertAlmostEqual(hitung("4", 5, 2), 2.5)

    def test_bagi_dengan_nol(self):
        with self.assertRaisesRegex(ValueError, "nol"):
            hitung("4", 5, 0)

    def test_input_bukan_angka_menampilkan_pesan(self):
        keluaran = StringIO()
        with patch("builtins.input", side_effect=["1", "abc", "0"]):
            with redirect_stdout(keluaran):
                main()
        self.assertIn("Input tidak valid: Masukkan angka yang valid.", keluaran.getvalue())
        self.assertIn("Sampai jumpa!", keluaran.getvalue())

    def test_menu_menampilkan_versi_aplikasi(self):
        keluaran = StringIO()
        with patch("builtins.input", side_effect=["0"]):
            with redirect_stdout(keluaran):
                main()
        self.assertIn("Kalkulator Interaktif v1.0.0", keluaran.getvalue())

    def test_pembagian_nol_di_cli_tidak_menghentikan_program(self):
        keluaran = StringIO()
        with patch("builtins.input", side_effect=["4", "10", "0", "0"]):
            with redirect_stdout(keluaran):
                main()
        self.assertIn(
            "Input tidak valid: Pembagian dengan nol tidak diizinkan.",
            keluaran.getvalue(),
        )
        self.assertIn("Sampai jumpa!", keluaran.getvalue())

    def test_riwayat_kosong_menampilkan_pesan(self):
        keluaran = StringIO()
        with patch("builtins.input", side_effect=["5", "0"]):
            with redirect_stdout(keluaran):
                main()
        self.assertIn("Belum ada riwayat perhitungan.", keluaran.getvalue())

    def test_riwayat_menyimpan_perhitungan_berhasil(self):
        keluaran = StringIO()
        with patch("builtins.input", side_effect=["1", "2", "3", "5", "0"]):
            with redirect_stdout(keluaran):
                main()
        self.assertIn("2 + 3 = 5", keluaran.getvalue())

    def test_riwayat_menyimpan_beberapa_perhitungan_berurutan(self):
        keluaran = StringIO()
        masukan = ["1", "2", "3", "4", "8", "2", "5", "0"]
        with patch("builtins.input", side_effect=masukan):
            with redirect_stdout(keluaran):
                main()
        teks = keluaran.getvalue()
        self.assertIn("2 + 3 = 5", teks)
        self.assertIn("8 / 2 = 4", teks)
        self.assertLess(teks.index("2 + 3 = 5"), teks.index("8 / 2 = 4"))

    def test_riwayat_tidak_menyimpan_perhitungan_gagal(self):
        keluaran = StringIO()
        with patch("builtins.input", side_effect=["4", "10", "0", "5", "0"]):
            with redirect_stdout(keluaran):
                main()
        self.assertIn("Belum ada riwayat perhitungan.", keluaran.getvalue())

    def test_operasi_tidak_dikenal(self):
        with self.assertRaises(ValueError):
            hitung("x", 2, 3)


if __name__ == "__main__":
    unittest.main()
