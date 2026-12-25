import unittest
import tendencia_central

class TestTendanciaCentral(unittest.TestCase):

    def test_moda_sem_repeticao(self):

        dados = [1,2,3,5,9,7]
        resultado = tendencia_central.moda(dados)
        esperado = [1,2,3,5,9,7]

        self.assertEqual(resultado, esperado)

    def test_moda_unica(self):

        dados = [1,9,3,5,9,7]
        resultado = tendencia_central.moda(dados)
        esperado = [9]

        self.assertEqual(resultado, esperado)

    def test_moda_lista_vazia(self):
        with self.assertRaises(ValueError):
            tendencia_central.moda([])