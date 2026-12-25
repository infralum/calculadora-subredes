import unittest

from subredes import info, prefijo_para, vlsm


class SubredesTest(unittest.TestCase):
    def test_info(self):
        datos = info("192.168.1.77/26")
        self.assertEqual(datos["Red"], "192.168.1.64/26")
        self.assertEqual(datos["Máscara"], "255.255.255.192")
        self.assertEqual(datos["Último host"], "192.168.1.126")
        self.assertEqual(datos["Hosts"], 62)

    def test_prefijo_en_los_bordes(self):
        self.assertEqual(prefijo_para(2), 30)
        self.assertEqual(prefijo_para(3), 29)
        self.assertEqual(prefijo_para(62), 26)
        self.assertEqual(prefijo_para(63), 25)

    def test_vlsm_ordena_y_no_se_pisa(self):
        r = vlsm("192.168.10.0/24", [("Enlace", 2), ("Ventas", 100), ("TI", 20)])
        self.assertEqual(
            [(n, str(s)) for n, _, s in r],
            [("Ventas", "192.168.10.0/25"), ("TI", "192.168.10.128/27"), ("Enlace", "192.168.10.160/30")],
        )

    def test_vlsm_sin_espacio(self):
        with self.assertRaises(ValueError):
            vlsm("192.168.10.0/24", [("A", 200), ("B", 100)])


if __name__ == "__main__":
    unittest.main()
