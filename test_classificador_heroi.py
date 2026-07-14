"""
Testes automatizados para a função classificar_nivel do projeto
Classificador de Nível de Herói.

Para rodar os testes:
    python -m unittest test_classificador_heroi.py -v
"""

import unittest

from classificador_heroi import classificar_nivel


class TestClassificadorHeroi(unittest.TestCase):

    def test_ferro(self):
        self.assertEqual(classificar_nivel(0), "Ferro")
        self.assertEqual(classificar_nivel(999), "Ferro")

    def test_bronze(self):
        self.assertEqual(classificar_nivel(1001), "Bronze")
        self.assertEqual(classificar_nivel(2000), "Bronze")

    def test_prata(self):
        self.assertEqual(classificar_nivel(2001), "Prata")
        self.assertEqual(classificar_nivel(5000), "Prata")

    def test_ouro(self):
        self.assertEqual(classificar_nivel(5001), "Ouro")
        self.assertEqual(classificar_nivel(7000), "Ouro")

    def test_platina(self):
        self.assertEqual(classificar_nivel(7001), "Platina")
        self.assertEqual(classificar_nivel(8000), "Platina")

    def test_ascendente(self):
        self.assertEqual(classificar_nivel(8001), "Ascendente")
        self.assertEqual(classificar_nivel(9000), "Ascendente")

    def test_imortal(self):
        self.assertEqual(classificar_nivel(9001), "Imortal")
        self.assertEqual(classificar_nivel(10000), "Imortal")

    def test_radiante(self):
        self.assertEqual(classificar_nivel(10001), "Radiante")
        self.assertEqual(classificar_nivel(999999), "Radiante")


if __name__ == "__main__":
    unittest.main()
